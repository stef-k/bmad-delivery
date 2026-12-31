---
id: 6
type: story
title: Bootstrap BMAD Delivery from an ordinary session
parent: epic-bootstrap
covers: [REQ-01, REQ-02, REQ-03, REQ-04]
after: []
refined: true
hitl: true
risk: high
---
# Bootstrap BMAD Delivery from an ordinary session

## Description

From ordinary Codex, ask to install BMAD and Delivery, prepare a named checkout and coordinate an approved story. The agent handles discovery, installation, configuration and verification. The person provides credentials through trusted tools, reviews permissions and hook trust, confirms pending setup answers and decides unresolved scope or policy. This proposal awaits independent review and owner approval.

## Requirements

### REQ-01 — Install once

- WHEN starting without skills or project context, the README shall give one conversational request identifying the trusted bootstrap source, target, authorized work and limits.
- BEFORE changing anything, the agent shall report readiness or specific remedies for Linux, Python 3.11+, Git, uv, authenticated Codex CLI 0.180.0 with hooks and subagents, Node 22+/npm for Skills CLI, and access needed for the chosen path.
- WHEN compatible verified components exist, the agent shall reuse them across projects.
- WHEN installation is needed, the agent shall present sources, pinned versions, affected locations and trust implications for consent before execution.
- WHEN authorized, the agent shall install complete official Core Tools and Method bundles globally for Codex via Skills CLI from BMAD-METHOD v7.3.0 (both module paths with `#v7.3.0` and `--skill '*'`).
- BEFORE extracting Delivery, the agent shall verify the pinned official release archive (v0.1.0 baseline) against its matching SHA256SUMS in clean staging.
- IF provenance, integrity, compatibility or consent fails, THEN the agent shall stop the affected operation with a safe recovery step.
- WHEN managing Delivery, the agent shall use the reviewed release installer with the intended user and CODEX_HOME, preserving unrelated hooks and refusing conflicts or altered managed files.
- WHEN a restart is necessary, the agent shall leave a concise, secret-free resume instruction identifying target, completed steps, remaining authority, budget and next check.
- BEFORE relying on activation, the agent shall confirm fresh-session discovery after human review and trust of the actual SessionStart command in /hooks.

### REQ-02 — Prepare the selected project

- WHEN entering the checkout, the agent shall check the Git boundary, effective skill sources in project-first order, module versions and native BMAD status.
- IF a shadow, partial setup, unsafe path or workspace mismatch prevents trusted operation at the selected root, THEN the agent shall hold for reconciliation without falling back to another project.
- WHEN initialization or approved repair is needed, the agent shall follow native bmad setup with uv and all active roots, preserving instructions, customizations, settings, specs, tickets and evidence.
- WHEN native questions remain, the agent shall await explicit answers or confirmation of summarized defaults before writing answers or running configuration.
- IF migration, deletion or a wider update is needed, THEN the agent shall obtain separate authorization before proceeding.
- BEFORE dispatch, the agent shall verify the detected root, working runtime, both effective 7.3.0 modules and global Delivery guidance in that project.

### REQ-03 — Establish hosted policy

- WHEN local-only work is requested, the agent shall proceed without hosted discovery, GitHub credentials for delivery or a CI policy file.
- WHEN hosted work is authorized, the agent shall reconcile effective fetch and push destinations, branch tracking, intended base and GitHub repository settings with the authorized target using Git and read-only gh.
- WHEN assessing that base, the agent shall reconcile applicable protection and active rulesets with workflow definitions, existing requirements and all pages of check runs on a known full revision of that repository.
- WHEN proposing policy, the agent shall show the target, complete required names, one trusted positive numeric App ID per name, supporting evidence, uncertainties and changes in one concise approval request.
- IF authoritative metadata is absent or inaccessible, THEN the agent shall disclose the limitation and request an explicit decision on the evidence-supported project policy, retaining all known obligations.
- IF target or access is unresolved, CI is absent, coverage is incomplete, a producer is missing or ambiguous, or a requirement cannot be represented, THEN the agent shall block hosted delivery while leaving authorized local work available.
- ONLY AFTER approval, the agent shall safely persist the validated repository, base and nonempty required mapping in project-root `.bmad-delivery.toml` with unrelated settings intact.
- IF the file is linked, invalid, concurrently changed or cannot be safely updated, THEN the agent shall preserve the existing file and report the blocker.
- WHEN resuming or before hosted action, the agent shall revalidate saved approval against actual target, trust, coverage and scope, reusing unchanged decisions.
- IF material drift occurs, THEN the agent shall suspend affected work for renewed approval without silently dropping requirements.
- WHEN verifying hosted results, the agent shall use the existing exact-revision reader from the compatible root with the approved settings and reviewed full SHA in the applicable mode.

