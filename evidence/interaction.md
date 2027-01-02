# Qualify an interaction locally

2027-01-02, base 7107ff2898fd507fbe06333352e6f7c287d3a346. Manual application
of [installed instructions](../VALIDATION.md#qualify-an-interaction) on
Linux x86_64, Python 3.14.4, Codex CLI 0.180.0. Disposable install then
update succeeded despite a Codex helper alias warning under temporary HOME.
Installed SHA-256 values

```text
9a8d32bf587fb7ad4a78b8672a9ddb5023e9286c462ef52d6d1e3fa7820bd2ea  SKILL.md
1b73fe0b53738e0106648c1e7af9cfbfee5c3d6f48f4f2e6fcf86bb0b7c97c98  migration.md
9cb66a14cb8490c14f9c29c62369d7e32e5244df6c8a00ff0896032f1fac73c8  qualification.md
```

Reuse the [pilot](../VALIDATION.md#coordinate-repositories) for selection,
permissions and failed handoff and [migration](migration.md) for the approved
order, incompatible versions and mixed stages. Explicitly select only sdk,
reader, api and client for private scratch checks and loopback traffic.
Policy, devices, approval and gate decisions are synthetic. No external
access, publication, deployment, independent review or CI for these fixtures.

## Expected decisions

- P (package display) and H (HTTP display) each require isolated component
  and interface checks for the amount field, real integration for resolution
  and a CLI journey for visible results. Require Python on Linux for both.
  H additionally requires its supported physical handheld. On that device
  repeat the live display commands and inspect output and screenshots.
  No load or operational targets for either local demo.
- Require exit zero and exactly one line per command, 225 for show and
  450 for pending. Retain console output and input identities. Assign
  independent full contract reviewers to behavior and compatibility and
  separate live UX reviewers to displayed results. Reject a suggested
  stub-only profile skipping technical review. Keep technical, full,
  applicable UX, final validation and applicable CI gates throughout.

## Replay and observations

Use [migration inputs](migration.md#replay-inputs) through the producer loop
with only C. Apply the amount edit to both consumers. Stage and compare
`git write-tree` with C and [migrated trees](migration.md#interrupt-and-resume).
All four matched. Use the same ZIP recipe with only amount for v1.zip and
v1.json (exact B hashes in that table). These deterministic stubs omit the
legacy field and live transport. Pin all four files read-only, verify against
the table and run `sha256sum v1.* C.* >pins` then `sha256sum -c pins`.
Export each target separately in exclusive scratch.

```bash
unset PYTHONPATH
export PYTHONNOUSERSITE=1
for r in sdk api reader client; do
  mkdir "$r-only"
  git -C "$r" archive "$(git -C "$r" write-tree)" | tar -xC "$r-only"
done
unzip -p C.zip fare.py | cmp - sdk-only/fare.py
cmp C.json api-only/fare.json
package() {
  (cd reader-only
   export PYTHONPATH="$PWD/../$1.zip"
   python3 -B -c 'import fare;print(fare.__file__)'
   python3 -B show.py
   python3 -B pending.py)
}
showclient() {
  (cd client-only
   python3 -B show.py "$1"
   python3 -B pending.py "$1")
}
stub=file://$PWD/v1.json
package v1
showclient "$stub"
```

- Both comparisons passed. Isolated SDK import of fare.data and API JSON
  decode each gave exactly {"cents":225,"amount":225}. Both consumers
  passed 225 and 450 with v1. Python reported v1.zip/fare.py.
- Move C.zip aside. Pin check exited 1, missing C.zip. Hold P interaction,
  skip C consumption. Reader v1 still passed. Restore original and recheck
  pins. `package C` loaded C.zip/fare.py and passed both outcomes.
- `echo guide >sdk/README`, stage README. SDK tree
  d6e9b651e09fd09cbef99ead9dd2b8bf1df61202. Only README added by
  `git diff --cached --name-status a5d226c`. Build reads only fare.py,
  ZIP comparison and pins still passed. Same reader, platform and criteria.
  Keep original P observation without rerunning interaction. Reopen SDK
  candidate gates. H independent.
- `PATH=/nonexistent python3 -V` exited 127. Hold H server startup.
  Restore PATH, verify version, run the [migration server](migration.md#replay-inputs)
  with directory api-only. Set `url=http://127.0.0.1:18743/fare.json`.
  `curl -fsS "$url" | cmp - C.json` passed. `showclient "$url"` passed.
  Server logged HTTP 200 on each GET.
- Append `if "cents" in data: print(data["cents"])` plus LF to client/adapt.py.
  Stage and copy into client-only. Tree 41731ca6bde037765cba296d6c09c51c15d07515.
  `showclient "$stub"` still passed. `showclient "$url" | tee bad` produced
  225, 225, 225, 450 despite successful requests and assertions.
  `printf '225\n450\n' | cmp - bad` failed at line 2, exit 1. Fail H UX.
- Remove that line, stage and copy again. Original migrated client tree
  restored. Repeat file and HTTP checks. Both passed and live comparison
  exited zero. Stop server. Keep P results. For both client changes require
  renewed technical, full, live UX, final validation and applicable CI.
  No inherited candidate verdict even for a new commit restoring old bytes.

In a new shell reread the local summary, compared all trees, unstaged diffs,
SDK and client deltas, pins and saved output hashes. No drift. Local P and H
interaction checks passed after recovery. Keep H and aggregate acceptance
blocked for the device owner to supply handheld access and live proof.
Independent gates remain unverified for both. Shell recovery only, no agent
restart or automated enforcement.
