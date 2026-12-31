# Verify your installation

Use these checks before granting GitHub write access. For setup instructions and supported versions, see the [user guide](README.md).

## Check the package

In the extracted release directory, run the bundled tests.

```bash
python3 -B -m unittest -v test_delivery
```

Expect three passing tests. They check that the installer preserves unrelated hooks and refuses unexpected edits, the project detector respects Git boundaries, and the CI reader rejects mismatched or incomplete results. The tests use temporary directories and local data. They do not authenticate to GitHub or run an agent.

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
