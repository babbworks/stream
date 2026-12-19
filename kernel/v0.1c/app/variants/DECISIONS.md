# Stream app depth decisions

This is the app's implementation decision ledger, alongside the existing
frozen variant index. It does not make or change a Stream specification
decision. Owner questions remain open until the owner decides them.

## APP-001 — Private reads without an authenticated viewer

- Date: 2026-12-19.
- Context: the existing reveal rule checked whether the recorded author was a
  verified owner; it did not authenticate the person viewing the material.
- Options: treat the act author's identity as the viewer; build a viewer
  authentication boundary; or withhold private read results until one exists.
- Chosen: withhold in `gate_read` and act detail until viewer authentication
  exists. Missing or unrecognized sensitivity is private.
- Why: the author of an act and the person viewing it are different identities.
- Interpretive code: the existing sensitivity fold and read gate remain; the
  author-as-viewer inference is removed. No authority is stored in this view.
- Cost: private reads cannot be revealed, including to a legitimate owner.
- Revisit: a verified owner session and a complete route-level privacy boundary.
- Limit: this is not yet a complete privacy boundary: raw Writer rows, CAS,
  receipts, and export routes must also be audited and gated. Do not describe
  the app as providing private-data isolation until that work is complete.

## Open owner decisions

- Directory scope and cross-provider directory bridge.
- Saved Views storage and portability.
- Tracking represented as acts or as a derived view.
- People directory scope and identity authority.
- Search index home and lifetime.
