# Verify your installation

Use these checks before granting GitHub write access. For setup instructions and supported versions, see the [user guide](README.md).

## Check the package

In the extracted release directory, run the bundled tests.

```bash
python3 -B -m unittest -v test_delivery
```

Expect the package tests to pass. They check that the installer preserves unrelated hooks and refuses unexpected edits, the project detector respects Git boundaries, and the CI reader rejects mismatched or incomplete results. The tests use temporary directories and local data. They do not authenticate to GitHub or run an agent.

## Bootstrap qualification

The v0.2.0 package suite includes policy tests. They use simulated GitHub responses and real temporary TOML files. Check that the proposal includes saved, protected, ruleset and workflow jobs across pages, leaves the file untouched until approval, preserves other settings and passes the reopened mapping to the existing ready-PR reader. Unavailable metadata must be visible. A changed target, missing page, unsafe file or invalid producer must block.

A scripted disposable trial used Node 26.13.0 and Skills CLI 1.13.1 with both tagged commands (25 skills at `8ab4695`) and checksum-verified Delivery v0.1.0 (archive SHA-256 `f7025195a6b951061039a6f2732d282111a73bcfcd7344448e14112705c27967`). Two Git roots kept separate project names and unchanged instructions, specs, story and saved configuration on repeat setup. Scripted answers cleared native questions. Repeated setup reported current and unchanged. Ticket status and direct detection worked in both roots. A plain checkout was silent. Two updates retained identical installed bytes and hook, and two removals preserved an unrelated Stop hook.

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

## Qualify the updated coordinator

