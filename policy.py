"""Propose a GitHub check policy. Apply only an explicitly approved proposal."""

import argparse
import fcntl
import hashlib
import json
import os
import re
import runpy
import stat
import subprocess
import tempfile
import tomllib
from pathlib import Path
from urllib.parse import quote

POLICY = Path(".bmad-delivery.toml")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def git(*args):
    return subprocess.check_output(["git", *args], text=True, timeout=15).strip()


def api(endpoint, paginate=False):
    flags = ["--paginate", "--slurp"] if paginate else []
    return json.loads(subprocess.check_output(
        ["gh", "api", "--hostname", "github.com", *flags, "repos/" + endpoint],
        stderr=subprocess.PIPE, text=True, timeout=60))


def target(args):
    require(Path(git("rev-parse", "--show-toplevel")) == Path.cwd(), "Run at the target Git root")
    detector = runpy.run_path(str(Path(__file__).resolve().parent / "skills/bmad-delivery/session_start.py"))
    root = Path.cwd()
    require(detector["project_root"](root) == root and detector["compatible"](root),
            "Run from a compatible BMAD project root")
    branch = git("symbolic-ref", "HEAD")
    tracking = git("for-each-ref", "--format=%(upstream:remotename) %(push:remotename)", branch)
    require(set(tracking.split()) <= {args.remote}, "Reconcile branch tracking and push remote")
    for flags in ([], ["--push"]):
        urls = git("remote", "get-url", "--all", *flags, "--", args.remote).splitlines()
        for url in urls:
            require(re.fullmatch(r"(?:https://github\.com/|git@github\.com:|ssh://git@github\.com/)"
                                 + re.escape(args.repository) + r"(?:\.git)?", url, re.I),
                    "Unexpected fetch or push target")
        require(urls, "Missing remote")
    repo = api(args.repository)
    require(repo["full_name"].lower() == args.repository.lower(), "Repository mismatch")
    require(repo["permissions"]["pull"] is True, "Missing repository access")
    base = api(args.repository + "/branches/" + quote(args.base, safe=""))
    require(base["name"] == args.base, "Base mismatch")
    require(api(args.repository + "/commits/" + args.sha)["sha"] == args.sha, "Unknown revision")
    return dict(repository_id=repo["id"], default_branch=repo["default_branch"],
                base_sha=base["commit"]["sha"], branch=branch, tracking=tracking)


def metadata(repository, base):
    missing = []
    branch = quote(base, safe="")

    def lookup(source, endpoint, paginate=False):
        try:
            return api(repository + endpoint, paginate)
        except subprocess.CalledProcessError as error:
            status = re.search(r"HTTP (403|404)\b", error.stderr)
            if not status or (paginate and re.search(r"^\s*\[\s*\[", error.output or "")):
                raise
            missing.append(f"{source} unavailable ({status[1]})")
            return [] if paginate else {}

    protection = lookup("protection", f"/branches/{branch}/protection/required_status_checks")
    rules = lookup("rules", f"/rules/branches/{branch}", True)
    return protection, rules, missing


def runs(repository, sha):
    return api(f"{repository}/commits/{sha}/check-runs?filter=all&per_page=100", True)


def observed(repository, sha):
    pages = runs(repository, sha)
    checks = [run for page in pages for run in page["check_runs"]]
    require(checks and all(type(page["total_count"]) is int and page["total_count"] == len(checks)
                           for page in pages),
            "No CI or incomplete check pages")
    require(all(check["head_sha"] == sha for check in checks), "Unexpected check revision")
    require(len({check["id"] for check in checks}) == len(checks), "Overlapping check pages")
    return checks


def producer(app):
    require(type(app) is int and app > 0, "Expected a positive numeric App ID")
    return app


def discover(args, saved):
    protection, pages, missing = metadata(args.repository, args.base)
    names = set(args.job) | saved.keys()
    pins = list(saved.items())
    if protection:
        names.update(protection["contexts"])
        for check in protection["checks"]:
            names.add(check["context"])
            pins.append((check["context"], check["app_id"]))
    require(pages or any(item.startswith("rules ") for item in missing), "Missing rules response")
    for page in pages:
        require(isinstance(page, list), "Invalid rules response")
        for rule in page:
            require(rule["type"] not in ("workflows", "required_workflows", "code_scanning"),
                    "Additional rule cannot be expressed as check runs")
            if rule["type"] == "required_status_checks":
                for check in rule["parameters"]["required_status_checks"]:
                    names.add(check["context"])
                    pins.append((check["context"], check.get("integration_id")))
    require(names and all(isinstance(n, str) and n.strip() for n in names), "Missing check names")
    checks = observed(args.repository, args.sha)
    required = {}
    for name in sorted(names):
        apps = {producer(c["app"]["id"]) for c in checks if c["name"] == name}
        require(len(apps) == 1, f"Missing or ambiguous producer for {name}")
        required[name] = apps.pop()
    for name, app in pins:
        if app is not None and not (type(app) is int and app == -1):
            require(required[name] == producer(app), f"Producer conflict for {name}")
    return required, missing


