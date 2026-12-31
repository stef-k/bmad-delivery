# BMAD Delivery

Turn a BMAD Method story into a reviewed change in Codex CLI. Start with a local task, or authorize the coordinator to open a GitHub pull request and report the checks on the exact commit you reviewed. **You decide whether to merge or release.**

Install once per Linux user. Each project keeps its own tickets, decisions, review evidence and CI settings. Opening a project never starts work on its own.

[Install](#install) · [Run a story](#run-a-story) · [GitHub setup](#github-setup) · [Update or remove](#update-or-remove) · [Troubleshooting](#troubleshooting)

## Requirements

| Component | What you need for v0.1.0 |
|---|---|
| System | Linux, Python 3.11 or later, Git and uv |
| [Codex CLI](https://github.com/openai/codex/tree/rust-v0.180.0) | **0.180.0**, authenticated, with hooks and subagents enabled |
| [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD/tree/8ab4695d53138a554fb473030fd11cfb47c6dafc) | Core Tools and Method **7.3.0**, with an initialized project and its verification tools |
| GitHub delivery | Authenticated GitHub CLI (`gh`), repository access and a Git remote you can push to |

The installer checks the exact Codex version. The hook checks BMAD compatibility when you open a project. Install those tools separately. Each worker uses your Codex allowance, so set a budget in your request.

## Install

Download the archive and checksum from [v0.1.0](https://github.com/stef-k/bmad-delivery/releases/tag/v0.1.0) into an empty directory. If you have GitHub CLI, you can download both with this command.

```bash
gh release download v0.1.0 --repo stef-k/bmad-delivery \
  --pattern bmad-delivery-0.1.0.tar.gz --pattern SHA256SUMS
```

Check that the archive reports `OK` before extracting it.

```bash
sha256sum --check SHA256SUMS
tar -xzf bmad-delivery-0.1.0.tar.gz
cd bmad-delivery-0.1.0
```

Close active Codex sessions. Review [the installer](install.py), [hook command](skills/bmad-delivery/session-start.json) and [project detector](skills/bmad-delivery/session_start.py). Run as your normal user.

```bash
codex --version
python3 install.py install
```

Open Codex, enter `/hooks` and trust the reviewed SessionStart command. Start a fresh session in your BMAD project. No additional installation or project opt-in is needed. Keep the extracted directory for removal.

To check activation without starting a delivery, ask Codex to do the following.

```text
Use $bmad-delivery to identify this BMAD project and check its version.
Report the project root and available stories. Do not edit files or dispatch workers.
```

## Run a story

Start on a dedicated feature branch. Replace the example paths and checks with your own. For a first run, limit work to your checkout.

```text
Use $bmad-delivery for story 1 in _bmad-output/epic-checkout.
Follow docs/master.md and docs/architecture.md. Run python3 -m unittest.
Dispatch fresh workers. Stop after 10 worker attempts or when local
verification is complete. Do not commit, push or write to GitHub.
```

The coordinator assigns research, story refinement and independent contract review before implementation. For an existing candidate it starts with review once the contract is accepted. Reviewers then check the change in sequence.

| Review | What the reviewer checks |
|---|---|
| Technical | The actual files and diff for correctness and regressions |
| Full contract-to-code | Every accepted requirement against executable behavior, including omissions, interactions, errors and edge cases beyond the diff |
| UX/UI-to-product | For a user-facing change, the running product, actions, navigation, errors, recovery and rendered screenshots at relevant sizes |

Provide a runnable product and authorized access for UI work. If the required runtime is unavailable, the reviewer must stop. For a non-UI change the coordinator records why visual review does not apply.

A fresh worker corrects material findings. Changed code or a new commit reopens the implementation reviews and final verification. Recurring failures go to an architect for reassessment. You approve material changes to scope or design. A separate worker verifies the final revision. A story marked `built` still awaits your acceptance.

### Resume safely

Reopen the same checkout and repeat the request, including the remaining budget and permissions. Keep the original baseline and these files together.

- `_bmad-output/epic-<slug>/epic-<slug>-result.md` records dispatches and pending work.
- The epic’s `tickets/story-<slug>-result.md` records verification and review evidence.
- The story’s Notes retain decisions.

Startup, resume and compaction restore guidance. The coordinator compares saved evidence with the current contract and revision before continuing. Resolve uncertain worker status before retrying. Use separate sessions for separate repositories.

## GitHub setup

Local work needs no GitHub policy. For hosted delivery, copy [project.example.toml](project.example.toml) to `.bmad-delivery.toml` at the project root. Have the repository owner review the repository, base branch and **complete** required check list. The example’s zero App ID deliberately blocks verification.

For example, a project with a single GitHub Actions job named `CSV contract` could use the following settings.

```toml
repository = "OWNER/REPOSITORY"
base = "main"

[required]
"CSV contract" = 15368
```

Use the exact check-run name and trusted producer’s numeric App ID. To inspect a known commit, set `sha` to its full commit ID and replace the repository name below.

```bash
gh api --paginate "repos/OWNER/REPOSITORY/commits/$sha/check-runs" \
  --jq '.check_runs[] | [.name, .app.id, .conclusion]'
```

### Authorize a pull request

Give the coordinator write access to the checkout and its Git metadata, Git push access and the necessary GitHub permissions. Review the project before granting access. Replace the local-only restrictions in your request with explicit permissions for this task.

```text
For OWNER/REPOSITORY, authorize the coordinator to commit this story’s files
and push feature/checkout. Report progress and evidence on issue #42.
Create or update one draft PR into main. Mark it ready for review after
the required checks pass. Leave merge, issue closure and release to me.
```

Name an existing issue or explicitly authorize creating one. The coordinator checks the issue against the approved sources, commits before technical review and pushes the reviewed SHA after local acceptance. It checks the draft’s repository, branches and revision. It waits within your CI budget and verifies the ready PR before handing it back to you.

### Check the result yourself

Run from the BMAD project root with the reviewed SHA and PR number. The reader checks the open, ready PR’s base branch and head before and after the check lookup.

```bash
python3 -B "$HOME/.agents/skills/bmad-delivery/ci.py" "$sha" --pr "$pr_number"
```

A draft, changed head, missing or ambiguous required check, skipped job, pending run or failure blocks acceptance. Use unique check names and GitHub check runs on the exact commit. Legacy commit statuses and checks only on synthetic merge revisions are unsupported. Each invocation observes once.

After you merge, verify the integrated revision separately before approving a release.

```bash
python3 -B "$HOME/.agents/skills/bmad-delivery/ci.py" "$integrated_sha" --release
```

This checks CI on the supplied commit only. You must still verify the tag, review evidence and release contents. The reader never merges or publishes.

## Update or remove

Close Codex sessions and use the same user and `CODEX_HOME` as installation. For an update, download and verify the new release, extract it into a fresh directory and run the following there.

```bash
python3 install.py update
```

Review hook trust again if the command changes. To uninstall, run this from a trusted copy of the package.

```bash
python3 install.py remove
```

The installer manages `~/.agents/skills/bmad-delivery/` and one entry in `$CODEX_HOME/hooks.json` (by default `~/.codex/hooks.json`). It preserves unrelated hooks and project files. JSON formatting may change. It stops on unexpected edits to managed files so you can save and reconcile them.

If you used the legacy project installer, install and trust the user version first. On a clean work branch, run `python3 install.py migrate /absolute/path/to/old-project` from the package directory. Only a recognized, intact legacy copy is removed. Review the resulting project diff.

## Troubleshooting

| Symptom | What to check |
|---|---|
| No guidance after startup | Check `/hooks`, trust and Codex version. Open the initialized project inside its own Git boundary. |
| BMAD compatibility hold | Verify both module versions and `_bmad/config.toml`. A project-local skill can shadow the user version. |
| Worker cannot render a skill | Allow writable scratch space and ensure uv can access Jinja2, MarkupSafe and PyYAML. For offline work provide local wheels and uv’s `--no-index --find-links` options. |
| CI is green but verification stops | Compare the exact PR head, check names, producer IDs and draft status. Check `gh auth status` in the same environment. |

## Privacy and support

The skill is discoverable in all projects. The hook supplies no delivery instructions outside a recognized BMAD project. It never schedules work. Codex sessions may send project material to the service, and authorized GitHub updates are visible to repository readers. Keep secrets and private screenshots out of tickets and reports.

Coordinator instructions cannot enforce permissions on an account. Use least privilege and host protections. See [verification and limits](VALIDATION.md), the [changelog](CHANGELOG.md), [MIT license](LICENSE), [contribution guidance](https://github.com/stef-k/.github/blob/main/docs/CONTRIBUTING.md) and [private security reporting](SECURITY.md).
