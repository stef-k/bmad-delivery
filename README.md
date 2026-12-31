# BMAD Delivery

A project-local BMAD module for Codex. Give one coordinator a story and an approved specification. It dispatches fresh workers for research, refinement, independent reviews, fixes and final verification. A recurring blocker goes to the architect before another fix. Material changes and publication decisions stay with the owner.

Version **0.1.0** targets Linux, Python 3.11+, Git, uv, [BMAD Method 7.3.0](https://github.com/bmad-code-org/BMAD-METHOD/tree/8ab4695d53138a554fb473030fd11cfb47c6dafc) and [Codex CLI 0.180.0](https://github.com/openai/codex/tree/rust-v0.180.0). Setup checks the BMAD module and Codex version strings. GitHub operations also require authenticated `gh`. See [qualification and limitations](VALIDATION.md).

## Install into an existing BMAD project

Use a dedicated work branch in a trusted project. Start with Core Tools and Method installed **locally** under `.agents/skills` and BMAD setup complete. Keep the extension checkout outside the project. Run from the extension directory with no concurrent configuration edits.

```bash
project=/absolute/path/to/your/project
python3 install.py install "$project"
```

Setup copies the single [skill module](skills/bmad-delivery/bmod.toml) to `.agents/skills/bmad-delivery` and adds one synchronous command to `.codex/hooks.json`. It preserves other hook entries and their order. JSON formatting may change. It never writes shared BMAD settings. Review the diff, including the module's ownership stamp. Track these files if the team shares the installation.

Validate discovery from the project root using BMAD's own tools.

```bash
python3 .agents/skills/bmad/scripts/validate_manifests.py --project-root . --installed .agents/skills
python3 .agents/skills/bmad/scripts/setup.py --project-root . --skill .agents/skills/bmad --root .agents/skills --status
```

Look for `delivery` in the project modules. This module declares no setup questions or shared scripts. BMAD can also run `bmad setup delivery`. Use the package installer for the Codex hook and lifecycle.

Open Codex at the project root. Trust the project after inspection. Use `/hooks` to review and trust the [SessionStart command](skills/bmad-delivery/session-start.json), then start a fresh session. Untrusted hooks are skipped. Do not ignore user configuration when relying on saved trust. Allow the renderer to write scratch files and BMAD snapshots. In an offline sandbox provide local wheels for Jinja2, MarkupSafe and PyYAML and specify uv's `--no-index --find-links` flags in project guidance.

## Run or recover a story

Use an authenticated Codex session with native subagents enabled. Replace the paths and budget with the project's own choices.

```text
Use $bmad-delivery for story 1 in _bmad-output/epic-checkout.
Follow docs/master.md and the linked architecture. Dispatch fresh workers.
Use the project's verification commands. Stay local, no external writes.
Stop after 10 dispatches if still unresolved. Report any owner decisions.
```

Repeat the same request after a restart. The main thread reads the epic result, ticket tree, decisions and story proof. It must compare the current files and revisions with saved acceptance before reusing work. Keep results available across checkouts. Preserve the journal and baseline when checkpointing. Do not store credentials in results.

- The epic file `epic-<slug>-result.md` sits **inside** its epic folder. It records pending assignments, outcomes and remaining work.
- `tickets/story-<slug>-result.md` holds the independent verdicts and proof. A locally verified working file still needs review of the final commit.
- The hook supplies a reminder on startup, resume and compaction. It launches nothing and makes no acceptance decisions. The [skill](skills/bmad-delivery/SKILL.md) guides the coordinator. Neither mechanism prevents another agent or person from bypassing the workflow.

## CI and owner decisions

Before publication, create `.bmad-delivery.toml` at the project root from [the example](project.example.toml). Use the actual repository, target branch, required check-run names and numeric GitHub App IDs. Keep this policy under owner review. The example deliberately fails until configured. Keep specifications, architecture and test commands in the project.

From the project root, observe the exact approved review candidate once per permitted CI check. For a release, supply the independently verified integrated commit.

```bash
python3 .agents/skills/bmad-delivery/ci.py "$reviewed_sha" --pr "$pr_number"
python3 .agents/skills/bmad-delivery/ci.py "$release_sha" --release
```

The read-only command exits nonzero on missing, ambiguous, skipped, pending or failed required checks. PR mode reads the open, ready PR's target and head before and after the check lookup. Release mode checks the supplied commit only. It does not resolve tags, validate a review receipt or authenticate approval. Use unique check names and GitHub check runs on the exact commit. Legacy commit statuses and synthetic merge-only results are unsupported.

After fresh review and passing CI the owner explicitly approves the exact action and revision. Merge and release are separate owner operations. Recheck on drift. Protect branches and tags on the host and withhold publication authority from workers. Local guidance cannot enforce remote permissions.

## Update or remove

Use a reviewed extension revision. Run one of the following from that checkout.

```bash
python3 install.py update "$project"
python3 install.py remove "$project"
```

Install and update reconcile the same files. The manifest uses a local source and performs no remote upgrade. Stop if the destination is unmanaged, locally edited or linked, or if the managed hook has drifted. Preserve changes and reconcile with the original package before retrying. Repeated removal is safe. Empty hook containers may remain. Project policy, ticket history and existing hooks stay in place. Review hook trust again after changes.

For development use `python3 -B -m unittest -v`. Requalify the renderer, worker handoffs, hook and CI checks before changing pinned versions.
