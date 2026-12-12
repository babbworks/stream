# Genero System admission: operand-sensitive contract

## Question

Can Genero add invitation, exact-release approval, and digest consistency
requirements to the candidate c24→c8 membership lifecycle without changing the
fixed nature of any 128-position coordinate?

## Candidate composition

The trace composes five positions from the published 128-position candidate
table:

| Position | Candidate name | Fixed nature | Contract role |
|---|---|---|---|
| c2 | CREATE | `frame/sign/fact/self/is/into` | Publisher declares one System release identity and its manifest digest |
| c10 | ATTEST | `frame/sign/fact/other/is/into` | Collaboration owner attests that this exact release is approved for the collaboration |
| c12 | GRANT | `frame/sign/fact/other/may/into` | Collaboration owner grants the operator action 8 at that collaboration boundary |
| c24 | INVITE | `frame/sign/possible/other/in/into` | Operator records the pending invitation for the exact release and collaboration under c12 |
| c8 | ADMIT | `frame/sign/fact/other/in/into` | Operator settles the cited invitation and records membership under the same c12 |

c24 XOR c8 = 16, so M alone changes. The candidate Genero guard does not
rename or reinterpret either coordinate. Phase remains separate.

## Guard contract exercised

Before treating c8 as a Genero System admission, the prototype requires:

1. The admitted release identity resolves to a c2 fact whose manifest digest
   matches the digest embedded in the release's content-addressed identifier.
2. A c10 by the collaboration owner attests that this exact release is
   approved for this collaboration.
3. A c12 by that owner grants the c8 actor action 8 over the collaboration.
   The c8 cites that grant through `ev.under`.
4. The c8 cites a live c24 invitation. Reader continuation rules require the
   c24 and c8 to retain the same subject and boundary; the guard makes the
   invitation mandatory and checks its release and collaboration explicitly.

The c10 is a factual claim; the c12 remains the permission. Neither stands in
for the other. The c24 is a pending relationship; the c8 is the fact of
membership. Membership, exact-version approval, action authority, and the
System's manifest integrity therefore compose as separate record
relationships, rather than being collapsed into a renamed verb.

## Evidence

Run `20261204T085119569454Z` passes four cases against the Python v0.1b
reference Reader and a candidate Genero guard implemented only in the lab
trace:

| Case | Reader c8 | Candidate guard | Finding |
|---|---|---|---|
| Approved release, matching invitation, matching digest | accepts c8 | accepts | Candidate composition succeeds |
| Approved release, no invitation | accepts direct c8 | refuses: required invitation missing | Reader permits a structurally valid direct admission; Genero policy can require c24 |
| Unapproved release with matching invitation | accepts c8 | refuses: exact-release approval missing | c12 over a collaboration is broader than consent for one release |
| Release ID and declared manifest digest disagree | accepts c8 | refuses: digest mismatch | Reader does not validate the Genero content-addressed identity convention |

The source Reader does enforce same-subject/same-boundary c24→c8 continuity
when `cites` is supplied, and it settles that pending item. The gap is that
this link is optional at the generic Reader level. The trace's
`candidate_guard` is not a deployed Genero Pack or runtime; it demonstrates
the operands and prior records a future enforcement layer would need to
inspect.

## Design consequence and limits

Current v0.1b Stream Pack BIND can invalidate an entire coordinate/phase or
tighten a listed broad policy. It cannot require this conditional multi-record
contract. A Genero Pack may declare such a rule, but the enforcing runtime
must be designed and tested. A preflight implementation is also possible;
either way it must run before c8 is accepted as a Genero activation decision.

The test uses synthetic actors and identifiers. It does not resolve a real
System dependency closure, load code, activate services, authenticate an
operator, or establish that these candidate names are normative. It does not
alter Stream's 128-position table. Reader architecture remains deferred until
the broader operation-composition work is complete.

## Prefix and replay rule

The candidate guard evaluates approval and release-identity evidence only in
the log prefix before the c8 admission. The Reader trace now appends a
structurally valid owner c10 after c8; the generic Reader accepts that later
claim, but the Genero guard still refuses the earlier admission because it
cannot be authorized retroactively. The trace passes as run
`20261204T101941650514Z`. The c8/c10 and c2 relationships retain their fixed
table natures; position order is an additional Pack predicate, not a bit or
phase reinterpretation. The guard also reopens each generated log and
recomputes the same verdict/reason from the same c8 prefix; this repeatable
append-view/replay check passes as run `20261204T102255408012Z`.

This is one deterministic replay rule: given the same immutable log prefix,
Pack hash/version, and predicate version, the c8 result is recomputed from the
same prior records. The trace directly exercises late c10 and identical
reopened-log evaluation; it does not yet
exercise a late c2 declaration because the Reader refuses the attempted c2
write under this fixture's authority (failure runs
`20261204T101705539988Z` and `20261204T101851615170Z`, code 707). A broader
Pack rule format still needs explicit historical-version behavior and
cross-implementation conformance vectors.
