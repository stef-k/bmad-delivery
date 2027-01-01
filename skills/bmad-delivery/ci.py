"""Read-only, single observation of exact-revision GitHub check runs via gh."""

import argparse
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def config():
    policy = Path(".bmad-delivery.toml")
    require(not policy.is_symlink(), "Use a project-local CI policy file")
    settings = tomllib.loads(policy.read_text())
    repo = settings["repository"]
    checks = settings["required"]
    require(re.fullmatch(r"[a-zA-Z0-9][\w-]*/[\w.-]+", repo), "Expected OWNER/REPO")
    require(isinstance(settings["base"], str) and settings["base"].strip(), "Missing target branch")
    require(isinstance(checks, dict) and checks, "No required checks")
    for name, app in checks.items():
        require(name.strip() and type(app) is int and app > 0, "Specify check names and positive App IDs")
    return settings


def read(*args):
    return json.loads(subprocess.check_output(["gh", *args], text=True, timeout=60))


def verify_pr(settings, number, sha):
    pr = read("pr", "view", str(number), "--repo", settings["repository"],
              "--json", "state,isDraft,baseRefName,headRefOid")
    require(pr["state"] == "OPEN" and pr["isDraft"] is False, "PR is closed or draft")
    require(pr["baseRefName"] == settings["base"], "Wrong target branch")
    require(pr["headRefOid"] == sha, "PR head differs from reviewed commit")


def verify_runs(required, sha, runs):
    for name, app in required.items():
        matches = [run for run in runs if run["name"] == name and run["app"]["id"] == app]
        require(len(matches) == 1, f"{name} missing or ambiguous for app {app}")
        run = matches[0]
        require(run["head_sha"] == sha, f"{name} belongs to another revision")
        require(run["status"] == "completed" and run["conclusion"] == "success",
                f"{name} has no completed success")
        print(name, run["html_url"])


def observe(args):
    settings = config()
    require(re.fullmatch("[0-9a-f]{40}", args.sha), "Expected full commit SHA")
    if args.pr is not None:
        require(args.pr > 0, "Invalid PR number")
        verify_pr(settings, args.pr, args.sha)
    endpoint = f"repos/{settings['repository']}/commits/{args.sha}/check-runs?filter=latest&per_page=100"
    pages = read("api", "--paginate", "--slurp", endpoint)
    runs = [run for page in pages for run in page["check_runs"]]
    verify_runs(settings["required"], args.sha, runs)
    if args.pr is not None:
        verify_pr(settings, args.pr, args.sha)
    print("CI verified for", args.sha, "— this check grants no merge or release authority")


if __name__ == "__main__":
    # Keep generated cache files out of the managed installation.
    sys.dont_write_bytecode = True
    from session_start import compatible, project_root

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sha")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--pr", type=int)
    mode.add_argument("--release", action="store_true")
    try:
        args = parser.parse_args()
        root = Path.cwd()
        require(project_root(root) == root and compatible(root), "Run from a compatible BMAD project root")
        observe(args)
    except (OSError, ValueError, TypeError, KeyError, subprocess.SubprocessError) as error:
        parser.exit(1, f"BLOCK — {error}\n")
