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

## Boundaries

Local qualification PASS. The hook supplies guidance, not an authorization boundary. Test multi-story dependencies, real material-change holds, linked issues, protected PR checks and independent owner approval in an authorized environment before relying on hosted delivery.
