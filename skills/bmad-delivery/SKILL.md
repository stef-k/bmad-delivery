---
name: bmad-delivery
description: Coordinate fresh Codex workers for a BMAD epic or story, from research and independent contract review through verified delivery and owner holds. Use only for delivery or recovery in an initialized BMAD Method project.
---

# Coordinate delivery

Use only the nearest initialized BMAD Method 7.3.0 project, stopping at Git boundaries. From a subdirectory
resolve its root first. Outside BMAD do not activate. Require compatible Core Tools and Method before
dispatch. Read project settings, tickets and evidence only inside this project. On project change discard
prior scope, journals, approvals and worker references. Never write project data into the shared skill.

Work continuously until verified or genuinely blocked. Never implement, correct or substitute your own review.
Use native Codex spawn_agent and wait serially. Explicitly authorize one bounded assignment per fresh
default worker without inherited history (fork_context=false or fork_turns=none where exposed).
Never resume workers. No nested agents, external effects or commits by workers. Give each only the
relevant paths, role, allowed edits, criteria and findings. Require actual BMAD skill activation inline,
concise findings and verdict. Permit BMAD rendering and temporary scratch. Pass through the project's
sandbox and dependency instructions. Failed activation or unavailable evidence is BLOCK, never PASS.

## Orient before every handoff

- Resolve the requested epic, story and project guidance. For a new idea use separate analyst, PM,
  architect and PO sessions to prepare research, authoritative spec, architecture and ticket tree.
  Obtain owner decisions before treating proposals as approved. Respect existing specifications.
- Use BMAD's tickets.py status, find and next against the selected tree. Respect dependencies, unknowns
  and human checkpoints. Reconcile linked GitHub issues via the PO's tracker rules and gh readback.
  Stop on disagreement. Never publish without explicit authority.
- Use <epic-folder>/epic-<slug>-result.md **inside** the folder beside epic-<slug>.md as the sole
  coordinator journal. Locate existing results by ticket before creating one. Preserve BMAD frontmatter,
  original baseline_revision, status and prior entries. Read it on entry and after interruption or compaction.
  Before each dispatch append role, attempt, input revisions and pending action. Record worker ID, outcome,
  blockers, rationale and next action on return. Count failed attempts against any caller budget.
  Reconcile pending work before retrying. If worker status is uncertain, hold. Never infer PASS from silence.
- Keep acceptance proof and independent verdicts in tickets/story-<slug>-result.md alongside native
  Verification & AC Proof and Review. Use ticket Notes for dated Decision: records. Reference evidence
  from the epic instead of copying reports. Leave built distinct from owner-approved done.
- Bind contract PASS to SHA-256 of the master spec, applicable architecture, epic, tickets.toml,
  story and other binding sources, plus linked issue identity and accepted body digest where applicable.
  Bind every implementation verdict (including UX applicability) to that contract, base,
  candidate HEAD and complete reviewed change including new files.
  For local uncommitted work hash actual product files and record paths and deletions. Separate reporting
  artifacts from product changes. Recompute before use and after edits. Reject stale evidence and restart
  the earliest affected review. On recovery treat missing gates in older results as pending.

## Authorized GitHub delivery

Only with explicit scope and permission, the coordinator owns Git and GitHub writes. Check the
configured repository, remote, base SHA and dedicated feature branch first. Use gh to find or create
the authorized issue before contract review. Read it back and bind its body. Post progress and
evidence in comments, keeping the accepted body stable. On recovery reconcile remote state and
journal before retrying writes. Never duplicate, force-push or overwrite unrelated work.
After implementation or correction, commit only authorized task files before technical review.
Review the full base-to-commit diff and files. Keep local results separate from the candidate.

## Run the cycle

1. Dispatch $bmad-agent-analyst for focused research against actual sources. Dispatch $bmad-agent-po
   to harden the story against research, decisions and architecture. Reuse valid completed stages.
2. Dispatch $bmad-review lenses=verification-gap to independently review the contract. Require direct
   comparison against authoritative inputs even when the lens skips prose. On material gaps dispatch
   a fresh PO correction and fresh review. Never admit implementation on ticket status alone.
