# Publish provenance and Lens boundary

## Current source behavior

Publish `main` at `432f3e1b2536c645bcb0b5219914b2a73b125ed4` consumes a
reviewed MAKE bay and keeps publication draft-only. The MAKE adapter
regenerates the native edition in disposable storage and requires the same
input fingerprint and output hashes before projecting it. The projection
requires an accepted A/E/D record review, an eligible editorial status,
explicit public copy, and at least one safe source URL. It preserves review
state, public notes, source article IDs/URLs, and event stage history.

The sanitized Desk manifest carries aggregate source identity: edition-input
fingerprint, Join, Dispatch, Digest, exact proposal hash, and scope hash. It
does not carry process grades or packet-to-Store-row provenance. The channel
build receipt binds the exact edition-manifest hash, the pinned baseline
commit, renderer hash, and every generated output hash. The renderer adds no
release authority: the product remains `unpublished`; no email delivery,
deployment, or public release occurs.

## Genero boundary

The preceding Join-to-Store trace supplies an internal transform envelope that
can connect each included event/Store row to its consumed packet, packet grade,
and Stream record positions. A Genero publication-evidence envelope can bind
that private lineage to the sanitized edition hash and then to the channel
receipt/output hashes. Keep this envelope internal to the system/Pack and
available to Lenses; it need not expose process grade or private evidence in a
public edition manifest.

This preserves separate predicates:

- provenance grade describes evidence linking bytes to an invocation;
- A/E/D describes an owner's evidence decision;
- `publish_status` describes editorial eligibility;
- `unpublished`/released describes the publication lifecycle.

An accepted A/E/D review does not raise G1 to G3. A G3 packet does not establish
that its claims are true, accepted, or publishable. A generated build receipt
does not authorize release. A Lens may combine these facts to explain exactly
which links are missing. A View may present the public citations and editorial
state without routing an action or converting provenance into approval.

## Candidate Stream evidence

The candidate model hashes the private publication-evidence envelope and
records the hash with the same fixed-nature c66/c2 relationship used elsewhere:
c66 reports the world-side build evidence; c2 asserts that exact hash in the
frame; `ev.records` connects them (F changes only). This records that the
unpublished edition/build is what its receipt says it is. It does not assign a
new verb name, alter any axis, grant release authority, or replace a separate
c10 review/c12 grant for any later release operation.

The synthetic Reader trace passed as lab run
`20261204T100703732108Z`. It verified the c66/c2 relationship (`66 XOR 2 =
64`), matched both records to the private evidence-envelope hash, kept
`unpublished` in both manifest and receipt, and confirmed the public record
projection does not include the private grade/provenance fields. No release
grant or release effect is modeled. The full six-bit nature is asserted from
the encoded coordinate for both entries.

The trace also emits a candidate Lens projection with distinct fields for
per-input provenance grade, A/E/D review state, editorial eligibility,
publication lifecycle, and external delivery. Downgrading provenance from G3
to G1 changes only that field; the other recorded states do not silently
become approval or release decisions. The Lens declares no action routing and
does not invent an inventor attribution without a source. A View may present
this projection; the tested fixture executes no command.

## Limits and next work

The 128-position names remain candidate labels; the six header bits remain
the coordinate's nature and are asserted independently of the label. The
implementation at `publish` does not consume the Genero input-grade or
row-lineage envelope; adding it is a system-level proposal, not current Publish
behavior. Current draft generation/build is distinct from the simulated future
external release protocol in P1. The c66/c2 envelope and Lens projection run
against the v0.1b Reader, but no live Genero Pack or Publish adapter consumes
them. Reader product architecture remains deferred.