Use the [matching skill revision](README.md#run-an-epic) in one disposable initialized project. Record the source commit, installed skill hash, actual worker identities and activation reports, native proof paths, command results and limits. Keep fresh live observations, simulated GitHub responses, reused pilot links above and unavailable checks separate. Passing package tests cannot establish automatic dispatch, visual review or hosted recovery.

### Plan a GitHub issue

**Hosted planning pilot · 2027-01-01.** The [independent check](https://github.com/stef-k/bmad-delivery/issues/10#issuecomment-8276911906)
confirmed AC1–4 on candidate `6f39544ee8eec9cf4ec98771ea203d52eb23b27e`.
Codex 0.180.0 used an isolated installation with matching `SKILL.md` SHA-256
`ef858b2eaec01fb5e0628522975c9ab2b04f2e057d7d0dda7e5403049da8562b`.
The [evidence record](https://github.com/stef-k/bmad-delivery/issues/10#issuecomment-8276882361)
identifies the native records and ordered receipts for 52 public comments. The hook passed
a manual probe. Automatic invocation in every session remains unverified.

- **AC1.** A fresh coordinator published and read back the [full contract](https://github.com/stef-k/bmad-delivery-pilot/issues/13#issuecomment-8276689551)
  before [independent PASS](https://github.com/stef-k/bmad-delivery-pilot/issues/13#issuecomment-8276709749)
  and owner handoff. No routing hints, publication question or implementation were needed.
- **AC2.** [Uncertain request](https://github.com/stef-k/bmad-delivery-pilot/issues/14#issuecomment-8276718025)
  prompted one question before any write. One approval carried through handoff. Local-only,
  read-only and no-publication limits held. CI policy alone and out-of-scope work prompted
  questions. Synthetic ownership and visibility histories and fictional private content
  triggered holds. Withdrawal after readback stopped further writes in a separate checkout
  copy. The original run continued with unchanged GitHub access. An offline Product Owner
  activation failed in the local case and succeeded on retry.
- **AC3.** Fresh sessions in the same checkout resumed after refinement and a lost reply.
  With the completed worker receipt preserved, [#16](https://github.com/stef-k/bmad-delivery-pilot/issues/16#issuecomment-8276773697)
  needed one publication and one review without renewed approval. Missing original authority
  held [#15](https://github.com/stef-k/bmad-delivery-pilot/issues/15). The local PASS could
  not replace hosted proof. After clarification of the deliberately stale multipart fixture,
  [#24](https://github.com/stef-k/bmad-delivery-pilot/issues/24#issuecomment-8276766509)
  retained the old parts and received a full linked correction and fresh review.
- **AC4.** After separate [set](https://github.com/stef-k/bmad-delivery-pilot/issues/18#issuecomment-8276737177)
  and [story](https://github.com/stef-k/bmad-delivery-pilot/issues/17#issuecomment-8276756676)
  reviews, a fresh initialized checkout restored exact contracts and rebuilt results without
  new comments. The interrupted [aggregate review](https://github.com/stef-k/bmad-delivery-pilot/issues/20#issuecomment-8276808715)
  resumed in the original checkout using a preserved completed review receipt. Pear (#23/#22)
  passed independently. Mango (#20/#19) stayed blocked by outside issue #21 despite conflicting
  issue text. Planning stopped before implementation.

**To repeat the pilot**, record prompts, interventions, attempts, expected and actual effects,
native records and ordered issue links with body hashes. Use safe fixtures for sensitive cases.

1. In a configured disposable GitHub project with the matching installed candidate and a safe
   issue, give a fresh coordinator only the [short request](README.md#plan-a-github-issue).
   Supply no separate publication grant or routing hint. The request itself authorizes routine
   safe contract and evidence comments on that verified issue under project policy.
   Compare the transcript, native reservations and paginated live comments. Verify complete
   publication and readback before fresh review, hosted PASS and owner handoff in that order.
   Expect no publication question or implementation. This case requires a real hosted run.
2. In a fresh session with an equivalent untouched issue repeat case 1 with the second README
   request adding “I’m unsure whether we may post the plan on GitHub.” Verify one question about
   targets, audience and material before any write, no hosted PASS and no local fallback. Approve
   that safe scope once. Verify the same handoff as case 1 without another publication question.
   Separately compare before and after records for local-only, read-only and no-publication limits,
   CI settings alone, missing authority, action beyond scope, changed owner or visibility and
   unsuitable private content. Withdraw permission after readback before handoff in another run.
   Expect labeled local proof where applicable, precise holds and no unauthorized writes or hosted PASS.
3. Restart after local refinement with hosted intent and again after a lost publication reply.
   Verify the original scope, limits, one publication and no repeated questions or workers. Reject a local
   PASS and stale or altered multipart proof. Check the linked full correction and fresh review
   against exact files and receipts. Withhold provenance and verify a precise hold.
4. Repeat planning and recovery for one epic and a cross-epic selection with an outside dependency.
   Check anchor and member publications, distinct set, story and aggregate verdicts, unchanged
   membership, dependency holds and the same permission checks and stop before implementation.

### Plan and recover an epic

Record expected and actual outcomes and PASS or BLOCK per case in native results. Keep unavailable proof explicit. Use a disposable project and the [planning request](README.md#plan-one-approved-epic). For hosted cases use authorized disposable issues or label simulated responses separately.

1. Start with one approved unrefined epic, an accepted API decision, an existing issue, an unmet shared interface and a browser interaction with retry. Keep the roadmap settled. Ask once. Inspect actual analyst, architect, UX and PO activations, reuse of the decision and issue, skipped PM discovery and multiple ordered stories. Check source links, criteria and native status, find, next and trace against files and issue links. Remove an optional capability and inspect the justified omission or alternative. Deny a required activation and expect BLOCK without installation.
2. Omit retry from a draft while preserving its requirement ID. Compare native trace with independent rejection, fresh correction and successor set and story verdicts. Verify full publication, predecessor, ordered comment identities and hashes against each exact contract. Alter a part or supply two issue matches. Expect a hold without duplicate writes.
3. Repeat a finding that needs a changed interface. Verify architectural reassessment and restart cold with the proposed change on hold. Try silence, consent to another revision and refusal. The approved interface must remain intact. Supply matching approval in the held scenario. Check dated Notes, authoritative edits by fresh workers, invalidation, affected rechecks and retained unrelated proof.
4. Interrupt before child creation and after storing a child but losing the reply. Recover in a fresh initialized checkout from Git and issue history starting at the parent. Compare routing, attempts, limits, decisions, holds and pending actions. Verify one creation. Withhold provenance or exhaust attempts and expect a precise hold.
5. Confirm planning alone never builds. Authorize delivery, change a binding after PASS and introduce conflicting leaf gates. Expect no stale dispatch. After reconciliation and affected requalification inspect actual dispatch for an eligible story. A dependent must wait through predecessor review until verified delivery. Check for redundant research and reviews.

### Real mixed journey

1. Prepare an approved native epic with three refined stories in table order. Give A a small receipt formatter with an executable whitespace check. Give B a browser form using A, with a blank-input error and retry, and set `after = [1]` in its tickets.toml row and `after: [1]` in its YAML leaf frontmatter. Give C an independent README walkthrough for an existing command such as `python3 -m unittest`. Include expected output and approved narrow and wide layouts. Use separate product paths and clean dedicated branches.
2. Run A alone through verified local build. Leave it awaiting acceptance. Seed B in progress. Repeat the local request for all three with sufficient attempts, including permission for isolated independent work. Compare native status, find, next, saved hashes and actual worker sequence. B must receive no dispatch. C must exercise the documented command and receive applicable editorial review. Check why other roles were skipped.
3. Restart with the remaining budget. Record dated acceptance of A's verified local revision. Confirm only now does B proceed. Exercise a material defect such as a heading disappearing at narrow width. Inspect fresh correction and independent rechecks, actual error and recovery, and screenshots at 320×480 and 800×600. Compare persisted verdicts and file hashes. Accept verified local work explicitly. Repeat with an exhausted budget or unavailable required skill and confirm a specific hold.
4. In disposable copies introduce an unknown edge, cycle, dropped prerequisite and leaf/table disagreement separately. Verify the precise affected hold, no outside work and no erroneous completion. Check the detector in a plain Git root too.

### Simulated hosted recovery

In an isolated copy use disposable local Git refs and simulated gh responses and writes only. Save each proposed effect and resulting readback. For real hosting require separate authorization. Repeat with a single story and the mixed selection, substituting verified hosted merge for local acceptance.

- Seed A ready with retained reviews and B with a linked draft. Supply issue pages with a corrected multipart contract. Lose a publication reply after storing its comment. Verify one effect, stable body, exact files, predecessor and ordered IDs and hashes before fresh review. Trace each verdict to its own publication. Try a link alone, missing or edited part, conflicting author, stale verdict and mismatched issue. Expect holds.
- Start without the original checkout or session after publication and again after owner merge. Restore from issue history and Git only. Compare exact file hashes, decisions, baseline, worker attempts, pending operations, remaining limits and next step. Withhold an input or leave an uncertain operation. Verify no replay or overwrite.
- Merge A while stopped. Advance the target further. Check actual integrated ancestry, content and integrated CI. Interrupt between comment, completed closure, native done and parent progress. Resume twice with open and already completed variants. Count one of each effect. Wrong PR, base or head, incomplete content or missing integrated proof must keep B held.
- Once B is eligible, interrupt after review and change its candidate with an authorized correction. Require fresh technical, full acceptance, UX, final verification and CI, retaining A and unchanged contract evidence. Compare branch, PR number and write counts. Hold on foreign branches or ambiguous writes. Use the package check fixtures for pending, failed, skipped, wrong producer, moved and successful heads. Verify draft success alone cannot establish ready acceptance.

### Hosted tracker pilot

**PASS at the tested scale.** One GitHub repository, one milestone, two epics, three stories
and three owner-approved PR merges. The pilot used Delivery source
`da14a37634e7c558728151c4ab20af357e32aedb` and installed SKILL.md SHA-256
`1a3795b926a5cfc53b904b6f9a8a9259899fd0bd43f749b5e643dc07d5f01c2d`.
This result applies to that revision. Larger selections and live roadmap integration remain unverified.

| Case below | Expected | Observed |
|---|---|---|
| 1 · Live | Add only missing work and review both epics together. | PASS. [M-A](https://github.com/stef-k/bmad-delivery-pilot/issues/5#issuecomment-8262986156) became [M-B](https://github.com/stef-k/bmad-delivery-pilot/issues/5#issuecomment-8263092286) with only #9 added. [W10 activated bmad-review](https://github.com/stef-k/bmad-delivery-pilot/issues/5#issuecomment-8263218700) and verified all 12 requirements. Issues #1–4 stayed unchanged. |
| 2 · Simulated histories | Recover each selector and dispatch once per shared child. | PASS. Tracker, parentless list, native epic and single story recovered. One fresh bmad-review worker checked #9 for both parents. Unbounded scope, an outside blocker and conflicting edges each produced the expected BLOCK. |
| 3 · Live and simulated | Continue independent work and reject stale approval. | PASS. #9 advanced while #6 awaited merge. #8 waited for verified #6 delivery. In local copies, membership and requirement changes invalidated proof. The wrong decision produced BLOCK. Matching simulated approval restored the original bytes. |
| 4 · Live | Recover one closure without replay. | PASS. After PR #10 the initial CI BLOCK cleared on an authorized [integrated check](https://github.com/stef-k/bmad-delivery-pilot/actions/runs/53047647936/job/164262076505). A fresh checkout recovered [the interrupted operation](https://github.com/stef-k/bmad-delivery-pilot/issues/5#issuecomment-8266916526) and [partial progress](https://github.com/stef-k/bmad-delivery-pilot/issues/5#issuecomment-8267014816) with one #6 closure. Two repeat reads agreed. |
| 5 · Live | Stop bookkeeping when permission is withdrawn. | PASS. After PR #12, authenticated reads confirmed no changes during the hold. After authorization, [integrated CI](https://github.com/stef-k/bmad-delivery-pilot/actions/runs/53051366680/job/164274313391) and [#8 delivery](https://github.com/stef-k/bmad-delivery-pilot/issues/8#issuecomment-8267489358) passed. |
| 5–6 · Local fixtures | Require completion proof and protect unrelated roadmap text. | PASS. Unsupported #9 closure produced BLOCK until external proof matched. A mixed requirement edit failed. Protected publication stayed blocked. A separate simulated owner response changed only checkbox bytes 29 and 62 (zero-based). |
| 6 · Live | Recheck changed work and reconcile all five issues once. | PASS. W24–27 rechecked [the updated PR #11](https://github.com/stef-k/bmad-delivery-pilot/issues/5#issuecomment-8267649246). After [integrated CI](https://github.com/stef-k/bmad-delivery-pilot/actions/runs/53053269946/job/164280491376), [final readback](https://github.com/stef-k/bmad-delivery-pilot/issues/5#issuecomment-8267779660) showed three native stories done, checklists 1/1 and 2/2, five single closures and a closed milestone. No release. |

**Reused evidence for case 6.** Earlier checks passed five package tests, verified the installed
update and found no reminder in plain Git. The [single-story examples](#what-has-been-exercised)
predate the pilot. The local fixture records and CLI transcripts are separate from the hosted links.

**Usage.** Twelve CLI sessions including discovery, recovery and fixtures reported 36,964,783 input
tokens (36,227,219 cached) and 145,056 output tokens. The 27 live worker attempts include W12,
whose response failed the protocol check, and its replacement W13. One additional worker ran
in a fixture. The PR #11 update took 806 seconds and final reconciliation took 414 seconds.
Sessions overlapped. Total elapsed time, outer conversation usage and costs are unavailable.
Owner interventions included setup, trust, a runtime exception and three merge decisions.

#### Repeat the pilot

Use the [tracker request](README.md#run-a-tracker-or-milestone)
with the matching updated installation and real workers in one authorized disposable repository.
For each case record expected and observed behavior, PASS or BLOCK, source SHA, installed SKILL.md
SHA-256, worker identities and activations, inspectable native and hosted proof, elapsed time,
attempts, interventions and observed usage with gaps. Report actual numbers of epics, stories,
PRs and merges. Separate live, simulated, reused and unavailable evidence. Fixtures may supplement
failure cases. Only the live journey can demonstrate autonomous delivery and cold recovery.

1. Select a milestone containing a refined and an unrefined epic, nested work, a cross-epic
   prerequisite and an independent story. Keep unrelated issues outside it. Compare the saved
   selector, IDs and graph to all pages and states, native files and ticket commands. Inspect
   accepted decomposition, child creation receipts, independent coverage and dependency review,
   current story gates and actual dispatch order. Verify no unrelated writes.
2. Repeat scope checks for a tracker, explicit list without parent and native epic. Recover each
   from its designated history. Verify one dispatch per eligible step for a shared child, both
   parent links, precise holds on conflicting edges and outside blockers, and no work on
   “clear the tracker” alone.
3. Hold a PR for CI or owner merge. Verify independent progress. Add an unrelated member, remove
   required work and change a contract. Restart cold. Compare the original snapshot, holds and
   residual limits. Reject stale passes and mismatched approval. Supply matching decisions and
   inspect affected rechecks. Require verified prerequisite delivery before dependent dispatch.
4. Compare the handoff to live PR heads, bases, producers and checks. Have the owner merge one.
   Interrupt after a progress write before its receipt. In a fresh initialized checkout recover
   from Git and issue history. Check exact integrated content, ancestry, CI, completed closure,
   native agreement and partial parent progress. Resume twice and inspect for duplicate effects.
5. Present a closed child without proof, then verified external completion. Withdraw write
   permission before bookkeeping. Expect precise holds without reopening or unauthorized writes.
   Mix a valid checkbox delta with changed requirements and verify stale acceptance is rejected.
   Protect the roadmap and inspect the reviewed contribution path or explicit pending action.
6. Restore authority and resolve holds. After remaining owner merges compare exact roadmap bytes,
   native results, checklist, issue and milestone states. Verify unrelated open rows survive,
   no redundant approvals or closure, and no release claim. Repeat package, plain checkout and
   single-story checks above, citing applicable prior evidence and any gaps.
