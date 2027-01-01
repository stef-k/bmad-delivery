# Run the Delivery package checks locally

From the repository root, paste the whole block into Bash. You need Git,
tar, mktemp and Python 3.11 available as `python3`.

The [Delivery package job](.github/workflows/tests.yml) tests the files in
the selected commit. Locally, `git archive HEAD` reads the current commit
directly, so it leaves out staged changes, unstaged edits and untracked files.

```bash
(
  set -eo pipefail
  python3 -c 'import sys; sys.exit(0 if sys.version_info[:2] == (3, 11) else "Expected Python 3.11")'
  package=$(mktemp -d)
  trap 'rm -rf -- "$package" || exit 1' EXIT
  git archive HEAD | tar -x -C "$package"
  (
    cd -- "$package"
    python3 -B install.py --help
    python3 -B -m unittest -v test_delivery
  )
)
```

The installer prints usage and exits zero. The test runner lists the tests,
prints `OK` in its summary and exits zero. Check the whole block's status with `echo $?`
immediately afterward. Zero means success.

A failed command, including either side of the pipeline, stops the run with
a nonzero status. The outer subshell removes only the directory it created
on success or failure. Your shell stays in the repository root.
