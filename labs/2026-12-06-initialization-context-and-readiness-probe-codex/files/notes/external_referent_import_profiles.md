# A-062 — Imported and externally identified referents

## Question

How can STREAM refer to a preexisting person, device, account or artifact without treating an outside label as a self-authenticating, globally unique `Ref`?

## Source evidence

- v0.1b §5.3 births an unknown `[kind:]local` name through an accepted entry; owner and kind/class are assigned from that log's state and profile. Births disappear when the entry is refused. §6 makes Genesis the first log entry with roots and a policy/seed. The v0.1b conformance/reference generation has no signature field (`sig` is reserved); its names and ownership behavior are local to that version's log rules. The spec's decisions register records accepted/provisional choices for v0.1b, but no decision row found in the identity scan defines cross-log referent federation.
- Candidate seed note 15 §3 defines `Ref` through prior record/definition or committed entity/fact occurrence addresses, and defines `Credential` separately. A Credential is authenticated only by the envelope. It does not specify an import/external-identity constructor.
- Note 16 uses `binding_verified(Ref,Credential)` for a later domain principal mapping. It is a supplied trusted attestation in the example, not a general proof that a person/device/account is the referent described by any external identifier.
- Note 18 permits a local tagged birth occurrence to act as a referent `Ref`; it does not provide an external birth/source adapter.
- The one-log model says the log is the authoritative store and views are pure over a prefix. The unfolding kernel allows absence only in an explicitly complete scope; the method for declaring completeness across logs remains open. The integrity overview says multiple logs require coordination or reconciliation and raises cross-log causality.
- The persistent-questions table explicitly lists cross-log causality, completeness, conflict, reservation and federation as open deliverables.

## Candidate profile comparison

| Profile | Canonical local `Ref` | What identifies the external subject? | Cross-log/replay behavior | Main risks | Status |
|---|---|---|---|---|---|
| E0 log-local only | Local birth occurrence or current-generation local name | No global equivalence; outside identifier may be retained as an attributed claim/evidence | Fully replayable from one log; two logs may intentionally have distinct Refs for the same real object | Applications cannot safely join logs by person/device identity; duplicated local entities require reconciliation | Existing source-compatible baseline; no import equivalence |
| E1 outside ID is the `Ref` | Composite `(namespace, issuer, identifier)` or raw URI | External namespace/issuer claims uniqueness | Requires stable external namespace semantics and policy snapshots for replay | Provider reuse/withdrawal, collisions, identifier changes, privacy/linkability, and network lookup during replay; key existence does not prove real-world identity | No source support; high coupling |
| E2 local Ref plus versioned alias claim | Local Ref remains canonical; typed fact links Ref to `(namespace, issuer, external ID)` with evidence, provenance and optional validity | Explicitly adopted alias policy decides scope, uniqueness and evidence | Replay resolves aliases from accepted local facts at the chosen prefix; offline queries work; cross-log reconciliation can cite alias facts | Alias conflicts, cardinality and privacy scope need policy; a link is not automatically equality or authentication | Candidate most compatible with source separations, not selected |
| E3 witnessed remote occurrence | Local Ref links to `(remote log ID, remote occurrence address, commitment/proof)` | A remote log asserts the relationship; verifier checks the named log/profile and inclusion evidence | Replay requires retained remote commitment/proof and a declared trust/completeness boundary; no live network lookup should silently change a historical result | Proof of remote bytes is not proof of external subject identity; revocation, partial history, forks and cross-log causality remain open | Candidate for provenance/federation, not a general identity solution |
| E4 trusted import/attestation action | New local Ref is created by an authorized importer | A trusted actor asserts the match and records source/evidence; optional external key is an alias | Entire mapping and authority are journaled locally; replay is independent of current external system | Trust moves to importer, evidence validation, correction/revocation policy and source freshness | Candidate profile/action composition; admission policy open |

E2 and E4 can compose: an authorized, evidence-bearing import action can create a local referent and emit one or more scoped alias claims. E3 may be one evidence source for that action. This composition is plausible but no source defines its signature, guards, conflict behavior or adoption authority.

## Identity layers to preserve

1. **Local referent identity:** stable `Ref` used by entries in this log; labels and external IDs are claims about it.
2. **External identifier:** opaque value meaningful only under a declared namespace/issuer/type/version and normalization rule. It is not a Credential and is not proof of the object.
3. **Authenticated claimant:** Credential established by an authenticated envelope; proves who submitted the assertion under the selected profile, not that the assertion is true.
4. **Remote occurrence:** log/address plus a verifiable commitment can identify what another log recorded, not automatically the real-world referent.
5. **Alias decision:** prefix-effective local policy determines whether two links may be treated as an equivalent lookup, ambiguous matches, or conflicting assertions. A reader must not infer identity from equal strings alone.

## Replay, privacy and conflict requirements

- **Offline determinism:** identity resolution in a view must use versioned local facts and retained proofs/policy at the selected prefix. A network lookup can collect new evidence as a later entry; it must not silently rewrite old results.
- **Namespace qualification:** compare `(namespace, issuer, identifier type, normalized value, applicable scope)` rather than a naked string. The normalization and issuer lifecycle are domain policies.
- **Cardinality:** specify whether a local Ref may have several aliases; whether an external key may map to multiple local Refs; whether a mapping is exclusive within a scope and time interval; and the result for conflicts (ambiguous/refused/explicit multi-match). Do not assume one-to-one globally.
- **Corrections:** preserve past alias assertions and their provenance. A reassignment, merge or split is a new attributed correction/mapping event, not an in-place change to Ref identity.
- **Privacy:** global stable IDs can enable cross-context correlation. Prefer scope-limited aliases or keyed commitments when the domain requires reduced linkability; hash-only storage still needs a leakage and evidence-availability analysis.
- **Authority:** policy must state who can attest/import each identifier class, what evidence is required, and who can revoke/correct it. A logged root name or signed source bytes alone do not establish the external object's identity.
- **Federation:** cross-log use additionally needs trust in the remote log/kernel/keys, completeness boundary, causal ordering, fork/conflict handling, retention and reservation rules. The persistent-questions list confirms these are not specified by the import audit's source set.

## Decision

Keep local `Ref` as the candidate canonical entity handle. For exploration, model external identity as a typed, provenance-bearing alias claim scoped by namespace/issuer and an adopted policy; allow a trusted import action to create the local Ref. Do not resolve by raw string equality or live network lookup. This is a research direction only: the sources do not select an import profile or define the evidence/authority/cardinality contract.

## Limits and next obligations

This audit combines the v0.1b name model, the v2 candidate `Ref` model, and cross-log/open-world statements; it does not claim these generations are interchangeable. The referenced `build-specs.md` cited by v0.1b is absent from the checked-in `spec/` tree, so this note relies on v0.1b's own §5.1/§5.3 and recorded decisions for local-name evidence. Next work must specify an import fact/action for one concrete external class, with positive, collision, reuse, rename, correction, revocation, partial-replica and offline replay vectors, before generalizing it.
