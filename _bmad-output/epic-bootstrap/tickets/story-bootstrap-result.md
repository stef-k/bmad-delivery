---
title: Bootstrap BMAD Delivery from an ordinary session
type: feature
ticket: '6'
created: '2026-12-31'
status: in-progress
baseline_revision: b7865d8b91c40bacf3a4851a338cc06561624f43
risk: high
---
# Story 6 evidence

## Review

2026-12-31 — /root/review independently passed the proposed contract at 8a47920cfd56bbccc542fe2d42713885565c1c91 for owner consideration. Native bmad-review verification-gap returned an empty list for static prose. The verdict relies on direct comparison of the story and Notes with both live issues, ticket tree, package behavior and native BMAD setup guidance at 8ab4695d53138a554fb473030fd11cfb47c6dafc.

The owner must decide whether to pursue first installation during an active session with subsequent restart and human trust. The published README instructs users to close sessions. Safety and end-to-end qualification remain open.

## Verification & AC Proof

No implementation or acceptance tests for issue 6 yet. Local prerequisites only — native setup reported current, direct detector invocation recognized this checkout, and the published CI reader verified Delivery package from App 15368 on integrated main at the baseline above. This does not establish trusted startup or candidate CI.

## Contract inputs

The epic journal records the linked issue and parent SHA-256 values, rechecked after review. Those bodies supply the specification. Existing package sources define the architecture. Local SHA-256 values verified before and after review follow.

```text
dfd392526f7fe4045c155c2de0bfcaeedb772736666f0eeb230be9aad1eb549e  _bmad-output/epic-bootstrap/epic-bootstrap.md
2bb49fe425e3480b3baefea7f0feab0e9e55b0d0301c4feeda7ed5946a547374  _bmad-output/epic-bootstrap/tickets/tickets.toml
3ecd7d3606c664045548fc59fb2dbc0a4ab4d89a0bdddaf9a808885d4b83386f  _bmad-output/epic-bootstrap/tickets/story-bootstrap.md
297dc44081e780c1d43dc8b5381525e49f537bfefb297a1a6f79ff87803e5c82  README.md
ef160f75f9ae7908ab4e83b848eb907814a16b5ca234fcace48d45fdbaeb4201  VALIDATION.md
0e56509b9a18fa3dbd7dbeba2d255c700d1ce8a15f49119a82bcee45c8ca5570  SECURITY.md
9d6a81665a65170e4beb136dedfa523c60c9aa37d6290d914dccb05eb62d9f76  install.py
eef039a2fd3c8f47e8dab3775ad5bbdcbfd62974ec00004929458b39ec216b1a  skills/bmad-delivery/SKILL.md
c58f5d51b705b10f910ac5dc5ea2f8b651a9387b3647324ecfcd95247b56b0ff  skills/bmad-delivery/bmod.toml
92d6db911bb8abf24ea3f0d5cb1d9cf95b1a54945efe90760b806f7e6f4cfd1e  skills/bmad-delivery/ci.py
5a9c7e725a09e29426fdd4c0d2ac34987c937e603514cb31ff9fb194e3d4314e  skills/bmad-delivery/session-start.json
af8f0423befbe64e3f93fe9cfa7cc499d9a2bd1280112ea805d5571be0c5d420  skills/bmad-delivery/session_start.py
690a95e45663d252d27c0fded6175338920effe7742313d77dd6440c5bffcd10  .github/workflows/tests.yml
a34510ebcc902022fa6d9854b35c5722b82c1021eefa9f5828987e184e9fe972  .bmad-delivery.toml
262a38cba088bf4fa1d8465941142c2599d0165a702e8bac923d3c7e2a167466  _bmad/config.toml
```

## Approved delivery reviews

Owner approved the reviewed contract at 4840b85. See Notes and 34458f7 for the recorded decision. Base b7865d8 and both issue hashes above remain fixed.

- /root/tech technical BLOCK at e2aeae649cbf162ce1175d370a4d9215f8d6469c, binary diff SHA-256 57dabd38d612ca162b62ee3e0b1014f4eceae97ba8cb8a5db4d270924e256101. Invalid saved Git branch could proceed to replacement. Correction required.
- /root/fix_target reproduced replacement on e2aeae6. Extended existing test failed for both saved targets before correction. Five tests passed after validation was shared.
