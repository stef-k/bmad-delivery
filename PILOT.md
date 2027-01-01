# Approved pilot scope

Keep this source unchanged during delivery. Use only the Python standard
library. Leave installation, delivery policy, CLI and CI behavior unchanged.
Add executable unittest cases to `test_delivery.py` for each Python task.
Run `python3 -B -m unittest -v test_delivery` from the repository root.

## Epic 1. Format a label

Hold implementation until the independent archive guide in Epic 2 is delivered.

In `pilot_label.py`, implement `format_label(value: str) -> str` using Python
`strip()` followed by `upper()`. Preserve interior whitespace. Test that
`"  New  York\t"` returns `"NEW  YORK"`, `""` returns `""` and `"   "` returns
`""`. Only string inputs are in scope.

## Epic 2. Process label lists and support maintainers

### Independent archive guide

Deliver this task first. Change only `ARCHIVE_TESTS.md`. Show a maintainer
how to reproduce the Delivery package job locally using Bash, Git, tar and
Python 3.11. Include runnable commands from the repository root to extract
`git archive HEAD` into a fresh temporary directory, run the existing
`python3 -B install.py --help` and `python3 -B -m unittest -v test_delivery`
there, recognize success and clean up safely. Explain why uncommitted changes
are absent. Verify the commands against a committed revision.

### List consumer

After Epic 1 ships, implement `format_labels(values: list[str]) -> list[str]`
in `pilot_labels.py`. Call `pilot_label.format_label` for each string. Return a
new list without changing the input. Test order, duplicates and empty values
with `[" b ", "", "a", "b"]` returning `["B", "", "A", "B"]`. Test that
`[]` returns `[]`.