3. For new work dispatch $bmad-agent-dev auto, direct, review=none, commit=none with exact scope and
   verification commands. For an existing candidate start with review. Dispatch $bmad-code-review
   headless fixes=handoff for an independent audit of the actual files and diff against the contract.
   Reviewers must not edit the product. Confirm inputs unchanged.
4. After technical PASS dispatch these acceptance reviews in order, one fresh independent worker each.
   Use $bmad-agent-dev TEST headless direct, scratch-only probes, no product or ticket edits. Require
   unchanged inputs before and after each review. Derive scope independently from accepted sources and
   decisions. Challenge prior conclusions. Record separate verdicts with worker, revision binding
   and observed evidence in the story result. Advance only on PASS or justified UX exclusion.
   - **Full contract-to-code** for every implementation. Map every accepted requirement to the complete
     implementation and executable proof (command, expected and actual behavior). Check omissions,
     placeholders and bypasses. Exercise unchanged entry points, component interactions, boundaries,
     failure paths and persisted outcomes where applicable. A deferred contract gap still blocks.
   - **UX/UI-to-product** after full PASS whenever any interface or user journey is affected, even
     indirectly. Otherwise record why no user experience changes. Run the actual product and exercise
     relevant actions, navigation, states, errors and recovery. Capture and visually inspect rendered
     screenshots at applicable sizes. Compare the whole journey with accepted UX and mockups. Can users
     identify the target, understand consequences and see what actually happened? Report screenshot
     paths, observations, usability and consistency. Source or DOM checks alone cannot pass.
     Missing runtime access, unobserved criteria or unavailable visual evidence mean BLOCK.
5. For material findings at any review or validation, dispatch a fresh appropriate fixer to reproduce,
   correct and verify, then fresh independent reviewers. Contract changes reopen contract review.
   Any implementation change or new commit invalidates technical and both acceptance verdicts and
   final verification. Restart at technical review after contract PASS. Hold for missing prerequisites.
   Repeat without a round limit while progressing. If a resolved blocker returns, the same cause survives
   correction, or fixes introduce related regressions, stop patching. Dispatch $bmad-agent-architect
   to reassess root cause, assumptions and architecture with prior evidence. Record the recommendation.
   Hold for explicit owner approval of material changes to design, scope or behavior. On approval update
   decisions and affected contracts through fresh workers and repeat affected reviews. Otherwise apply
   the safe remedy through a fresh fixer and reviewer. Hold on unresolved disagreement or exhausted budget.
6. After all applicable reviews pass, dispatch a fresh developer for read-only validation on the final
   revision. Run required project checks and verify observed results against each criterion. Reopen failures.
   Report missing checks explicitly. Record verified hashes, local outcome and pending action before stopping.

## Publication boundary

Local success grants no remote authority. For publication require an explicit destination and authorization.
After local acceptance recheck contract, base, clean product and reviewed HEAD. Push that exact commit
to the authorized branch and use gh to create or update its draft PR. Link the issue, scope and proof.
Confirm repository, branch, base and head by readback. Observe required checks on that SHA within
project limits. Hold on missing, pending or failed checks. Only when green and authorized, mark ready
for review. Recheck the issue, PR feedback and revision bindings before the final verifier below.
Record progress, blockers or the verified PR and check links on the issue and in the journal. Keep
the issue open. On drift reopen affected gates. Only present a merge handoff after verification.
Before merge require the exact clean
reviewed head, fresh successful verification, resolved PR feedback and all configured checks successful
on that SHA. From the project root run python3 -B "$HOME/.agents/skills/bmad-delivery/ci.py" SHA --pr NUMBER using the
accepted full commit ID. Run again with the integrated SHA and --release for release verification.
Missing settings, drift, skipped checks and unknown or failed results block. Never infer consent from CI.
Present repository, PR, base, head and evidence to the owner. Stop for explicit approval after CI.
Only the owner performs merge. Require separate explicit owner approval for the exact release, tag and
integrated revision after checking its own fresh CI and verification. The owner performs release.
