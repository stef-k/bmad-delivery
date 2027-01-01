"""Manage the user-level BMAD Delivery skill and Codex hook."""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import tomllib
from pathlib import Path

NAME = "bmad-delivery"
SOURCE = Path(__file__).resolve().parent / "skills" / NAME
STAMP = ".delivery-install.json"
# SHA-256 of the project installer receipt shipped by b726ea6.
LEGACY = "18ec7d16f578cfd35116501c46627ca0e0e6f3020157b381c1958abd6e68b215"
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


def check_runtime():
    actual = subprocess.check_output(["codex", "--version"], text=True, timeout=15).strip()
    check(actual == CODEX, f"Expected {CODEX}, found {actual}")


def installed(target):
    stamp = target / STAMP
    check(stamp.is_file(), f"Unmanaged directory: {target}")
    check(fingerprint(target) == read_json(stamp), "Installed skill modified; preserve edits first")
    return read_json(target / "session-start.json")


def stage(folder, destination):
    shutil.copytree(SOURCE, folder, ignore=shutil.ignore_patterns("__pycache__"))
    manifest = folder / "bmod.toml"
    source = json.dumps(f"file:{destination.parent}", ensure_ascii=False)
    manifest.write_text(manifest.read_text().replace('"file:.agents/skills"', source))
    (folder / STAMP).write_text(json.dumps(fingerprint(folder), sort_keys=True))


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


def apply(target, hookfile, old, new):
    data = plan_hook(hookfile, old, new)
    target.parent.mkdir(parents=True, exist_ok=True)
    hookfile.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        staged = Path(tmp) / "new"
        previous = Path(tmp) / "old"
        if new:
            stage(staged, target)
            if old and fingerprint(staged) == fingerprint(target):
                return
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


def install(home, codex_home, remove=False):
    target = child(home, f".agents/skills/{NAME}")
    hookfile = child(codex_home, "hooks.json")
    old = installed(target) if target.exists() else None
    if not remove:
        check_runtime()
        apply(target, hookfile, old, read_json(SOURCE / "session-start.json"))
    elif old:
        apply(target, hookfile, old, None)


def migrate(home, codex_home, root):
    """Retire only an intact, known local package after verifying the user installation."""
    check(root.is_dir(), "Project path must be a directory")
    target = child(root, f".agents/skills/{NAME}")
    if not target.exists():
        return
    old = installed(target)
    check(hashlib.sha256((target / STAMP).read_bytes()).hexdigest() == LEGACY,
          "Unrecognized project-local version; nothing removed")
    shared = installed(child(home, f".agents/skills/{NAME}"))
    plan_hook(child(codex_home, "hooks.json"), shared, shared)
    apply(target, child(root, ".codex/hooks.json"), old, None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("install", "update", "remove", "migrate"))
    parser.add_argument("project", nargs="?", type=Path, help="only for migrate")
    args = parser.parse_args()
    if (args.action == "migrate") != (args.project is not None):
        parser.error("only migrate takes a required project path")
    home = Path.home()
    codex_home = Path(os.environ.get("CODEX_HOME") or home / ".codex").expanduser()
    try:
        check(codex_home.is_absolute(), "Use an absolute CODEX_HOME")
        if args.project:
            migrate(home, codex_home, args.project.resolve(strict=True))
        else:
            install(home, codex_home, remove=args.action == "remove")
    except (OSError, ValueError, TypeError, AttributeError, KeyError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Stopped: {error}\n")
    print(f"{NAME}: {args.action} complete")
