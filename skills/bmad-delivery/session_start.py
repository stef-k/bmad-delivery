"""Recognize the nearest initialized BMAD Method project without reading task data."""

import json
import sys
import tomllib
from pathlib import Path

BMAD = "7.3.0"
REMINDER = (
    "BMAD Delivery is active for this project. For delivery or recovery, use $bmad-delivery "
    "from ~/.agents/skills/bmad-delivery/SKILL.md. Stay inside this BMAD project. "
    "Before dispatch, reconcile the selected epic result, ticket decisions, pending workers, "
    "remaining budget and story proof against current contract hashes and implementation revision. "
    "Reject stale PASS and preserve owner holds. Resume only the first unverified obligation. "
    "Never start work from this reminder alone."
)


def project_root(cwd):
    """Stop at a nearer checkout or partial BMAD setup, including worktrees."""
    start = cwd.resolve(strict=True)
    for root in (start, *start.parents):
        folder = root / "_bmad"
        if folder.is_symlink():
            return None
        if folder.exists():
            for name in ("config.toml", "scripts/render_skill.py", "method/scripts/tickets.py"):
                path = folder / name
                if not path.is_file() or not path.resolve().is_relative_to(folder):
                    return None
            config = tomllib.loads((folder / "config.toml").read_text())
            return root if isinstance(config.get("core"), dict) else None
        if (root / ".git").exists() or root == Path.home():
            break
    return None


def compatible(root):
    """Project skills shadow the corresponding global skills."""
    for module in ("method", "core-tools"):
        relative = Path(".agents/skills") / f"bmod-{module}" / "bmod.toml"
        record = root / relative
        if not record.exists():
            record = Path.home() / relative
        if tomllib.loads(record.read_text())["bmod"]["version"] != BMAD:
            return False
    return True


def main():
    try:
        root = project_root(Path(json.load(sys.stdin)["cwd"]))
    except (OSError, KeyError, TypeError, ValueError, RuntimeError):
        return
    if root is None:
        return
    try:
        if compatible(root):
            print(REMINDER)
            return
    except (OSError, KeyError, TypeError, ValueError):
        pass
    print(f"Hold BMAD delivery. Verify Core Tools and Method {BMAD} for this project.")


if __name__ == "__main__":
    main()