### REQ-04 — Hand off within authority

- WHEN setup succeeds, the agent shall report actual changes, remaining holds and the next authorized action.
- WHEN explicitly directed to coordinate, the agent shall pass the selected story, sources, checks, permissions, remaining budget and outstanding holds to the existing single-story workflow.
- WHEN interrupted, the coordinator shall reconcile native records and actual Git and applicable GitHub state before resuming the first unverified step within budget.
- IF authority, evidence or budget is insufficient, THEN the coordinator shall stop with the pending action.
- WHEN shipping, maintainers shall document the conversational journey, prerequisites, pins, trust, limitations, manual recovery, update and removal in README with CHANGELOG and validation evidence.

## Invariants & Boundaries

Keep upstream BMAD unchanged, one global Delivery skill and hook, native project state and independent review gates. No work on opening a session alone. No manual configuration, role names, SHA or App ID lookup, verifier commands or worker relays required. Discovery never triggers CI or changes remote settings. No inferred write, closure, merge or release authority. No production install, visibility change, paid CI or release under this story. Issues 3–5 own broader scopes. Verify integration before v0.2.0 acceptance.

## Verification

| Case | Input | Observable proof |
| --- | --- | --- |
| REQ-01 | Clean disposable user, real standard Codex, README request outside project | Redacted transcript through installation, trust, restart and activation with resolved pins and checksum. Record human steps. A scripted install alone cannot pass. |
| REQ-01 | Wrong checksum, denied consent or trust, edited hook | No unverified execution or false activation. Preserve edits and show recovery. |
| REQ-02 | Fresh checkout, second project, existing initialized project, ordinary Git checkout | Compare roots, status, files and hook output. Distinct state, preserved work, one installation, silent outside BMAD. Repeat setup, update and remove twice without collateral changes. |
| REQ-02 | Unanswered defaults or incompatible project shadow | Observe pause before configuration or dispatch. Resume after explicit resolution without duplicating setup. |
| REQ-03 | Real or accurately simulated hosted repository with checks across pages and policy sources | Compare proposed and persisted pairs to expected membership. Reopen with unrelated settings intact. Existing verifier accepts exactly one completed success per pair on the reviewed ready PR head with stable base and head. |
| REQ-03 | Unavailable protection, then incomplete runs, ambiguous App, missing CI, unauthorized remote or changed base | Distinguish explicit fallback decision from blocked coverage or target. No silent rewrite or hosted PASS. Local-only still works. |
| REQ-03 | Draft, moved head, skipped or failed required job | Observe verifier rejection. Reuse unchanged package evidence where applicable. |
| REQ-04 | Approved local story with finite budget, interrupted and resumed | Inspect native journal and story proof for unchanged limits, reconciled attempts, independent gates and no unauthorized writes. |

Verify: Repeat the README request in a fresh session for the same project. Confirm reuse of unchanged policy without another installation or dispatch beyond the original authorization.

## References

- Parent — _bmad-output/epic-bootstrap/epic-bootstrap.md, Requirements
- Scope — [Bootstrap #6](https://github.com/stef-k/bmad-delivery/issues/6) and [delivery epic #2](https://github.com/stef-k/bmad-delivery/issues/2)
- Baseline — README.md, Install and GitHub setup, VALIDATION.md, What has been exercised
- Upstream — [Install and pin](https://github.com/bmad-code-org/BMAD-METHOD/blob/v7.3.0/docs/start/install-bmad.md) and [native setup](https://github.com/bmad-code-org/BMAD-METHOD/blob/v7.3.0/skills/core-tools/bmad/references/setup.md)

## Notes

- Open question: The current installer guidance requires closing active Codex sessions. Proposed for review — retain closure for updates and removal, qualify a first install from a running ordinary session followed by mandatory restart and trust before use. If unsafe, hold for a supported agent-driven alternative. Manual installation cannot substitute for qualification.

- High risk because global changes affect every checkout. Additionally interrupt setup between installation and trust and confirm recovery never confuses installation with consent.

2026-12-31 Decision: Stop for owner approval after independent contract review and before implementation.

2026-12-31 Decision: Owner approved this contract at 4840b85 including qualification of first installation in an active session, mandatory restart and human hook trust before use. Retain closure for updates and removal. Implement, review, verify tests and CI and prepare the PR. Owner retains merge and release.
