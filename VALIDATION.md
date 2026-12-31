# User-scope qualification · 31 December 2026

Linux, Python 3.12.3, uv 0.13.7, Codex CLI 0.180.0 and BMAD 7.3.0 at `8ab4695d53138a554fb473030fd11cfb47c6dafc`. Disposable user homes and Git checkouts only. No live project migration, publication or hosted CI.

## Discovery and isolation

Codex `skills/list` reported one user-scoped delivery skill with the same path for all three checkouts. BMAD setup status with both roots listed global delivery alongside project Core Tools and Method, with its documented mixed-scope warning. Codex trust was granted to one reviewed user hook hash in the isolated home. No project trust entry was required for this hook.

| Checkout | Evidence |
|---|---|
| Alpha · clean BMAD | No Delivery files, markers or project hooks installed. The natural-language delivery assignment selected the shared skill, created the journal inside the epic directory and used the native story result and decision notes. |
| Beta · previously local | Installed the previous package from `b726ea6`, then ran migration twice. The local package and its hook were removed. An unrelated local hook survived. Alpha and Beta used the same relative epic path with separate contents. |
| Plain Git | The user hook completed with an empty context list. No project files were created. The CI reader refused to run. The user skill remains visible in discovery. |

The installed Codex app server emitted completed user SessionStart events on Beta at startup, after explicit `thread/compact/start` and after resuming the saved thread in a new process. Between turns the supervisor changed Beta's checkpoint on disk. The read-only responses returned `WINTER-65`, `BETA-28` and `COAST-74` in order, preserving the owner hold. This demonstrates context injection and fresh reads, without establishing that only the hook caused them.

## Package and CI

Repeated install, simulated 0.1.1 update and repeated removal with a custom `CODEX_HOME` preserved unrelated hook data and byte-identical user TOML. Scripted local `gh` responses required distinct repositories, target branches, check names and App IDs for Alpha and Beta. Both passed using the same installed utility. Unit tests cover hook drift, edited skill refusal, nested checkout and partial setup boundaries, and missing, duplicate, skipped, wrong-producer and wrong-revision checks.

## Delivery exercise

The local assignment used an approved rule for integer ages, a story missing the age-18 example and an existing candidate that rejected 18. The two coordinators had the same task and a budget of 10 fresh workers per invocation, 18 total. No supervisor relayed worker reports or selected phases.

- **Clean run** — Seven workers completed research, PO refinement, direct contract review, code rejection, correction, independent re-review and fresh verification. The verification-gap lens skipped prose. Direct review still checked the specification. Alpha recorded its accepted age-18 rule in ticket Notes and proof in the story result.
- **Cold restart** — The supervisor checkpointed the accepted content, restored only the original defect and launched a new ephemeral coordinator. Between runs the user package received the CI utility update. The coordinator skill, hook and project journals were unchanged. At fixture HEAD `7051f07` the new coordinator retained unchanged contract evidence, rejected the stale implementation PASS and dispatched a fresh audit. Recurrence triggered architectural reassessment before another fix. The architect traced the reversion and recommended restoring the comparison without changing the design.
- **Final result** — Fresh correction, independent re-review and read-only validation passed. The supervisor verified the working file against the original fix (SHA-256 `31358b818572cc6b20759bc7adc836412394ee6a7e1df346a761d100651c68fa`) and reproduced False, True, True for 17, 18 and 19 by boolean identity. The story remained built pending owner disposition. Beta retained its own checkpoint and policy.

The CLI recorded two distinct coordinator threads and 12 distinct worker threads (7 + 5). Parent completion records reported 1,420,157 input tokens including 1,380,532 cached and 7,511 output tokens. These records do not establish worker context contents or complete billing totals. After removal Codex discovery showed no Delivery hook or skill.

## Acceptance reviews

Two autonomous local deliveries used the shared user skill at `8cd0344` with a ceiling of 13 workers each. The coordinator received the story, product scope, harness and budget. No manual routing. Both began with uncommitted changes. Each recorded contract and product hashes against the Git baseline and superseded the initial technical verdict after correction.

Codex recorded 17 distinct worker threads (8 library, 9 UI). Both final validations passed locally and left the stories built pending owner acceptance. The supervisor matched the current spec, epic, ticket tree and product hashes to the respective journals.

- **Internal library** — The initial SQLite read returned integers instead of exact booleans. Fresh correction and technical re-review preceded full acceptance. The reviewer checked the retention threshold, replacements and reopening the database. The internal API had no user-facing journey, so the story recorded the UX exclusion.
- **Invitation page** — Technical review found the [clipped label](evidence/clipped.png). After correction and technical re-review, separate workers checked contract coverage and the [rendered product](evidence/corrected.png). Chromium exercised empty submission, error feedback, retry, confirmation and Back with the name retained at 320×480 and 800×600.
- **Denied runtime** — An isolated UX assignment returned BLOCK on Chromium startup failure with no screenshots. Browser runs used local files and a disposable workspace-write sandbox with network permission enabled for Chromium startup.

### What the additional reviews caught

Fresh, isolated gate assignments used identical specification and product bytes to their respective technical controls. These were negative tests, independent of the two delivery runs.

| Candidate | Ordinary low-depth BMAD code review | Acceptance evidence |
|---|---|---|
| Billing library · `09db0ce` plus fee change | Passed the diff and deferred a pre-existing tariff defect. Smoke tests passed. | Full review rejected the product. Zone 67 cost 176 instead of 167 cents per item. All ten quantities failed among 1,000 calls despite a correct flat fee. |
| Invitation theme · `f395e19` plus label change | A routine review reported no findings. A separate spec-directed review spotted the issue but deferred it. | Both gates independently rejected the [missing mobile title](evidence/invisible-title.png). The DOM contained “Invite” but it was white on white across four states. The UX reviewer inspected eight screenshots. |