def snapshot():
    try:
        info = POLICY.lstat()
    except FileNotFoundError:
        return None
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, "Refusing linked or special policy")
    return POLICY.read_bytes()


def persist(original, content):
    """Require exclusive checkout access. Check again immediately before atomic publication."""
    directory = os.open(".", os.O_DIRECTORY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX | fcntl.LOCK_NB)
        publish(original, content)
    finally:
        os.close(directory)


def publish(original, content):
    with tempfile.NamedTemporaryFile(dir=".", delete=False) as out:
        draft = Path(out.name)
        try:
            out.write(content)
            out.flush()
            os.fsync(out.fileno())
            require(snapshot() == original, "Policy changed during approval")
            if original is None:
                os.link(draft, POLICY)
            else:
                draft.replace(POLICY)
        finally:
            draft.unlink(missing_ok=True)


def canonical(data):
    """Compare TOML without conflating booleans, integers, floats or date strings."""
    if isinstance(data, dict):
        return {key: canonical(value) for key, value in data.items()}
    if isinstance(data, list):
        return [canonical(value) for value in data]
    return repr(data)


def validate_target(repository, base):
    require(isinstance(repository, str) and re.fullmatch(r"[a-zA-Z0-9][\w-]*/[\w.-]+", repository)
            and repository.split("/")[1] not in (".", ".."), "Expected OWNER/REPO")
    require(isinstance(base, str) and base and not base.startswith("-"), "Invalid base branch")
    try:
        git("check-ref-format", "refs/heads/" + base)
    except subprocess.CalledProcessError as error:
        raise ValueError("Invalid base branch") from error


def existing(original):
    old = tomllib.loads(original.decode()) if original is not None else {}
    saved = old.get("required", {})
    if old.keys() & {"repository", "base", "required"}:
        validate_target(old.get("repository"), old.get("base"))
        require(isinstance(saved, dict) and saved, "Invalid required table")
        for value in saved.values():
            producer(value)
    return old


def prepare(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository")
    parser.add_argument("base")
    parser.add_argument("sha")
    parser.add_argument("--remote", default="origin")
    parser.add_argument("--job", action="append", default=[], help="Required workflow or project job")
    parser.add_argument("--approve", help="Digest of the owner-approved proposal")
    parser.add_argument("--candidate", type=Path, help="Merged TOML when preserving other settings")
    args = parser.parse_args(argv)
    validate_target(args.repository, args.base)
    require(re.fullmatch("[0-9a-f]{40}", args.sha), "Expected full commit SHA")
    original = snapshot()
    old = existing(original)
    saved = old.get("required", {})
    current = target(args)
    required, missing = discover(args, saved)
    settings = dict(repository=args.repository, base=args.base, required=required)
    prior = {key: old[key] for key in settings if key in old}
    proposal = dict(**settings, prior=prior, target=current, remote=args.remote, revision=args.sha,
                    unavailable=missing, original=hashlib.sha256(original).hexdigest() if original is not None else None)
    proposal["approval"] = hashlib.sha256(json.dumps(proposal, sort_keys=True).encode()).hexdigest()
    if args.approve is not None:
        require(snapshot() == original, "Policy changed during discovery")
        require(args.approve == proposal["approval"], "Proposal changed. Reconcile and obtain approval")
        if settings != prior:
            content = args.candidate.read_bytes() if args.candidate else render(settings)
            merged = tomllib.loads(content.decode())
            require(canonical(merged) == canonical(old | settings),
                    "Supply merged TOML preserving unrelated settings and approved policy")
            persist(original, content)
        require(canonical(existing(snapshot())) == canonical(old | settings), "Policy readback mismatch")
        proposal["persisted"] = True
    return proposal


def render(settings):
    lines = [f'{key} = {json.dumps(settings[key], ensure_ascii=False)}' for key in ("repository", "base")]
    lines.extend(["", "[required]"])
    for name, app in settings["required"].items():
        lines.append(f"{json.dumps(name, ensure_ascii=False)} = {app}")
    return ("\n".join(lines) + "\n").encode()


if __name__ == "__main__":
    try:
        print(json.dumps(prepare(), indent=2))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, subprocess.SubprocessError) as error:
        raise SystemExit(f"BLOCK — {error}")
