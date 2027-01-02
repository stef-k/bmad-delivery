# Security policy

Follow the [maintainer’s reporting policy](https://github.com/stef-k/.github/blob/main/docs/SECURITY.md). Use [private vulnerability reporting](https://github.com/stef-k/bmad-delivery/security/advisories/new) or contact the maintainer privately through [stefk.me](https://stefk.me). Never file a public issue about a suspected vulnerability. Include affected versions, impact and minimal reproduction steps using disposable data.

Remove tokens, repository contents, session identifiers and private screenshots from reports. Do not send raw Codex transcripts. Report unexpected hook execution, cross-project data exposure and incorrect acceptance of CI results.

Review installer changes and the exact hook before granting trust. Give workers only the permissions their task needs. The owner controls release and merges by default.

For [coordination across repositories](README.md#coordinate-repositories), authorize
each target before access, including reads. Check each source’s disclosure rules
before sharing identifiers, artifacts or logs with workers or other audiences.
Verify provenance and the trusted digest before transfer and use. These are
coordinator instructions. Keep repository access controls in place.

In v0.5.0, [delegated merge](README.md#delegate-a-merge) requires explicit authorization
for each target and a bounded scope. Neither an upgrade nor routine decision authority grants it.
GitHub checks the submitted head SHA but the target can change independently. Delegate only
where you can establish exclusive branch and PR control, including automation. Preserve
repository protections and verify workflow provenance and the actual tested revision.
A successful CI observation grants no permission. Keep release with the owner.
