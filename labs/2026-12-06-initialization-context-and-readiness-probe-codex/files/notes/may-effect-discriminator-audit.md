# MAY effect discriminator and transition boundary

## Question and status

Does the two-valued MAY direction identify the four capability effects named across the candidate documents, or does the transition model need another discriminator? This audit reconciles their roles without selecting a wire shape or policy.

## Reconciled source roles

| Effect word | Strongest source meaning | Candidate location | What remains open |
|---|---|---|---|
| **Issue / grant** | Plan 12 `into` appends a grant edge; seed 15 §8.7 creates a fresh one-use grant occurrence under a steward-only guard. | A MAY-into event or the seed's grant-issuance action. | Mapping of issuance action and MAY-into to one canonical fact/effect; general validity/delegation policy. |
| **Consume** | Seed 15 §8.8's protected move includes an exact live grant occurrence in its atomic retirement set; note 18 describes this as generic `C` consumption. The grant remains in history and cannot be reused. | An internal effect of a successful authorized action, rather than necessarily a standalone MAY-out event. | Whether all consumption is action-internal, whether independent consumption events exist, and how multi-use capabilities are represented. |
| **Revoke** | Plan 12 `out` closes/revokes a named grant. BKL-03 requires explicit descendant behavior. | A MAY-out event that targets a specific grant occurrence. | Who can revoke, timing, descendant invalidation, expiry precedence and idempotent retry/refusal behavior. |
| **Restrict / attenuate** | Note 19 names restriction, but no reviewed candidate provides a complete operation or effect rule. BKL-03's child grant subsumption gives one possible shape (narrower action/scope/time/depth). | Possibly issue a strictly subsuming child grant; possibly replace/revoke an existing grant; possibly a distinct policy effect. | Whether parent remains usable, whether restriction changes descendants, how identity/history are represented, and whether “restrict” is one operation or a label for attenuation. |

This distinction prevents an invalid inference: an exact grant occurrence being consumed by an action does not show that the general MAY-out direction means revoke, consume, or both. The action and its typed delta may consume authority as part of its own accepted effect while the MAY family separately records grant and revocation.

## Representation candidates

1. **Keep plan 12's binary signature:** `into=issue`, `out=revoke`; model consumption only in the protected action's exact consume set; model restriction as a narrower child grant (and decide independently whether the parent is revoked). This is the narrowest reading of plan 12, but its equivalence to note 19's broader MAY family is not established.
2. **Add an explicit effect subtype:** retain direction for the broad relation orientation and name `issue | restrict | consume | revoke` in a typed operation/kind payload. The seed must specify subtype validity, authorized actor, exact target occurrence and effect. This requires more than the direction bit and needs canonical grammar/version support.
3. **Bind direction through an activated policy:** a versioned MAY kind maps `into/out` to allowed operations and effects. This can preserve a compact direction but means the type/policy definition is semantically essential and must be present at the prefix. Same coordinates may therefore produce different operation meanings under different active policies.

These are viable design candidates, not an exhaustive proof that no other representation exists. The candidate coordinate count alone cannot decide between them.

## Distinguishing conformance scenarios

| Scenario | Required distinguishing observation | Why a generic “out removes grant” test is insufficient |
|---|---|---|
| One-use grant used by successful move | The action commits, consumes exactly one named grant occurrence, and a later distinct request fails; retry of the same key returns the same outcome. | Consumption is part of an atomic action with a domain effect, not necessarily an independent revocation. |
| Unused grant explicitly revoked | Target grant becomes unusable; grant and revoke remain in history; descendant outcome follows declared policy. | This is revocation, with issuer authority and cascade rules. |
| Grant attenuated to narrower scope | New effective rights are narrower; the source grant's continued rights are explicit; child lineage and interval/depth constraints are checked. | Restriction may preserve the parent, unlike revocation. |
| Expired but unretracted grant | Use refusal is deterministic from the declared time basis, even if no REVOKE record exists. | Expiry is validity evaluation, not necessarily an out event. |
| Possible-mode grant/revoke/consume | Planning state changes while actual authority remains unchanged; it cannot authorize an actual operation. | Modality projection must not silently confer/revoke real authority. |
| Concurrent use/revoke at one prefix | Serialized prefix order determines which succeeds, or an explicit concurrency rule refuses ambiguity; no cache/arrival shortcut. | Event identity alone does not state precedence or reservation semantics. |

Before these can be normative, specify authorization for each effect, definition/version reference, grant occurrence identity, validity-time boundaries and clock basis, revocation-descendant policy, consumption cardinality, restriction semantics, possible-mode realization, and refusal precedence.

## Decision record

- **Decision:** Treat issue, consume, revoke, restrict, and expiry as distinct semantic questions. Do not assume all are encoded by the MAY direction bit.
- **Decision:** Preserve the seed's exact action-consumption example as evidence of internal consume effects, not proof of general MAY-out semantics.
- **Not decided:** Any of the three representation candidates; attenuation vs replacement; whether arbitrary consume events exist; use-count model; cross-version type/grammar.
- **Reason:** Plan 12, seed 15, reduction 18, and note 19 assign different scopes to these terms. The sources provide an explicit consume mechanism for one protected action but not a complete generalized effect algebra.
- **Confidence:** High for the distinction between the protected move's occurrence consumption and an explicit revoke; candidate status remains on all generalized mappings.
- **Next:** Add per-effect rows to the machine-readable authority/operator workbook and conformance backlog. Compare them against BKL-03, exact MAY coordinate cells, and any owner-approved authority profile before proposing adoption.

## Sources

- `docs/creation/review/12-codeable-unfolding-kernel-plan.md` §4 and BKL-03.
- `docs/creation/review/15-candidate-seed-language-and-activation.md` §§8.7–8.8.
- `docs/creation/review/18-seed-reduction-against-the-transcript.md` §§1–2, 7–9.
- `docs/creation/review/19-generative-world-model-and-matrix.md` §§4–6.
- `labs/2026-12-06-initialization-context-and-readiness-probe-codex/files/notes/initial-authority-dependency-audit.md` and `operator_matrix.csv`.

## Machine-readable crosswalk

`experiments/context_probe/may_effects.csv` instantiates the five semantic questions as rows and links issue/revoke to the current candidate instant matrix cells. Consumption is explicitly marked action-internal with no standalone cell selected; restriction and expiry are not falsely assigned a direction/phase cell. The CSV preserves source status and unresolved decisions field by field. It is a research crosswalk, not the normative operator workbook and not a reader input.

## Review vector file

`experiments/context_probe/may_effect_vectors.csv` turns the distinguishing scenarios into eight structured cases: issuance, pre-state self-authorization, one-use consumption/retry, direct revocation, validity and endpoint checks, attenuation, possible-mode isolation, and delegation/descendant revocation. Each case identifies whether its oracle is source-backed, partly candidate, or open; it names the exact owner-policy/encoding dependencies and the limit of what the case would establish. None is an executable or normative conformance vector yet.
