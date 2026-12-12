# Genero multiple-Pack composition probe

## Question

Can a Genero System use independent Packs to constrain different parts of one
workflow record, while the Stream positions continue to express the same fixed
header-bit relationships?

## Candidate semantics under test

- The system profile pins a required Pack closure by name, version, and exact
  byte hash. A target record is not evaluated when a required Pack is absent
  or differs from the profile.
- Distinct active Pack names coexist. A BIND for one name does not replace a
  different Pack.
- Every active rule targeting the record is evaluated. For this probe, a
  refusal by any Pack prevents the c8 membership projection (`no-change`);
  every rule must pass for the projection to add the member.
- Pack evaluation order is canonicalized by Pack name for stable evidence.
  Log order still determines the BIND positions recorded in the result.
- Same-name version replacement and rule-ID collision policy remain only
  partially specified. Issuer authentication and revocation are not modeled.

These are proposed Genero evaluator semantics, not Stream BIND behavior or an
adopted Pack standard. The system profile is deliberately an unpositioned lab
input: assigning it a 128-position coordinate would require identifying its
actual record relationship first.

## Composed example

The shared synthetic history binds two Packs before one c8 admission:

1. `system-admission-core` requires the admission to cite a matching c24
   invitation and a prior c12 grant with holder, collaboration scope, and
   action 8 matching the c8 record.
2. `release-integrity` requires a prior c2 release/manifest identity and a
   prior c10 approval for that exact release and collaboration.
3. The profile pins both Pack files by SHA-256. The two Pack names remain
   simultaneously active and both predicates apply to c8.

The 128-table coordinates retain their recorded natures: c2 is
frame/sign/fact/self/is/into; c8 is frame/sign/fact/other/in/into; c10 is
frame/sign/fact/other/is/into; c12 is frame/sign/fact/other/may/into; c24 is
frame/sign/possible/other/in/into. Thus c24 XOR c8 is 16 (M changes), and c2
XOR c10 is 8 (O changes). Neither the Pack split nor the workflow phase
relabels those bits.

## Results

Python run `20261204T110115187888Z` and independent JavaScript run
`20261204T110127294392Z`
validate the declarations, evaluate both Packs, and compare the structured
results. Both accept when the invitation, grant, identity and approval pass.
Changing only the c10 owner leaves `system-admission-core` passing but causes
`release-integrity` to refuse, so the overall c8 projection is unchanged.
Removing the profile-required integrity Pack refuses as an incomplete Pack
set. Swapping the two BIND addresses leaves the decision unchanged while the
result preserves the distinct BIND addresses. The same runs refuse a changed
hash presented under an active Pack name without a strictly higher version
and reject duplicate rule IDs inside one Pack. The profile pins exact hashes,
so changed Pack content also requires updating the profile.

The same history then binds `release-integrity` v2 at position 8, after the
first admission at position 7. The profile for the later admission pins v2's
exact hash. V2 explicitly supersedes v1 and tightens the c10 approval match to
include the exact manifest digest. The later c8 at position 12 accepts under
v2, but changing the c10 digest makes `release-integrity` refuse. Replaying
the earlier c8 with the v1 profile still accepts under the v1 BIND at position
2; the later BIND does not revise that historical outcome. A same-name
same-version changed-hash fork is rejected, while this strictly increasing
and explicitly superseding v2 is accepted.

When both the c12 action grant and c10 approval are corrupted, the evaluator
returns both refusals in stable Pack-name order, even when the input event
array is reversed. This makes the operator-facing refusal evidence
reproducible across the two candidate interpreters.

This demonstrates a concrete benefit of treating a System as a Pack set: an
independent release-integrity rule can compose with membership authority
without inventing a new verb coordinate or giving the Pack an external effect.
It also exposes an incomplete proof boundary: the profile that states the
required Pack closure is not yet a positioned, signed Stream record, and the
c12 record's authenticity is not established by matching its fields.

## Limits and next work

The evaluator is a pure lab prototype and does not run in the current Stream
Reader, Pack loader, or BIND path. The two packs and their records are synthetic
contracts. This does not prove that Stream logs the system profile, that a
record writer is authenticated, or that an external service has performed an
effect. The exact coordinate and authority for adopting or activating the
profile remain open.

The c12 grant's matching fields are not proof that the grant is authentic.
The source-grounded immediate writer contract is recorded separately in
`notes/log-write-authority-contract-001.md`: pin the Stream writer/Reader
version; authenticate the submitter inside a trusted adapter; derive `rec` and
any `for` actor there; check log-write 709, record-for 706, and the service's
business grant as separate rights. The v0.1b Reader tests this separation
(run `20261204T082338502163Z`); the 24 November Rust v0a path differs and leaves
recorder authentication open. This is the concrete activation boundary; the
Pack-set prototype must not be treated as its enforcement.

Next, test additional authority issuer/revocation evidence and decide which
writer contract Genero will activate against. Then compare the model with
the existing source-backed Join, Store, and Publish compositions before
revisiting Reader product architecture.
