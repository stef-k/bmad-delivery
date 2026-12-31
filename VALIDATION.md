# Verify your installation

Use these checks before granting GitHub write access. For setup instructions and supported versions, see the [user guide](README.md).

## Check the package

In the extracted release directory, run the bundled tests.

```bash
python3 -B -m unittest -v test_delivery
```

Expect the package tests to pass. They check that the installer preserves unrelated hooks and refuses unexpected edits, the project detector respects Git boundaries, and the CI reader rejects mismatched or incomplete results. The tests use temporary directories and local data. They do not authenticate to GitHub or run an agent.

## Bootstrap qualification

Run the same suite from the trusted guide checkout for the new policy cases. They use simulated GitHub responses and real temporary TOML files. Check that the proposal includes saved, protected, ruleset and workflow jobs across pages, leaves the file untouched until approval, preserves other settings and passes the reopened mapping to the existing ready-PR reader. Unavailable metadata must be visible. A changed target, missing page, unsafe file or invalid producer must block.

A scripted disposable trial used Node 26.13.0 and Skills CLI 1.13.1 with both tagged commands (25 skills at `8ab4695`) and checksum-verified Delivery v0.1.0. Two Git roots kept separate project names and unchanged instructions, specs, story and saved configuration on repeat setup. Scripted answers cleared native questions. Repeated setup reported current and unchanged. Ticket status and direct detection worked in both roots. A plain checkout was silent. Two updates retained identical installed bytes and hook, and two removals preserved an unrelated Stop hook.

Read-only discovery on this repository at `b7865d8b91c40bacf3a4851a338cc06561624f43` matched the saved main policy for Delivery package from App 15368. This observation does not verify candidate CI.

**Interactive qualification pending.** Start in a clean disposable account outside the project with the [ordinary request](README.md#start). Retain a redacted transcript of consent, source and checksum checks, restart, human hook trust, fresh discovery, confirmed defaults, activation, bounded story dispatch and recovery. Interrupt before trust and after dispatch. Confirm no duplicate installation or attempt, no activation after refusal and no scope expansion. Also try a bad checksum, edited hook and incompatible project shadow. Scripted answers and detector output cannot prove this journey.

## Check project detection

After installation, run this command from the root of an initialized BMAD project.

```bash
printf '{"cwd":"."}\n' | python3 -I -B "$HOME/.agents/skills/bmad-delivery/session_start.py"
```

A compatible project produces a short delivery reminder. An incompatible module version produces a hold. An unrecognized project produces no output. This command tests detection directly. Check `/hooks` in Codex separately to confirm trust.

## Try a local story

Choose a small story with a clear expected result and a fast local test. Use the [local example](README.md#run-a-story) and replace its paths and command. Check the following before accepting the result.

1. The epic journal identifies the original baseline and the next step. The story result links each accepted requirement to observed behavior.
2. Independent workers reviewed the contract and implementation. If either changed, the coordinator rejected the outdated verdicts.
3. For a user-facing change, reviewers ran the product and inspected rendered screens. A passing functional test can miss an [unreadable heading](evidence/invite-before.png). Compare the [corrected screen](evidence/invite-after.png).
4. Final verification identifies the exact revision and any checks still outstanding. A budget or access limit should leave a clear pending action.

Reopen the checkout in a fresh Codex session and repeat your request to test recovery. Keep the same scope and permissions. Review the saved decisions and pending actions before allowing new writes.

## What has been exercised

| Capability | Evidence and limits |
|---|---|
| Project isolation | One user installation served two BMAD checkouts with separate tickets. The hook returned no context in a plain Git checkout. Startup, resume and explicit compaction restored guidance. |
| Review and correction | A local browser exercise found collapsed spaces in a receipt and an invisible mobile heading in separate reviews. After each fix, new reviewers checked the revised files at 320×480 and 800×600. |
| Revision changes | The [CSV collection example](https://github.com/stef-k/bmad-delivery-pilot/pull/2#issuecomment-8257307924) demonstrates verification of a committed revision after a restart. The CI reader rejected the draft and accepted the ready PR after the required check succeeded. |
| GitHub delivery | In the [quoted CSV example](https://github.com/stef-k/bmad-delivery-pilot/pull/4), the coordinator opened an issue, committed a regression test, pushed the reviewed revision, created a draft PR and [reported the verified result](https://github.com/stef-k/bmad-delivery-pilot/issues/3#issuecomment-8257541535). |

These examples cover individual stories. Evaluate your own multi-story dependencies, existing draft PRs and approval policies before delegating broader work. GitHub checks and owner decisions remain separate. No example grants merge or release authority.
