"""Install a local BMAD module and merge its single Codex hook without taking over project files."""

import argparse
import hashlib
import json
import shutil
import subprocess
import tempfile
import tomllib
from pathlib import Path

NAME = "bmad-delivery"
SOURCE = Path(__file__).resolve().parent / "skills" / NAME
STAMP = ".delivery-install.json"
BMAD = "7.3.0"
CODEX = "codex-cli 0.180.0"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def child(root, relative):
    for part in Path(relative).parts:
        root = root / part
        check(not root.is_symlink(), f"Refusing symlink: {root}")
    return root


def read_json(path):
    def unique(pairs):
        check(len(dict(pairs)) == len(pairs), f"Duplicate JSON key in {path}")
        return dict(pairs)

    return json.loads(path.read_text(), object_pairs_hook=unique)


def fingerprint(folder):
    files = {}
    for path in folder.iterdir():
        check(not path.is_symlink(), f"Unexpected link: {path}")
        check(path.is_file(), f"Unexpected entry: {path}")
        if path != folder / STAMP:
            files[str(path.relative_to(folder))] = hashlib.sha256(path.read_bytes()).hexdigest()
    return files


def check_runtime(root):
    actual = subprocess.check_output(["codex", "--version"], text=True, timeout=15).strip()
    check(actual == CODEX, f"Expected {CODEX}, found {actual}")
    skills = root / ".agents/skills"
    for module in ("method", "core-tools"):
        record = skills / f"bmod-{module}" / "bmod.toml"
        version = tomllib.loads(record.read_text())["bmod"]["version"]
        check(version == BMAD, f"{module} requires BMAD {BMAD}, found {version}")
    for dependency in tomllib.loads((SOURCE / "bmod.toml").read_text())["bmod"]["required_skills"]:
        check((skills / dependency["skill"] / "SKILL.md").is_file(), f"Missing {dependency['skill']}")
    for script in ("scripts/render_skill.py", "method/scripts/tickets.py"):
        check((root / "_bmad" / script).is_file(), "Run BMAD setup first")


def plan_hook(path, old, new):
    data = read_json(path) if path.exists() else {}
    hooks = data.setdefault("hooks", {})
    entries = hooks.setdefault("SessionStart", [])
    check(isinstance(entries, list), "Invalid SessionStart configuration")
    if old:
        check(entries.count(old) == 1, "Managed hook missing, duplicated or edited")
        if new:
            check(old == new or new not in entries, "Hook conflict")
            entries[entries.index(old)] = new
        else:
            entries.remove(old)
    elif new:
        check(new not in entries, "Refusing to adopt an existing hook")
        entries.append(new)
    return data


def install(root, remove):
    target = child(root, f".agents/skills/{NAME}")
    hookfile = child(root, ".codex/hooks.json")
    stamp = target / STAMP
    old = None
    if target.exists():
        check(stamp.is_file(), f"Unmanaged directory: {target}")
        files = fingerprint(target)
        check(files == read_json(stamp), "Installed skill modified; preserve edits before proceeding")
        old = read_json(target / "session-start.json")
    elif remove:
        return
    if not remove:
        check_runtime(root)
    new = None if remove else read_json(SOURCE / "session-start.json")
    data = plan_hook(hookfile, old, new)
    if old and new and files == fingerprint(SOURCE):
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    hookfile.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        staged = Path(tmp) / "new"
        previous = Path(tmp) / "old"
        if new:
            shutil.copytree(SOURCE, staged, ignore=shutil.ignore_patterns("__pycache__"))
            (staged / STAMP).write_text(json.dumps(fingerprint(staged), sort_keys=True))
        if old:
            target.rename(previous)
        try:
            if new:
                staged.rename(target)
            if old != new:
                with tempfile.NamedTemporaryFile("w", dir=hookfile.parent, delete=False) as out:
                    json.dump(data, out, indent=2, ensure_ascii=False)
                    out.write("\n")
                Path(out.name).replace(hookfile)
        except Exception:
            if target.exists():
                target.rename(staged)
            if old:
                previous.rename(target)
            raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("install", "update", "remove"))
    parser.add_argument("project", type=Path)
    args = parser.parse_args()
    try:
        install(args.project.resolve(strict=True), args.action == "remove")
    except (OSError, ValueError, TypeError, AttributeError, KeyError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Stopped: {error}\n")
    print(f"{NAME}: {args.action} complete")