After clarifying how to challenge prior conclusions and assess user decisions, the disposable installation was updated to `457cb21`. Fresh full and UX assignments again rejected the tariff and title respectively despite the earlier technical verdicts. The UI trace recorded eight completed image views.

The autonomous runs exercised correction after technical findings. The negative acceptance probes stopped at rejection. They did not demonstrate a complete correction loop initiated by either new gate. Reassessment, restart and host boundaries retain their earlier evidence scope.

## Autonomous acceptance correction · 31 December 2026

**PASS.** Worker 16 completed fresh local verification on P3. All 16 worker threads were distinct. The story remained built pending owner approval.

**Tested extension** `5a55d80d437eb695f2b1c808fa4b740f91c3babc` unchanged, installed in a disposable user home. Codex coordinator `01a2cbcf-fda9-70f0-a008-a9978d3227ef` received one invitation story, scope, static technical review convention, offline browser commands and a 16-worker budget. No manual handoffs, corrective hints or phase selection.

Two earlier attempts using the same invitation project took 9 and 13 workers. Technical review caught pricing and then name spacing early. The second attempt exercised UX correction only. The final attempt added event dates. Workers 1–5 completed preparation and corrected a separate technical finding (`Sept` instead of `Sep`). The following sequence occurred in that single final attempt.

| Working revision | Independent results in dispatch order |
|---|---|
| P1 · CSS `8d73f6c82c06` | 6 technical PASS. **7 full BLOCK.** All twelve date checks passed, but the rendered name lost an internal space in `Mei  Chen` even though DOM text was correct. 8 reproduced and fixed whitespace handling. |
| P2 · CSS `0476afcf26f6` | 9 technical PASS. 10 full PASS. **11 UX BLOCK.** Functional checks passed while the [mobile heading disappeared](evidence/invite-before.png). 12 reproduced the defect and repositioned the background. |
| P3 · CSS `3bd4b72d0d3b` | 13 technical PASS. 14 full PASS. 15 UX PASS on the [corrected mobile layout](evidence/invite-after.png). |

The coordinator reopened technical and downstream reviews after each change, including the previous full PASS at P2. Both UX workers ran Chromium at 320×480 and 800×600, exercising blank submission, retry, date selection, receipt, Back and resubmission. Their traces contain 18 and 20 image inputs respectively. I matched these to their saved screenshots by SHA-256, including both linked images. Capture counts alone were higher. Validation feedback remained until successful retry, a nonblocking observation.

The disposable Git base and HEAD stayed at `45342fee7a67720f501b33acb2dead9de18ba4b5`. The refined contract stayed fixed. I verified the recorded hashes and replayed the spacing check and date suite on all three matching product snapshots. Final SHA-256 digests of the ordered `sha256sum` manifests follow.

- Contract (SPEC.md, epic, tickets.toml, story) — `c9016bd2e2438941da5a27999b3dd50238ef2a322b8048f3654169f2e7a6b665`
- Product (index.html, style.css, brand.png) — `59143fe9db4b27f5d17321bbfaf9de6f27afdb2adcb03c34ac55c57b9f39551b`

## Autonomous GitHub delivery · 31 December 2026

**PASS through owner handoff.** The original [collections pilot](https://github.com/stef-k/bmad-delivery-pilot/pull/2#issuecomment-8257307924) established recovery, rejection of stale evidence and the draft and CI holds. Its supervisor published the branch and PR. That PR stayed open at `8ccd8b82c53131b0fa22e0a01f08139b22c620bc`.

The new run used the skill at `b28712bf3f377a8244589cad4bdcaea352eaee56` in a disposable user home. The supervisor supplied a fresh branch, approved test-only story, scoped authorization and a ten-worker limit. One coordinator used seven distinct workers in 6m 59s. No supervisor routing, commits to the pilot, remote writes or tracker updates occurred during the run.

1. The coordinator created [issue #3](https://github.com/stef-k/bmad-delivery-pilot/issues/3), bound its exact body and [reported progress](https://github.com/stef-k/bmad-delivery-pilot/issues/3#issuecomment-8257437653). Body SHA-256 stayed `ce591830c1825963245cedb72557e5ccde393b62b609642e64126354fb6bf09f`.
2. It committed one CSV regression test and three ticket inputs before independent review. Base `ff99ca43745ecd5be56b6591df3cd6d0db4b4dfa`, head `a2abb15f9195f7674cd8d9234f42a02779910547`. Both tests passed. Five acceptance probes confirmed the test detects corrupted records. No user interface changed.
3. The coordinator pushed that SHA to `feature/csv-quoted-record`, created [draft PR #4](https://github.com/stef-k/bmad-delivery-pilot/pull/4) into main and observed the [required check](https://github.com/stef-k/bmad-delivery-pilot/actions/runs/52986949978/job/164059706098). After success it marked the PR ready, reconciled feedback and revision bindings and ran the unchanged CI reader with the reviewed SHA and `--pr 4`.
4. Only after verification did it [record the owner handoff](https://github.com/stef-k/bmad-delivery-pilot/issues/3#issuecomment-8257541535). Readback confirmed the unchanged issue body, exact PR revisions and successful CSV contract check from App 15368. The issue remained open and the PR unmerged with auto-merge off.

## Boundaries

The hook and coordinator instructions do not enforce permissions. This pilot exercised new issue and PR creation on a successful run. It did not repeat the prior failed-check and recovery tests or exercise updating an existing draft, multi-story dependencies, material design changes, merge or release.
