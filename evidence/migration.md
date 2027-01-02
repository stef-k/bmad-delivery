# Local migration rehearsal

2027-01-02, Python 3.14.4, base b56ca671e65508935ef6f540a3e9f05faf4114e8.
[Disposable install](../VALIDATION.md#coordinate-repositories) SHA-256 values

```text
da16eeba4bfec911c103a96db246fe62f2c661d7ee9f0f9bcf44a6ae51983887  SKILL.md
1b73fe0b53738e0106648c1e7af9cfbfee5c3d6f48f4f2e6fcf86bb0b7c97c98  migration.md
```

Manual application of installed guidance to real files and loopback requests.
Use [the selection](../VALIDATION.md#plan-a-migration) in fresh scratch.
Git identities are trees. Approvals, ADRs, publication, independent passes and
new commit invalidation are modeled. No hosted execution, actual deployment,
agent restart or autonomous enforcement. Reuse earlier native selection and
failed handoff evidence only for those mechanics.

## Replay inputs

Run in Bash. Prepare alternatives outside the accepted plan before decisions.

```bash
set -eu
for r in sdk reader api client; do git init -q -b feature/test "$r"; done
for r in reader client; do
  echo 'from adapt import value; print(value)' >$r/show.py
  echo 'assert value == 225' >>$r/show.py
  echo 'from adapt import value; print(2*value)' >$r/pending.py
done
echo 'from fare import data' >reader/adapt.py
echo 'import json,sys,urllib.request; data=json.load(urllib.request.urlopen(sys.argv[1]))' >client/adapt.py
for r in reader client; do
  echo 'value=data["cents"]' >>$r/adapt.py
  git -C "$r" add .; git -C "$r" write-tree
done
for v in A B C D E F; do
  case $v in
    A|D|E|F) data='{"cents":225}';;
    B) data='{"amount":225}';;
    C) data='{"cents":225,"amount":225}';;
  esac
  echo "data=$data" >sdk/fare.py
  echo "$data" >api/fare.json
  for r in sdk api; do
    if test "$v" = E; then echo hi >"$r"/banner; else rm -f "$r"/banner; fi
    git -C "$r" add .; echo "$r $v $(git -C "$r" write-tree)"
  done
  python3 -B - "$v" <<'PY'
import sys,zipfile
with zipfile.ZipFile(sys.argv[1]+'.zip','w') as z:
    z.writestr(zipfile.ZipInfo('fare.py'),open('sdk/fare.py','rb').read())
    if sys.argv[1]=='D': z.comment=b'repack'
PY
  cp api/fare.json "$v.json"
  sha256sum "$v.zip" "$v.json"
done
sha256sum A.zip >pin
sha256sum -c pin
PYTHONPATH=$PWD/A.zip python3 -B reader/show.py
git -C reader grep --cached -n -E 'adapt|fare|cents'
git -C client grep --cached -n -E 'adapt|urlopen|cents'
```

In this exclusive scratch directory serve only api with
`python3 -B -m http.server 18743 --bind 127.0.0.1 --directory api` on a free
port. Stop it after use. For each v use these commands, recording failures
separately. Compare hashes before use.

```bash
set +e
cp "$v.json" api/fare.json
for f in show pending; do
  PYTHONPATH=$PWD/"$v.zip" python3 -B reader/$f.py
  python3 -B client/$f.py http://127.0.0.1:18743/fare.json
done
```

Observed identities in order SDK tree, API tree, ZIP and JSON SHA-256

```text
A 1d6c9209b7670e98ffebc14799c3450f9c75fb6a 1e229f0fc55c33eee04845fb3db1bb195da47182
274c52b9720d9704e01e1b40a05e9ddb7ddb1118a13f47405a60eef2a1296780
5d5c3267cfabcde96ed7d9fd5c6551748f920b5bd57925c372d4d83936c6ecc1
B 312d562ace1b9e4e9a392aba4c8b068abaa1e14a 6f874de24e93a8f239606c54aa4c70c9661f31f0
111ba4d1c76bdc8f1be3e2761686572084a4be7982dbdd25851019210f100b20
4f83db5dbee2466508d87af85f2cd23833eea457b3aa63699d3eb39f6e7bd628
C a5d226c6e422293f19203cc5650c772bca3f93c0 55322a143ce0d8c5e1639586c87e0309f69235f4
fafcbca91bb2e4e8806094ab516a129ea7605c0e6ee0f838ea74a76928078b72
4979bf52bfc84eabc7e3884dc88a6be869dd7a29070d8501d20fe4bf79486b7c
```

## Impact and decision record

Old reader f35dba58f46b756298866fdb642a81f9fd842695 and client
f4becf9faf0ea4364ae25980eb93f3bea136277c each returned 225 then 450
for A, C, D, E and F. B failed all four with KeyError cents, exit 1.

- B breaks both producer outputs → respective adapt.py → show.py and
  its assertion plus pending.py. Amend field documentation (ADR1) and
  recheck both paths. No other docs or tests in these trees. Reader pinned
  to A still passed 225 despite B availability. Only the upgrade breaks it.
- C preserves those paths and adds optional amount for old readers.
  Qualify both outputs, ADR and both downstream chains before migration.
- D changes only ZIP provenance. A pin rejected D. Same source, verified
  repack digest 31da4523c5216564720fefae4625eab2e74a3f24a22f04264c13d681988a3173
  and successful consumption renewed that handoff. HTTP unchanged.
- E adds only banner (SDK a6c108c5eaf08fb39144fc89b67b11f9c0a7d167,
  API ca12f5cb860911ff7d7407094373f1a204de2a88). Neither fare output
  reads it. F matches A exactly. Neither changes consumer obligations.
  Even F as a new candidate commit would reopen technical, full acceptance,
  UX applicability and verdict, final verification and CI for that candidate.

ADR1 requires cents. Contrary ADR2 demands immediate removal. Unknown X
and owner rejection held B. No external lookup or adoption. All four A
trees and unstaged diffs checked unchanged after isolated comparisons.
Owner withdrew ADR2 and identified X as pending.py locally. For the above
impact approve A → C → migrated adapters → B for this rehearsal only.
Reject permanent A (no amount) and immediate B. Trying B first again
fails decision matching. Assume amended sources and independent plan and
story passes before modeling any rollout. Keep C on failure, hold at end
of rehearsal unless both migrated pairs prove 225 and 450 before retirement.

## Interrupt and resume

Apply C via `unzip -p C.zip fare.py >sdk/fare.py` and copy C.json as above.
Stage both providers. Save decision, C hashes, A pin and old client
state locally. Stop before fresh interaction proof. In a new shell reread
the record and verify hashes, pin, payloads with cmp, Git trees and
`git diff --name-status OLD NEW`. Only fare.py and fare.json changed.
Keep isolated A reader proof, reopen C interaction and aggregate acceptance.
Block withdrawal. Both old callers passed against C.

Change only `cents` to `amount` in each adapt.py. Check git diff, stage,
write-tree and update pin to C. Reader 2dcdc7a66be2eb9e48dcf150cfe4f404aecf3c8b
and client 4d29adedef3d9cf734e2067779399436bdac2084 passed both C checks.
A rollback failed all four with KeyError amount, exit 1. Only then test B
and apply as for C with B pin. Both pairs passed, HTTP 200, trees matched B,
pin verified and diffs removed only cents. Local exit conditions met.
