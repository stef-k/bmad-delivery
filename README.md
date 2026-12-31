# BMAD Delivery

BMAD Delivery is a user-level Codex skill for delivering a BMAD Method story or epic. Install it once, open an initialized project and ask for delivery. The coordinator dispatches fresh workers for research, contract hardening, implementation, independent review, correction and verification. A recurring blocker goes to an architect. Material decisions, merges and releases stay with the owner.

Version **0.1.0** targets Linux, Python 3.11+, Git, uv, [BMAD Method 7.3.0](https://github.com/bmad-code-org/BMAD-METHOD/tree/8ab4695d53138a554fb473030fd11cfb47c6dafc) and [Codex CLI 0.180.0](https://github.com/openai/codex/tree/rust-v0.180.0). Setup checks the Codex version. Project detection checks BMAD at session time. GitHub operations require authenticated `gh`. See [validation](VALIDATION.md).

## Before you start

You need read access to this private repository, an authenticated Codex CLI with subagents and hooks enabled, and a BMAD project with Core Tools and Method initialized. Bring your own project specification, architecture, ticket tree and verification commands. The extension includes no model access, dependencies or BMAD installation. Each worker uses your Codex allowance.

## Install once

Download a reviewed source archive from [Releases](https://github.com/stef-k/bmad-delivery/releases) and extract it, or use a reviewed Git revision. Before the first release, use the exact candidate commit supplied by the maintainer. From the directory containing `install.py`, use your normal user account. Close sessions using the package and avoid concurrent edits to your hook configuration.

```bash
codex --version
uv --version
python3 install.py install
```

Open Codex, review the [command](skills/bmad-delivery/session-start.json) and [detector](skills/bmad-delivery/session_start.py), then trust the command once in `/hooks`. Start a fresh session. Codex skips untrusted hooks. Keep hooks enabled and load your normal user configuration.

| Location | Ownership |
|---|---|
| `~/.agents/skills/bmad-delivery/` | One [BMAD module](skills/bmad-delivery/bmod.toml), skill, CI reader, detector and installer receipt |
| `$CODEX_HOME/hooks.json` (default `~/.codex/hooks.json`) | One user SessionStart entry alongside existing hooks |
| Each project | Its own BMAD setup, approved sources, tickets, decisions, results and CI policy |

Use the same home directories for all lifecycle commands. The installer does not install BMAD or change Codex trust or project configuration. No Delivery setup, marker or opt-in is needed per project.

## How activation works

On startup, resume and compaction the user hook walks up from the session directory. It stops at the nearest BMAD setup, Git boundary or home directory. A project needs a local `_bmad/config.toml` with a core table, `_bmad/scripts/render_skill.py` and `_bmad/method/scripts/tickets.py`. Core Tools and Method records are resolved from the project's `.agents/skills` first, then the user's. Missing or incompatible module versions trigger a hold.

The [user skill](https://developers.openai.com/codex/skills/) is discoverable everywhere. The [hook](https://developers.openai.com/codex/hooks/) returns no delivery context in a non-BMAD checkout. It never writes project state, starts work or grants authority. A delivery request still needs a clear scope. Start a separate thread for each project.

BMAD may warn about mixed scopes when Core Tools and Method are project-local. The global module declares no shared scripts or setup questions. Local skills can shadow global ones. To inspect BMAD discovery with a local Method installation, run this optional read-only check at the project root.

```bash
python3 .agents/skills/bmad/scripts/setup.py --project-root . \
  --skill .agents/skills/bmad --root .agents/skills --root "$HOME/.agents/skills" --status
```

### Retire a previous project copy

Only projects with the old installer from `b726ea6` need cleanup. Install and trust the user version first. On a dedicated work branch with a clean checkout, run from the extension directory:

```bash
python3 install.py migrate /absolute/path/to/old-project
```

This removes the matching local skill and hook after checking their receipt and the shared installation. It never scans other repositories. Review the project diff and preserve tracked cleanup through its normal Git workflow. Modified or unrecognized packages require manual reconciliation. Do not remove shared project files on behalf of other users without agreement.

## Run or recover a story

Use an authenticated session with native subagents enabled. For example:

```text
Coordinate delivery for story 1 in _bmad-output/epic-checkout.
Follow docs/master.md and the linked architecture. Dispatch fresh workers.
Use this project's verification commands. Stay local, no external writes.
Stop after 10 dispatches if still unresolved. Report any owner decisions.
```

Repeat the request after a restart. You can also name `$bmad-delivery` directly. The [skill](skills/bmad-delivery/SKILL.md) compares the selected ticket tree, decisions, hashes and current revision with saved acceptance. Keep the epic journal beside its epic file inside the epic folder. Keep story proof under `tickets/story-<slug>-result.md`. Preserve these files and the original baseline across checkouts. Never store credentials in results.

Allow writable scratch space and BMAD render snapshots. In offline sandboxes provide local Jinja2, MarkupSafe and PyYAML wheels and specify uv's `--no-index --find-links` flags in project guidance.

For a linked issue, include the repository, issue number and accepted sources. The coordinator compares the GitHub readback with the local ticket. Resolve disagreements before work continues. Authorize remote writes separately. Local proof stays in the project until you choose to share it.

### Acceptance before final verification

After technical code review passes, the coordinator dispatches separate fresh reviewers in sequence.
Both use BMAD Method’s developer TEST mode with scratch-only probes.

| Gate | When required | Evidence in the story result |
|---|---|---|
| Full contract-to-code | Every implementation | Each accepted requirement mapped to complete code and observed executable results, including omissions, interactions, edge cases and failures beyond the diff |
| UX/UI-to-product | Any direct or indirect impact on an interface or user journey | Actual product actions, navigation, states, errors and recovery, with inspected screenshot paths and usability and consistency findings. Otherwise record why the gate does not apply |

For example, after a destination is renamed, the first reviewer checks whether an outstanding save can still write to the wrong destination. The second runs the journey and checks whether users can identify the destination before confirming, see the result and recover. Both derive expectations from accepted project sources, including relevant decisions and mockups.

Provide a runnable project harness and authorized runtime access, including a way to capture and view rendered screens for UI work. Keep evidence project-local and free of sensitive data. Missing required access or proof blocks delivery. A passing test suite alone cannot establish visual acceptance.

Record each reviewer and verdict against the accepted source hashes, base, HEAD and complete working changes. On recovery, older results without a required gate leave it pending. A fresh worker fixes findings. Changed code or a new commit restarts technical review, both applicable gates and final verification. Contract changes reopen contract review first. Recurring failures go to architecture reassessment. Budget exhaustion pauses work.

These are coordinator instructions. Neither the startup hook nor the CI reader enforces review order or authenticates evidence.

## Delegate GitHub delivery

Use a dedicated feature branch and configure the project CI policy below. The coordinator needs Git write access to the checkout and its Git metadata, authenticated push access and an authenticated `gh` session. Limit credentials to the intended repository and required operations. Only delegate writes in a trusted workspace.

For example, replace the local-only instruction above with your actual scope and permissions.

```text
Authorize the coordinator to commit this story’s files and push feature/checkout
to OWNER/REPO. Update issue #42 with progress and evidence. Create or update
one draft PR into main. Mark it ready for review after the required checks pass.
Leave merge, issue closure and release to the owner.
```

Name an existing issue or explicitly authorize creating one. The coordinator reads back the issue, commits before technical review and pushes the reviewed SHA after local acceptance. It checks the draft against the expected repository and branches, waits within the project's CI budget, then verifies the ready PR using the CI reader. A blocked check, unexpected remote change or missing permission stops the handoff. On recovery, use the same project and authorization scope so the coordinator can reconcile existing work before retrying.

## CI and owner decisions

Before publication, configure `.bmad-delivery.toml` in the project root from [the example](project.example.toml). Use the actual repository, target branch, required check-run names and numeric GitHub App IDs. Keep this policy under owner review. The example fails until configured. Missing settings block CI verification only.

Set `reviewed_sha` to the full reviewed commit. Inspect a known run in the target repository and match its check names and App IDs to trusted workflows. Never infer the required set from a single green job.

```bash
gh api --paginate "repos/OWNER/REPOSITORY/commits/$reviewed_sha/check-runs" \
  --jq '.check_runs[] | [.name, .app.id, .conclusion]'
```

Set `pr_number` to the open PR number and `release_sha` to the verified integrated commit when preparing a release. Run the applicable command from the BMAD project root.

```bash
python3 -B "$HOME/.agents/skills/bmad-delivery/ci.py" "$reviewed_sha" --pr "$pr_number"
python3 -B "$HOME/.agents/skills/bmad-delivery/ci.py" "$release_sha" --release
```

Each observation fails on missing, ambiguous, skipped, pending or failed required checks. PR mode reads the open, ready PR's target and head before and after the check lookup. Release mode checks the supplied commit only. Use unique check names and GitHub check runs on the exact commit. Legacy commit statuses and synthetic merge-only results are unsupported.

The owner separately approves and performs merge and release after fresh verification and CI. The reader does not authenticate approval, validate review receipts or resolve tags. Protect branches and tags on the host and withhold publication authority from workers.

## Update or remove

For an update, extract the new reviewed version into a fresh folder and run the first command there. To uninstall, run only the second command from a trusted copy. Use the same user and Codex home as installation.

```bash
python3 install.py update
```

To remove the skill and its hook, run

```bash
python3 install.py remove
```

Use a reviewed checkout for updates. Both install and update reconcile the same files. No remote upgrade runs. Preserve local edits and reconcile drift before retrying. Existing hook entries keep their order and content, though JSON formatting may change. Empty containers may remain after removal. Review trust again if the hook changes. The installer leaves project evidence and policies in place.

## Limits and privacy

- One initialized project per thread. Coordinate related repositories separately. The hook restores guidance on session events. It does not schedule background work or recover an interrupted worker automatically.
- A draft PR, missing check, changed head or unavailable GitHub access blocks merge verification. The CI reader observes once. Local tests cannot replace hosted checks. Configure host protections where supported.
- The installer manages local files. Delivery sessions can send project material to Codex and use GitHub through your authenticated CLI. Review applicable access and data policies before use. Keep private specifications, logs, screenshots and secrets out of public reports.
- Review your project’s tools, hook trust and sandbox settings before dispatch. Role instructions alone cannot prevent an authorized account from writing to a repository.

## Development and support

See the [changelog](CHANGELOG.md), [license](LICENSE), [contribution guidance](https://github.com/stef-k/.github/blob/main/docs/CONTRIBUTING.md) and [security reporting instructions](SECURITY.md).

Run `python3 -B -m unittest -v` for local tests. Requalify discovery, lifecycle hooks and handoffs before changing version pins.
