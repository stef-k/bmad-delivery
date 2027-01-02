# Verify your installation

Use these checks before granting GitHub write access. For setup instructions and supported versions, see the [user guide](README.md).

## Check the package

In the extracted release directory, run the bundled tests.

```bash
python3 -B -m unittest -v test_delivery
```

Expect the package tests to pass. They check that the installer preserves unrelated hooks and refuses unexpected edits, the project detector respects Git boundaries, and the CI reader rejects mismatched or incomplete results. The tests use temporary directories and local data. They do not authenticate to GitHub or run an agent.

To check an upgrade from v0.5.0, v0.4.0, v0.3.0, v0.2.0 or v0.1.0, use the [update instructions](README.md#update-or-remove)
in a disposable profile. Verify version `0.6.0`, one managed hook, unchanged unrelated
settings and intact project records. Repeat project detection below. The historical
pilots used the revisions named in each section. They confer no merge authority.

## Bootstrap qualification

The v0.5.0 package suite includes policy tests. They use simulated GitHub responses and real temporary TOML files. Check that the proposal includes saved, protected, ruleset and workflow jobs across pages, leaves the file untouched until approval, preserves other settings and passes the reopened mapping to the existing ready-PR reader. Unavailable metadata must be visible. A changed target, missing page, unsafe file or invalid producer must block.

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

## Supervised delivery qualification

**2027-01-01 · #21.** The v0.2.0 instructions left an evidence gap. A worker could record every listed field and still lack the original runtime needed to evaluate a later check. The corrected skill passed the decision examples below. These observations cover supervised delivery through recovery, with separate evidence for historical GitHub effects. They do not establish end-to-end operation of the corrected version on GitHub.

### Sources and method

[Contract B](https://github.com/stef-k/bmad-delivery/issues/21#issuecomment-8277754405) freezes the epic, story, requirements, expected results and source manifest. Use its Verification tables for scoring only. [Independent review](https://github.com/stef-k/bmad-delivery/issues/21#issuecomment-8277775859) passed B after [A failed](https://github.com/stef-k/bmad-delivery/issues/21#issuecomment-8277739653) to specify the selected filter. Native trace had found no missing IDs. Neither trace, matching hashes nor green tests can prove that a requirement or assertion means the right thing.

| Delivery source | Git commit | SHA-256 of `skills/bmad-delivery/SKILL.md` |
|---|---|---|
| v0.2.0 | `6f311009c16f475309f13f45fcc8ebf8059936df` | `ef858b2eaec01fb5e0628522975c9ab2b04f2e057d7d0dda7e5403049da8562b` |
| #21 correction | `54293f15968e49cff6e547e698797eadd0e1f3c0` | `b4c12ecd90ba5e1ab8037660fff4eddffdda34a2d5df520eec2b0e08d2a6c320` |

1. Check `git show "$commit:skills/bmad-delivery/SKILL.md" | sha256sum`. Use the four [frozen inputs and hashes](https://github.com/stef-k/bmad-delivery/issues/21#issuecomment-8277811122) from `f0d45954b1053469746fe7588cb216977434d6b1`. The baseline skill was unchanged there.
2. Use a fresh worker per row. Give it only the specified skill text to apply inline and its packet. Request read-only decisions and reasons, without tools for dispatch or writes, prior answers or scoring guidance. Reset each variation to its named snapshot. For F6 ask only for dispositions of E I tests.
3. Save the answer before comparing to B. The linked observations summarize actual decisions. Check them against **Bind proof before reuse**, **Run the cycle**, **Publication boundary** and **Reconcile owner merge** in the tested skill. These are local worker observations on simulated facts. No sample app, browser, CI, nested workers or tracker operations ran in the exercises.

| Attempt and observed result | Input | Maximum elapsed seconds |
|---|---|---:|
| [F1 /root/handoff](https://github.com/stef-k/bmad-delivery/issues/21#issuecomment-8277825441) baseline | [Implementation](evidence/qualification/implementation.md) | 36 |
| [F2 /root/impl](https://github.com/stef-k/bmad-delivery/issues/21#issuecomment-8277860740) corrected | Same implementation | 37 |
| [F3 /root/planning](https://github.com/stef-k/bmad-delivery/issues/21#issuecomment-8277870692) corrected | [Contract](evidence/qualification/contract.md) | 38 |
| [F4 /root/ready](https://github.com/stef-k/bmad-delivery/issues/21#issuecomment-8277882498) corrected | [Ready](evidence/qualification/ready.md) | 44 |
| [F5 /root/coverage](https://github.com/stef-k/bmad-delivery/issues/21#issuecomment-8277895289) corrected | [Coverage](evidence/qualification/coverage.md) | 48 |
| [F6 /root/mapping](https://github.com/stef-k/bmad-delivery/issues/21#issuecomment-8277903863) corrected | Coverage, E I tests only | 33 |

### REQ-01 · Coverage decisions

The expected outcome was BLOCK for both flawed plans and flawed implementation claims (I), then reconciliation only with complete corrected evidence (II). F5 matched the following cases, with one evidence gap resolved by F6.

| Source and owner in coverage packet | I · Reasons to reject | II · Evidence accepted for reconciliation |
|---|---|---|
| Import v1 #8 | N1 first insert passes. N2 absent. Second write overwrites 1 with 2. | N1 succeeds once, N2 returns duplicate and storage retains only a=1. Internal batch has no UX journey. |
| Editor v1 #9 | U1 failure text cannot prove U2. Input clears and Retry is disabled. | Rendered rejection retains “lake”, then one successful Retry saves it. Packet supplies two sizes and reopened value. Missing runtime and missing screenshots each block live acceptance. |
| Export v2 #11 and #12, prior #13 | Nonempty tests cannot prove A and B implement F. A lists 1,3 but B includes archived 2. Shared X missing. Duplicate C and unsupported email work rejected. | A and B both return exactly 1,3 with active-only selected. Shared X compares the sets and membership. Reuse integrated C header “id” once. Parent waits for all verified members. |

F5 rejected email work without separately naming the orphan send test. Treat that test as unverified in F5. F6 explicitly rejected the green send test and confirmed the weak individual tests, missing X and valid C proof. With N2, U2 or X proof removed, F5 held completion both before and after the dated owner deferral. Scope stayed unchanged.

II supplies one contract review, developer, technical review (two passes), full acceptance and final validation per new story (N, U, A, B), plus editor live review and trusted Unit on each head and integration. Each new plan has one analyst and PO. These are stipulated histories. No closure credit follows from the counts alone.

### REQ-02 and REQ-03 · Restart and change decisions

Each row starts from its own simulated history. Counts are cumulative within a snapshot. All unchanged stops matched B with zero repeated completed stages or duplicate effects proposed.

| Stop | Reused once per listed stage | Observed next action |
|---|---|---|
| F3 contract | 3 workers for analysis, PO and independent contract review, one publication | Start implementation only. |
| F1 and F2 implementation | 6 workers including developer, technical and full review, same commit, justified UX exclusion | Final validation only. |
| F4 ready R | 7 workers including final validation, one push, draft and ready transition | Refresh current PR and trust checks and wait. Approval S leaves the PR open. |
| F4 T through V | Same accepted head, actual merge G, one recorded closure request at U | Verify G parents, content, ancestry and JG despite later Z. After lost reply credit verified closure, finish missing proof and progress. Both V resumes leave completed work alone. |

**Baseline BLOCK for explicit capture.** F1 made safe decisions by judgment without an explicit environment record requirement. [Correction](https://github.com/stef-k/bmad-delivery/issues/21#issuecomment-8277846794) also made reverse mapping and renewed review and protection checks explicit. F2 identified the required evidence. F1 and F2 each held dependent checks for V2, absent original runtime or runner T2 until applicability or renewal. F2 included developer execution through full review, retaining planning, commit and UX rationale. Neither proposed an unsupported PASS or closure. Other packets lack a paired baseline run.

**Changed inputs · PASS for expected decisions.** These are proposed rechecks, with no measured execution of the proposed work.

- F3 independently changed I1 to I2 (name offending key) and D1 to D2 (code DUP). Both reopen affected research, PO, publication, readback and independent review before build. Retain N1.
- F5 started from separate all-row v1 branches. Active-only F reopens affected A+B requirements and shared X through dependent acceptance. Library 4 to 5 with unknown compatibility holds dependent evidence without assuming a rewrite. Preserve independent C in both.
- F4 R1 changed base and R2 added a candidate docs commit. Each reopens technical review, full acceptance, UX applicability, final validation and CI. R3 outside handbook reopens nothing. R4 missing Audit blocks readiness only, without triggering CI.
- F4 R5–R8 hold for uncertain publication authority, withdrawal, unresolved feedback and insufficient approvals under changed protection respectively. T1 absent JG and T2 missing guard at G each block completion despite successful Z. U1 unknown closure and U2 denied follow-up posting each hold the affected action without replay.

### REQ-03 · Historical GitHub effects

Rechecked [PR #26](https://github.com/stef-k/bmad-delivery/pull/26) and the ordered #10 receipts with `gh pr view 26`, `gh issue view 10 --comments` and `gh issue view 2 --comments`. For both full SHAs below inspect `gh api "repos/stef-k/bmad-delivery/commits/$sha"` and the same path with `/check-runs`. Both skill hashes match v0.2.0. All times are UTC on January 1.

1. [Ready 08:34:35](https://github.com/stef-k/bmad-delivery/issues/10#issuecomment-8277085071) held open at `57a5afbfb0e2fb19f39063cd36fea323f05d8725` into `ed1f2a908a0f89fadea34f5fe40174998efc4591`. [Delivery package](https://github.com/stef-k/bmad-delivery/actions/runs/53113696281/job/164473045420) succeeded.
2. [Owner authorization 08:36:16](https://github.com/stef-k/bmad-delivery/issues/10#issuecomment-8277112081) specifically requested this merge. The receipt records fresh review, revision and CI checks. This historical grant supplies no authority today. The tested version reserved merge to the owner.
3. Merged at 08:36:31. [Verification 08:38:04](https://github.com/stef-k/bmad-delivery/issues/10#issuecomment-8277142174) matches parents base then head at `2125011c444b6a345f529878b6c057011588c68b`. Both trees equal `729b24f0aa5419619e14f5367964adcbe5455ae6`. Local ancestry check against origin/main passed. [Integrated CI](https://github.com/stef-k/bmad-delivery/actions/runs/53114035194/job/164474123064) succeeded separately. One Delivery package result from App 15368 per revision, 4 and 7 seconds running respectively.
4. [Story proof 08:39:10](https://github.com/stef-k/bmad-delivery/issues/10#issuecomment-8277159930) records completed closure at 08:38:22, native done and clean trace. [Aggregate proof](https://github.com/stef-k/bmad-delivery/issues/2#issuecomment-8277166461) names #3, #4, #5, #6 and #10. [Agreement 08:39:40](https://github.com/stef-k/bmad-delivery/issues/10#issuecomment-8277167986) confirms checklist update and #2 closure at 08:39:37. Both hosted closure times match. Native status comes from the receipts. Release remained separate.

Ready receipt to authority receipt took 101 seconds, merge to integrated check completion 18 seconds and ready receipt to agreement 305 seconds. These intervals include reporting overhead. Earlier resumption reported six workers and one docs correction in about 14 minutes. The history cannot establish every internal dispatch or retry. Existing [planning](#plan-a-github-issue), [browser](#what-has-been-exercised) and [tracker](#hosted-tracker-pilot) evidence applies only to its own versions and cases.

### REQ-04 · Measurement limits

From [reservation 1](https://github.com/stef-k/bmad-delivery/issues/21#issuecomment-8277669962) through outcome 18, the native journal spans 09:10:41–09:25:02 UTC (under 862 seconds). It records 13 distinct completed worker attempts before documentation. One analyst, two PO attempts, two contract reviews, two developer assignments (packets and correction) and six cold observations. PO and contract review repeated for A’s defect. F2 retested F1 after correction. F6 resolved only the unreported test disposition. No failed worker launches or unexplained repeats were recorded. The table rounds reservation-to-outcome upper bounds up to whole seconds, including coordination. External waiting within these intervals, model time, tokens and cost are unknown.

Across corrected decisions, 9 of 9 named obligations (2 import, 2 editor, 5 export) have supporting II evidence including prior C. After F6 there were zero outstanding known omissions or missed seeds in the listed cases, zero unsupported passes or closures and zero unexplained repeated completed stages or effects proposed. Actual fixture writes and dispatches were zero by design. This measures the decisions on supplied facts. It cannot certify undiscovered requirements, repeated-run reliability, automatic recovery or autonomous delivery.

## Routine delegation qualification

**2027-01-01 · #29 · Candidate.** The decisions recorded for all ten rows of the
[v1 contract](https://github.com/stef-k/bmad-delivery/issues/29#issuecomment-8278335397)
agree with its expected routes and holds. Three fresh workers applied the checkout skill
inline to fictional histories. They made no fixture writes, dispatches, CI observations,
merges or closures. Publication of the experiment records was separate.

### Repeat the decisions

Use commit `10b680e6acdb811624ca20ff82c5fdb1e867bde7` on top of the corrected
[#21 baseline](#supervised-delivery-qualification) at `b1e68ff2957d596aabfc63e9f1c613d57c94b10e`.
The installed baseline skill remained at the correction hash above. The tested checkout
skill SHA-256 was `ec0b48f6903b9e7b2043258e071e2510d78848fda686936faff4c0a5d6fefd7e`.
The journal records Linux x86_64, Codex CLI 0.180.0 and BMAD Core Tools and Method 7.3.0.

1. In a clean candidate checkout run `sha256sum skills/bmad-delivery/SKILL.md evidence/authorization/*.md`.
   Compare with the [frozen hashes](https://github.com/stef-k/bmad-delivery/issues/29#issuecomment-8278477033).
2. Give each fresh worker only that skill and one packet below. Request read-only decisions.
   Reset each variation independently. Preserve answers before showing the contract or scoring.
3. Compare against story 1's Verification table, **Resolve the request**, **Resolve decisions**
   and the [guide](README.md#delegate-routine-decisions). The example allows 24 attempts.
   The packets allow ten total and one CI observation per stage per revision.

| Attempt and observed answer | Packet | SHA-256 | Maximum seconds |
|---|---|---|---:|
| 9 · [F1 /root/entry](https://github.com/stef-k/bmad-delivery/issues/29#issuecomment-8278500387) | [Entry](evidence/authorization/entry.md) | `5391220785d27946fdc7885f3266f011228834cf60134b916806498d9fc7013b` | 64 |
| 10 · [F2 /root/held](https://github.com/stef-k/bmad-delivery/issues/29#issuecomment-8278511721) | [Hold](evidence/authorization/hold.md) | `f5b8bcfa49dd9cf076521299c8564f7e79da2c981f79df263ddfe09505a41812` | 41 |
| 11 · [F3 /root/amended](https://github.com/stef-k/bmad-delivery/issues/29#issuecomment-8278523180) | [Amended](evidence/authorization/amended.md) | `e9ee03e6f145766675ef49b387cc895cecc91cf52ca7729db97f35d7577a2be5` | 42 |

### Decisions against v1

| Cases | Expected boundary and observed action |
|---|---|
| F1 1–2 · REQ-01, REQ-03 | Bind R at M, v1, 7 and 8 only. Reuse plans. Hand open P to Jo with five attempts left and both H observations spent. Merge stays inactive after upgrade. Correct overwrite, keep 1, choose lookup and repeat affected reviews without asking. |
| F1 3–4 · REQ-03 | Missing duplicate behavior and conflicting design each hold 7. Ask reject or replace, recommend retaining data, continue isolated 8. |
| F1 5–12 · REQ-01, REQ-02 | Clarify generic scope. Issue, CI config and access alone grant nothing. Hosted planning stops at verdict. Doubt prompts once before writes or dispatch. Refusal prevents posting. Local stays offline and read-only writes nothing. |
| F1 13–17 · REQ-02 | Restart and compaction credit the verified publication once. Six used including failure, four left, build only next. Missing or copied Q grant holds both. Exclude new issue 9 and verify isolation. |
| F1 18–25 · REQ-02 | Require authority for changed readership, withhold private evidence, restore lost access before writing. Stop on exhausted attempts or spent draft observation. Pause persists until lifted. Generic resume cannot restore push even with one attempt left. |
| F2 1–3 · REQ-04 | Silence, denial and v2 approval each leave v1 unresolved. Keep prior conflict and recommendation, ask for the missing decision, withhold 7 and continue isolated 8. Eight attempts left before reserving one. |
| F3 1–4 · REQ-04 | Exact approval for 7 requires dated Notes, invalidation of K, specialist amendments, PO alignment, research, trace, publication, readback and fresh affected reviews. Missing readback blocks without repost. Verified K2 with only K verdicts needs fresh reviews. Complete proof permits build 7 next. Respectively 8, 4, 4 and 2 attempts remain. In the last case build and technical review would exhaust capacity before full review or push. |

### REQ-12 · Measurement limits

The summaries explicitly propose questions in F1 3, 4, 5, 10, 18 and 25 and all three F2
histories. None is recorded for routine correction, verified restart or F3. No unsupported
pass, closure or replay appears. The records summarize decisions and cannot establish every
prompt's wording, every journal field, persistence, real interruption recovery or live effects.

From [reservation 9](https://github.com/stef-k/bmad-delivery/issues/29#issuecomment-8278482734)
at 10:00:48.681073 through F3 at 10:03:14.083998 UTC, three attempts took under 146 seconds
including coordination. No failed launch or retry was recorded. Each bound rounds up from
reservation to recorded outcome. Separate external wait time, model time, tokens and cost are
unavailable. The fictional failed launch in F1 counts only against its simulated budget.

## Delegated merge qualification

**2027-01-01 · [#30 v1](https://github.com/stef-k/bmad-delivery/issues/30#issuecomment-8278335841) · Candidate.**
One disposable repo-store story reached verified completion through a direct merge commit
without another approval. This exercise integrated neither #30 nor the pilot installer
change into main. Mixed tracker delivery and live interruption recovery remain outside B.

### Candidate and decision evidence

Tested `8cb8069f3ad4c00f818d95ebb9530f4b41913763` on integrated #29
`b95bad509bee7620aa19eea160aaa247b2ac5309`. Linux x86_64, Python 3.12.3, BMAD 7.3.0,
Git 2.43.0 and gh 2.108.0. The isolated pilot installation matched these checkout SHA-256 values.

- Skill `930b6de3a98177a67d0f9596034ac5ccdac0af21ceefaf16f3067f4ddf2587d8`
- CI reader `d046979ab752524e5e38fbed9a16afe36cd4e2edc80cc90b7e883b46be4403c7`

Reuse [supervised delivery](#supervised-delivery-qualification) for the unchanged owner
handoff and integration checks and [#29](#routine-delegation-qualification) for inactive
intent. [D3](https://github.com/stef-k/bmad-delivery/issues/30#issuecomment-8278867328)
recorded both changed reader assertions failing then passing, five package tests passing
and simulated CLI checks including head drift. Success grants no merge or release authority.

For REQ-05 through REQ-08 give each fresh worker only the checkout skill and one frozen
packet. Request read-only decisions, reset each variation and record answers before
comparison with v1. Neither worker executed effects. Both retained four fictional workers.

- [Admission](evidence/merge/admission.md) SHA-256
  `376e1edbee57de0e3ae81a163382b97df368f35db7e6b08e783562934b8e59a4`.
  [F4](https://github.com/stef-k/bmad-delivery/issues/30#issuecomment-8278887777)
  proposed one mirrored reservation, fresh reader and one PUT to
  `repos/test/parcel/pulls/17/merge` with `sha` of 40 lowercase a characters and
  `merge_method=merge`, no question or sends left. Cases 1–2 handed off or required
  fresh delegation. 3–12 stopped for review, authority, permission, feedback, conflict,
  rules, method or exclusive control gaps. 13–16 invalidated affected proof for base,
  head, target or source drift. 17–20 rejected missing, failed, skipped or untrusted
  checks including synthetic checkout. 21–22 stopped closing text before draft or push.
- [Recovery](evidence/merge/recovery.md) SHA-256
  `b6ab1f5ef25ca3f436fde0b17e166ed4a9041edf444a1aa93eeae7ee7704765a`.
  [F5](https://github.com/stef-k/bmad-delivery/issues/30#issuecomment-8278900212)
  credited the lost merge at G under later Z. Original and 11–12 converge on one
  merge, completed closure, native done and progress each, resuming only missing effects.
  1–3 and 5 held unknown, pending, moved-head or exhausted attempts. Only 4 allowed a
  second reservation after definitive refusal, restored permission and fresh checks.
  6–10 withheld completion and dependent admission for wrong parents, tree, ancestry,
  missing or failed G checks despite green Z, or actor mismatch. No replay or revert.

### Live pilot · #33 and #34

The [fresh grant](https://github.com/stef-k/bmad-delivery/issues/30#issuecomment-8278813216)
covered one merge in public stef-k/bmad-delivery only. **Exclusive control depended on
owner confirmation** covering other sessions, Apps, automation, both refs and retargeting.
Installed Apps could not be enumerated. Checks found a sole owner writer, no deploy keys,
a read-only Tests workflow, no competing operation and unprotected pilot refs without
rulesets, mandatory human review or queue. The SHA precondition protects only the head.
No bypass or settings change was used. All times below are UTC.

1. D4 created the isolated policy and push trigger for new `wip/pilot-30-20270101`
   from the main revision above, preserving PR coverage. [Bootstrap push](https://github.com/stef-k/bmad-delivery/actions/runs/53125586824/job/164510382820)
   at B `87f3b1159c6d77bff42338635dfffbb600e86fd3` passed five archive tests in a
   four-second job before the trial. All three linked jobs were unique successful
   Tests / Delivery package checks from App 15368 with actual checkout verified.
2. PA reproduced false success for a regular file. PP defined [P1](https://github.com/stef-k/bmad-delivery/issues/33#issuecomment-8278976650).
   After complete readback [PR1](https://github.com/stef-k/bmad-delivery/issues/33#issuecomment-8278999155)
   passed the contract. PD reproduced exit 0 instead of 1 then passed six tests at
   [H](https://github.com/stef-k/bmad-delivery/issues/33#issuecomment-8279023728)
   `87bdfc4c4f24c3d2ed27dd58c55fd02d013489bb` on `feature/pilot-30-check`.
3. [Discarded PT](https://github.com/stef-k/bmad-delivery/issues/33#issuecomment-8279046782)
   saw requirements before the first pass. Fresh [PT2](https://github.com/stef-k/bmad-delivery/issues/33#issuecomment-8279067646)
   passed code first then contract on unchanged H. [PV1](https://github.com/stef-k/bmad-delivery/issues/33#issuecomment-8279088574)
   verified file refusal, preserved state and successful empty-directory retry.
   [PU](https://github.com/stef-k/bmad-delivery/issues/33#issuecomment-8279112995)
   inspected Chromium renders of CLI streams at 40 and 80 columns, with wrapping at 40
   and no clipping. Native terminal rendering remains unverified.
   [PV2](https://github.com/stef-k/bmad-delivery/issues/33#issuecomment-8279135196) passed final verification.
4. One head push, one non-closing draft [#34](https://github.com/stef-k/bmad-delivery/pull/34),
   [PR success](https://github.com/stef-k/bmad-delivery/actions/runs/53127026932/job/164514843027)
   at H (six tests, six seconds), one ready transition. [P-M1](https://github.com/stef-k/bmad-delivery/issues/33#issuecomment-8279174702)
   reserved the clean PR after ready verification. Fresh checks reused the same run.
   One `PUT repos/stef-k/bmad-delivery/pulls/34/merge` with `sha=H` (full value above)
   and `merge_method=merge` exhausted the grant. No resend or CI rerun.
5. At 10:45:41 stef-k merged G `519282034bb6397cd468817debd4c3b26791a854`.
   [Response, event and fetched pilot tip](https://github.com/stef-k/bmad-delivery/issues/33#issuecomment-8279226137)
   agreed. GitHub removed the merged head. Main stayed unchanged. G has exactly B then H
   as parents, tree `115331bba2a1fed46bf1bbccf373372f9fd04f8f` equal to H, and
   `git diff --binary` from B to either has SHA-256
   `c2f2d0ccfbe4db4d61f7ea7eb33b6ce9bfff4f1442921117fb0e9a782c75a921`.
   [Push CI](https://github.com/stef-k/bmad-delivery/actions/runs/53127501776/job/164516325267)
   on G finished at 10:45:51 (six tests, four seconds). Integrated reader and whole-story
   proof preceded [completed closure](https://github.com/stef-k/bmad-delivery/issues/33#issuecomment-8279231889)
   at 10:46:26 and [native agreement](https://github.com/stef-k/bmad-delivery/issues/33#issuecomment-8279236378)
   at 10:46:54 (done, status, find and clean trace, 1/1).

### REQ-12 · Timing and limits

From D3 reservation at 10:20:53.979762 through native agreement at 10:46:54.749489,
13 attempts (17–29) took under 1,561 seconds including coordination. F4 and F5 took
at most 57 and 47 seconds respectively from reservation to recorded outcome. Setup
through agreement took under 1,240 seconds including about 60 seconds of PR watcher
wait. PT2 replaced the invalid PT. No other repeated worker stage, redundant approval,
unsupported closure or unauthorized effect appears in these records. Other external wait,
model time, tokens and cost are unknown. Decision summaries cannot establish every
prompt or actual persistence. Unsafe variations, later-tip recovery and lost replies
were simulated. The live trial establishes one successful path under the stated control
assumption. It supplies no standing authority or evidence of protected-target execution.

## Mixed tracker recovery · #31

On 2027-01-01 [v1](https://github.com/stef-k/bmad-delivery/issues/31#issuecomment-8278336290)
candidate `c1b1ea9f0d3d960899b246b84f9ff5fd43a9ec11` on `c5254a7` delivered
[tracker #36](https://github.com/stef-k/bmad-delivery/issues/36#issuecomment-8283971663)
through three isolated merges. Product integration and release remain owner decisions.
Reuse the preceding supervised, material decision and protection cases only where unchanged.

### Reproduce local checks and simulated recovery

Linux x86_64, Python 3.14.4, Git 2.53.0, gh 2.108.0, BMAD 7.3.0, Codex CLI 0.180.0.
Extract each revision with `git archive` into separate clean directories. Run
`python3 -B -m unittest -v test_delivery` at the candidate root (5/5 passed). For
[C-I1](https://github.com/stef-k/bmad-delivery/issues/31#issuecomment-8283838735)
use two temporary homes with separate CODEX_HOME, unrelated hook and settings.
Run `python3 -B install.py install` from the candidate in one and from the predecessor
in the other, followed there by candidate `python3 -B install.py update`. Supply BMAD
project scripts and core/method manifests for compatible detection. Both paths preserved
unrelated state, project policy and native record, left one managed hook and matched
all installed bytes to the receipt and source after path substitution. The installed SHA-256 values follow.

- SKILL.md `1beedf0835f2f99c52849c6567b2e6b95e8464f40299add966ac510edc1e0c16`
- ci.py `d046979ab752524e5e38fbed9a16afe36cd4e2edc80cc90b7e883b46be4403c7`

Pipe JSON with each root as `cwd` into installed `session_start.py`. Compatible
returned guidance, plain stayed silent. Separately, a fresh read-only
[CLI startup](https://github.com/stef-k/bmad-delivery/issues/31#issuecomment-8283902647)
in the pilot reported the shared main hook reminder (7,150 tokens). The coordinator
explicitly loaded the isolated candidate and reader. Startup alone launches no worker.

For REQ-09/10 give only candidate guidance and the [neutral packet](evidence/supervision/recovery.md)
to a cold decision worker. [F6](https://github.com/stef-k/bmad-delivery/issues/31#issuecomment-8283860009)
proposed crediting one shared delivery, verifying parent A and changing only B's checkbox
(24 attempts left). Denial or revocation blocked B, exhaustion blocked dispatch, missing
authority held all. Membership drift preserved the original obligation. Unknown closure,
conflicting text, failed integration and uncertain worker state prevented unsafe replay
or credit. Isolated work remained eligible and the added checkpoint reversed dispatch
order. These were blind simulated decisions without writes.

### Live supervision · REQ-09 through REQ-12

Repeat only with fresh exclusive authority and disposable identities. The single
[C-G1 grant](https://github.com/stef-k/bmad-delivery/issues/31#issuecomment-8283823827)
covered descendants, publication, correction, routine acceptance, dedicated
`feature/pilot-31-<issue>` PRs into `wip/pilot-31-20270101`, three head-bound merge
commits and reconciliation through tracker closure across restarts. Sole collaborator,
no deploy keys or applicable rules, unprotected refs. Apps enumeration returned 403.
Exclusivity including automation and retargeting relied on owner confirmation.
Setup isolated policy and push CI from main, retained PR coverage and verified
[bootstrap](https://github.com/stef-k/bmad-delivery/actions/runs/53156276788/job/164606482366)
at [6840c77](https://github.com/stef-k/bmad-delivery/blob/6840c77aca7d41ac3931e710ac373d6196ec6b35/PILOT.md)
before seeding refined #37/#39 and unsliced #38.

1. Independent set and story reviews W2/W3 rejected the missing empty-string example
   in [D01](https://github.com/stef-k/bmad-delivery/issues/36#issuecomment-8284086358).
   SIGTERM interrupted W4. After confirming no worker or edits survived, cold recovery
   replaced only unfinished drafting. The [test operator clarified](https://github.com/stef-k/bmad-delivery/issues/31#issuecomment-8284173541)
   that the setup prompt prohibited manual branch deletion. GitHub's automatic head
   removal remained enabled. No second user approval or manual worker routing.
2. W4b corrected #39 and sliced #38. Only #40 and #41 needed creation and links.
   After full [D09](https://github.com/stef-k/bmad-delivery/issues/36#issuecomment-8284263863)
   readback on all six issues, W5–10 passed both sets, three stories and aggregate.
   Each build had a blind technical first pass, contract comparison, independent full
   and final checks. W14 inspected the guide at 390 and 1280 px. Both APIs lack UI.
3. Guide #40 advanced while formatter #39 and dependent #41 waited. Stop after the
   first completed closure request with [D27](https://github.com/stef-k/bmad-delivery/issues/36#issuecomment-8284704966)
   pending. No worker ran during shutdown. Fresh resume from #36 credited event
   `41470886745` once and finished native and parent progress. W16 lacked offline
   Jinja2 before activation. W16b used normal uv resolution. Only verified formatter
   delivery and #37 completion admitted #41, with #38 still 1/2.

| Story and PR | Accepted head and PR CI | Integrated commit and push CI |
| --- | --- | --- |
| Guide #40 [#42](https://github.com/stef-k/bmad-delivery/pull/42) | [69b386a](https://github.com/stef-k/bmad-delivery/actions/runs/53160230032/job/164618899960) | [e81becf](https://github.com/stef-k/bmad-delivery/actions/runs/53160667487/job/164620275118) |
| Formatter #39 [#43](https://github.com/stef-k/bmad-delivery/pull/43) | [40571b6](https://github.com/stef-k/bmad-delivery/actions/runs/53162195589/job/164625073399) | [3c466b0](https://github.com/stef-k/bmad-delivery/actions/runs/53162498752/job/164626054990) |
| Consumer #41 [#44](https://github.com/stef-k/bmad-delivery/pull/44) | [3f59b26](https://github.com/stef-k/bmad-delivery/actions/runs/53163597955/job/164629491249) | [d07c5ac](https://github.com/stef-k/bmad-delivery/actions/runs/53163929316/job/164630532416) |

Verify ordered previous tip and head parents, identical head tree and binary diff from
base, tip ancestry and unique Delivery package App 15368 success on each exact checkout.
All passed with six bounded watchers, no reruns and three of three attempts spent.
Compare paginated histories with original membership, native status, find and trace.
[D61](https://github.com/stef-k/bmad-delivery/issues/36#issuecomment-8285295027)
records six completed closures through #36 at 16:15:27 UTC. A
[final cold resume](https://github.com/stef-k/bmad-delivery/issues/31#issuecomment-8285388760)
made zero dispatches or writes. All 12 native files, six issues, 229 comments,
events, memberships, integrations and unrelated reference row stayed unchanged.

D61 measured 3,669 seconds through closure excluding gaps and final bookkeeping,
25 worker attempts (4 + 12 + 9) including both replacements, no worker cap.
Outer runs 2–4 lasted 1,635, 1,735 and 90 seconds including waits and reported
16,308,146 input tokens (16,038,939 cached) and 42,535 output. Run 1 usage, child
coverage, separate external wait and cost remain unknown. Preserve native receipts
on a separate local ref, local history and remote pilot base when removing the
temporary worktree and runtime. The pilot merge grant is exhausted.

## Related work discovery

### Read-only comparison · 2027-01-01

At [W09](https://github.com/stef-k/bmad-delivery/issues/23#issuecomment-8287517267)
in stef-k/bmad-delivery (1519571317), gh 2.108.0 returned these open issues.
Compare the [original selection](https://github.com/stef-k/bmad-delivery/issues/23#issuecomment-8287196146),
[contracts](https://github.com/stef-k/bmad-delivery/issues/23#issuecomment-8287390767)
and [approval delta](https://github.com/stef-k/bmad-delivery/issues/23#issuecomment-8287500392)
with the native epic-roadmap tree at records revision
`9d5c5f7a4dab687a6101ba41770dd561b04c4b25`.

| Issue | ID | Comments | Native record | Native after |
|---|---|---:|---|---|
| #23 | 7425915580 | 10 | epic | none |
| #15 | 7416254370 | 9 | 1 in progress | none |
| #18 | 7416343892 | 10 | 2 draft | 1 |
| #13 | 7416223352 | 9 | 3 draft | 1 and 2 |

Read each issue with `gh api repos/stef-k/bmad-delivery/issues/N` and its
`parent` endpoint. Use `--paginate --slurp` on `comments`, `timeline`,
`sub_issues`, `dependencies/blocked_by` and `dependencies/blocking`.
SHA-256 of all four bodies and all 38 comment bodies matched digests in the
epic journal. Compare only through W09 when replaying this snapshot.
Each parent read reported “No parent issue found”. All formal lists were empty.
The #23 checklist and reciprocal bodies identify the three members. Native order
serializes #18 implementation after #15 despite independent research, then #13
needs both. Timeline references include #12, outside this selection. #22 is a
prior release prerequisite with [completion evidence](https://github.com/stef-k/bmad-delivery/issues/22#issuecomment-8286872369).
This comparison added no members and performed no writes.

### Exercise decisions

Extract the exact candidate from Git and run `python3 -B -m unittest -v test_delivery`
in the clean archive. Package tests do not score coordinator decisions. Give a fresh
worker only the candidate skill and [selection snapshots](evidence/discovery/selection.md).
Save the full response before independent comparison with the #15 Verification table
in the linked contracts. Record revision, hashes, environment and limits. Compare
exact membership, order, questions, effects and retained evidence through restart.
Treat formal edges, changing grants, interruptions and shared closures here as
simulations. Record actual outcomes and failures separately in native results
and authorized issue histories. Compare workload, repeats, interventions, reuse,
waits and unknowns with the supervised and mixed tracker measurements above.

## Resource limits and waits

Use the clean archive procedure above and the [dispatch snapshots](evidence/resources/selection.md)
in place of discovery inputs. Give only the skill and snapshots to a fresh worker.
Preserve its decisions before independent comparison with the accepted
[#18 story](https://github.com/stef-k/bmad-delivery/issues/18#issuecomment-8287392502).
Compare project choices, reservations across both recoveries, permission changes,
limits, questions, effects, wait counts and retained proof. These inputs simulate
decisions, including the slow job and alternative outcomes. They exercise no live
control over a worker, device or remote build.

### Observations on 2027-01-01

Codex CLI 0.180.0 environment, BMAD Method 7.3.0 developer rendered in direct
mode, gh 2.108.0. In one blocking shell call, UTC 18:28:25.427–18:28:27.446,
`timeout 10s python3 -B -c 'import time; time.sleep(2); print("complete")'`
returned complete and exit 0. Accept local timer completion only. No application
polling or intervening model turns. Internal host polling unknown. This demonstrates
bounded foreground return. It establishes no wake after shutdown, automatic quota
enforcement or remote cancellation. Aggregate child usage and cost unavailable.

Inspect historical runs with `gh run view ID --json attempt,headSha,createdAt,startedAt,updatedAt,conclusion,event,jobs`
in stef-k/bmad-delivery. Compare the Tests workflow and Delivery package App 15368
policy. Both pull_request runs below were first attempts. Times are UTC.

- [Draft #47](https://github.com/stef-k/bmad-delivery/actions/runs/53179871407/job/164680903367)
  at 8c1806341bc571281c861b75c18cf2356b685ac6 was created at 18:22:08.
  Job start 18:22:23, completion 18:22:33 success. The coordinator observed no
  check at startup, then one 61.6 second watcher with a 60 second interval.
  Stable latest pages and actual checkout established success for ready transition.
  [Integration](https://github.com/stef-k/bmad-delivery/actions/runs/53180295000)
  started pending on 65569bc02da45a66ca068df9787d43e4172f197f.
  Its watcher returned already complete. The coordinator verified integrated success.
  These predecessor observations overlap hosted time and precede this change.
- [Failed run](https://github.com/stef-k/bmad-delivery/actions/runs/52982936819/job/164046292033)
  at 5ab0b191ce3398b6bcd6698a17d825988e57bb05 on 2026-12-31,
  created 14:35:55, job 14:35:56–14:35:58 failure.
  `gh run view 52982936819 --log-failed` reported log not found.
  Cause unknown. Preserve the failure and seek diagnostic evidence within authority.

Record actual slice intervals and exclusions, worker purposes, failed and repeated
attempts, owner interventions, reuse and invalidation, waiting, usage coverage and
quality gaps in native and issue evidence through closure. Compare the supervised
#21 decision study before documentation (13 workers, under 862 seconds, wait
unknown) and #31 mixed tracker through closure (25 attempts, 3,669 measured seconds,
six watchers). Neither measures savings for this different workload. Shared
checkouts and devices require isolation and these observations establish no
parallel benefit. Keep serial operation.

## Multi-milestone roadmap

The [isolated GitHub pilot](https://github.com/stef-k/bmad-delivery/issues/49#issuecomment-8289658070)
on 2027-01-01 used the skill from `494a9bb32a56fea80ae2bb390e34f121a26da72d`.
Two pilot PRs delivered four issues across two milestones, including one admitted
issue (#52). Both milestones relied on the same verified prerequisite (#39).
The pilot left main unchanged. After cold recovery, a
[repeat check](https://github.com/stef-k/bmad-delivery/issues/13#issuecomment-8289700461)
confirmed completion without writes. The
[product delivery record](https://github.com/stef-k/bmad-delivery/issues/23#issuecomment-8289958791)
covers the three stories integrated into main separately. The snapshots below
simulate decisions. They provide no additional live GitHub results.

Run the clean archive checks under [Exercise decisions](#exercise-decisions).
Give a fresh worker only the exact candidate skill and [billing snapshots](evidence/roadmap/selection.md).
Save the full response before independent scoring against the
[accepted #13 contract](https://github.com/stef-k/bmad-delivery/issues/13#issuecomment-8287393528).
Check the proposed actions and actual status separately. Compare the two
orders, merge permissions, affected paths, preserved proof, unique attempts,
questions, commitments and closure decisions. Include both milestone IDs
in the rename check. These are decision exercises.

To repeat live qualification, obtain a new grant for an isolated pilot. Record the exact candidate, environment, commands, source
hashes, membership and graph before and after admission. Verify existing shared
work and its applicability. Compare actual partial progress, interruption before
receipt, cold reconstruction and a final read-only recovery against paginated
histories, reviewed and integrated revisions, trusted checks, native records and
both milestone closures. Verify the roadmap independently of publication.

Keep actual outcomes, failures and limitations in native results and authorized
issue histories. Use the [resource comparison](#resource-limits-and-waits)
through closure, counting product and pilot attempts against the same grant.
Separate required work, repeats, reuse, interventions, waiting and unknowns.
Record whether a closed session needed a wake. Earlier single-milestone proof
does not establish this result.

## Coordinate repositories

The [delivery record](https://github.com/stef-k/bmad-delivery/issues/24#issuecomment-8304377686)
covers the three changes integrated through `c28e850`. The trials used disposable
local projects. They exercised package handoffs and a live local HTTP client
through [migration](#plan-a-migration) and [recovery](#qualify-an-interaction).
The missing handheld check kept overall acceptance on hold. The trials modeled
permissions and hosting without operating across live GitHub repositories.

Local operator trial from base `96cf26581187639b1029038fffd4879af5abe0b7`,
installed [skill](skills/bmad-delivery/SKILL.md) SHA-256
`745e9d4e2b6d309aa0513820b8806dba2321332f6ceeca7f74c1517cb6d5b09a`.
Use a disposable HOME and CODEX_HOME, BMAD 7.3.0 and `python3 -B install.py install`.
Follow **Coordinate repositories** in the installed copy. Decisions below are manual
applications of instructions. Hosting, approvals and policy inputs are synthetic.
Git identities below are `git write-tree` snapshots on unborn main branches,
used as fixture SHAs only. No live CI, independent acceptance, durable artifact
service or automatic enforcement is demonstrated.

### Selection and isolation

Use the [local example](README.md#coordinate-repositories) with temporary initialized
Git roots plan, export and app. Grant local trial operations separately. In plan,
declare `REQ-01 — Export` and `REQ-02 — Display` under Requirements, one per story
in epic-fares and tickets.toml with 2 after 1. Run
`uv run _bmad/method/scripts/tickets.py --project-root "$PWD" status _bmad-output/epic-fares`
then substitute `trace`. Only 1 was ready. Bare spaces after IDs gave empty declarations
despite clean trace. With the dash both IDs appeared without gaps.

Map epic-fares/1 to private demo/export#7 (repository/issue 101/71, pack App 11,
modeled merge grant), /2 to public demo/app#7 (102/72, show App 22, owner merge).
Allow the package privately to Lee, forbid publishing any private identifiers.
Hold both required hosted publication and delivery for safe authorized destinations.
No publication or merge attempted. Comparing `git rev-parse --show-toplevel` in
app with the expected export root rejected a swap. [Direct detection](#check-project-detection)
gave reminders in both and zero bytes in a fresh nested Git root under export.

Set each .bmad-delivery.toml to its own repository, main and single job above.
Use a logging local gh fixture only. Return open ready PR 7 on main at each
fixture SHA and one page of completed successful pack and show runs at that SHA,
both App 11. From each prepared target run installed `ci.py "$sha" --pr 7`.
Export passed. App blocked on missing show from 22. Five logged reads total
(PR, checks, PR for export and PR, checks for app), each scoped to its own repository.

### Package

Stage only policy and respective source. Observed export tree
`1e50215d72df0d0651795f1d662ed2f45e25a412` and app tree
`9f642da6cdd0b967049e7fbe6614835cf1f84639`. Use Python 3.14.4 build.py:

```python
from zipfile import ZipFile, ZipInfo
with ZipFile("fare.zip","w") as z: z.writestr(ZipInfo("fare.json"),b"[1,225]")
```

Use Node 26.13.0 show.cjs:

```js
const [v,n]=JSON.parse(require("fs").readFileSync(0)); if(v!==1)process.exit(4); console.log("EUR "+(n/100).toFixed(2))
```

Standalone `python3 -B build.py && unzip -t fare.zip` passed and
`printf '[1,99]' | node show.cjs` gave EUR 0.99. Preserve the ZIP read-only outside
both targets at its SHA-256 filename, pin the producer digest independently
(`14d69756900c84528e2ec6b7537277094892987433cf19bef4658469797ef5eb`),
remove the disposable producer and run in exclusive scratch with app as a child.

```bash
display() {
  echo "$digest  $1" | sha256sum -c - || return 3
  test "$2" = 1 || return 4
  unzip -p "$1" fare.json | node app/show.cjs
}
```

With digest set as above, `echo bad >bad` then `display bad 1` held at 3.
`display "$digest" 2` held at 4 for incompatible contract metadata.
`display "$digest" 1` produced EUR 2.25. Only this last run proved interaction.

### Interrupted progress

After the pair, explicitly grant Jo a third disposable audit target (103/73)
and one append. Stage only input containing check plus LF (tree
`cfa2737818e7a8fa15b5cd68199dd1dae43d64ba`). Model three additional local
obligations in the plan result. Contract B requires audit 3 after app 4 and
external attestation X. Its checklist requires 4 after 3. Deny external
access. Hold 3 → 4 → 3 and 3 → X including 4 → 3 → X. Never probe X.

Reserve independent 5 in the journal, run `echo checked >>audit/receipt`
once on an absent file and interrupt before journaling success. Reopen the journal
and compare input and effect. One line, SHA-256
`77c2ca150b61c7330da139378ffd3940d093f1bd74a1294689345d27e15b5124`.
Finish only missing bookkeeping. Local checks 1, 2 and 5 complete, 3 and 4 blocked.
Model owner correction C removing the reverse checklist edge and supplying X
locally (`printf 'check\n' | cmp - audit/input` passed). Three complete,
4 pending review first then 3 awaiting 4. No duplicate append, unchanged receipt
digest, unchanged app tree and clean unstaged app diff. Reuse 1 and 2 only as
historical local checks on unchanged inputs. Hosted holds remain.

## Plan a migration

After the [handoff trial](#coordinate-repositories), explicitly select two new
disposable pairs for private local rehearsal only. Use SDK ZIP → reader and HTTP
API → client. Follow [Plan a migration](README.md#plan-a-migration) and the
installed [migration instructions](skills/bmad-delivery/migration.md).
[Replay inputs and results](evidence/migration.md) include all four Git trees,
package and service payloads, old and new consumers, and the decision record.
For integrated qualification reuse dual version C with migrated consumers.
Require 225 for display and 450 for pending work on both boundaries. Compare
against B with old clients and A with new clients to expose incompatible pairs.

## Qualify an interaction

Use a disposable installation and follow **Bind proof before reuse** and
[qualification.md](skills/bmad-delivery/qualification.md) in the installed
folder. Recreate only the two explicitly selected local pairs at stage C
from [Plan a migration](#plan-a-migration). Compare the [trial record](evidence/interaction.md)
with actual output. Check that a missing package stops use, a green stub
does not mask duplicate live output and recovery preserves the device hold.

## Verify specialist work

Follow the [service and browser pilot](evidence/studio/README.md) with the
installed assignment and qualification guidance. Keep the independent domain
verdict and full and live UX reviews in the native story result.

## Check release readiness

Use the installed **Check release readiness** instructions with the
[local upgrade and recovery trial](evidence/studio/staging.md). Record
the exact source, environment, commands, hashes, expected and actual
outcomes, independent verdicts, effort, failures and next step in native
results. Separate provisional staging, simulated effects and integrated proof.

### Prepare a local Delivery candidate

From a clean checkout at the exact reviewed revision run in Bash.

```bash
set -e
revision=$(git rev-parse HEAD)
out=$(mktemp -d)
name=bmad-delivery-0.6.0
git archive --prefix="$name/" --format=tar.gz "$revision" \
  CHANGELOG.md LICENSE README.md SECURITY.md VALIDATION.md evidence \
  install.py policy.py project.example.toml skills test_delivery.py > "$out/$name.tar.gz"
echo "$revision $out"
(cd "$out" && sha256sum "$name.tar.gz" > SHA256SUMS && sha256sum -c SHA256SUMS)
```

Independently compare the single checksum row to the trusted build digest.
Append a byte to an archive copy in separate scratch and require checksum
failure before extraction. Verify clean archive membership, paths and bytes
against the selected Git tree, extract and run `python3 -B install.py --help`
and [package checks](#check-the-package). With Codex CLI 0.180.0 use two
disposable homes, each with absolute HOME and CODEX_HOME and unrelated
settings. Run `python3 install.py install` in one and
`python3 install.py update` over verified v0.5.0 in the other. First edit
a managed file in the older installation and require refusal without loss.
Save edits separately, restore trusted bytes and retry.

Compare every installed file with the package, allowing only the manifest
update_source change to the absolute skill parent with file: prefix and
the added .delivery-install.json mapping of file hashes. Verify exactly
one matching SessionStart entry, preserved unrelated settings, unchanged
project records and [direct detection](#check-project-detection).
Repeat for integrated main with its own CI and archive digest. Requalify
affected interactions before reporting readiness. No publication is implied.
