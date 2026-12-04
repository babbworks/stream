# Three c12 grants, three authority targets

## Question

Can a Genero Store operation use one c12 grant as a general authorization, or
must the log-writer, attributed-recorder, and business-operation permissions be
validated separately?

## Source-grounded Reader probe

The probe uses Stream's Python v0.1b reference Reader and the proposed 128-row
table. It creates only synthetic actors, a synthetic log, and a rehearsal
Store identity. The fixed nature of each grant is
`c12 = frame/sign/fact/other/may/into`; the possible operation is
`c80 = world/sign/possible/self/in/into`.

Three c12 grants use that exact same header nature, but have different
operands:

| Grant | Holder / subject | Target / object | Action | Guard it satisfies |
|---|---|---|---|---|
| Recorder's log right | Genero writer | Collaboration log | `record` | 709: this recorder may append to this log |
| Record-for right | Genero writer | MAKE Store service actor | `record` | 706: this recorder may write with `for` set to this actor |
| Store permission | MAKE Store service | Exact Store | 80 / promotion | The service actor may perform this business operation |

The generic Reader refuses the c80 attempt with 709 when the business grant and
706 authority exist but the writer has no right on the log. It refuses with 706
when 709 and the business permission exist but the writer lacks a record-for
grant. It accepts only after all three grants apply to the submitted
recorder/actor/target. Trying to use the writer's log grant as the service's
business authority is refused with 610 because the `under` grant is not held by
the actor. The probe also checks the exact c12 and c80 nature strings against
the 128-position table.

Evidence: run `20261204T082338502163Z` (the recorded stdout is the JSON
result). The first run
`20261204T082244287472Z` exposed an unknown-recorder setup: the attempted
recorder had not yet been declared by a grant. The corrected fixture gives it
the record-for grant before isolating the missing-709 case; no result from the
first run is treated as a 709 finding.

## Consequence for Genero

The coordinate is a fixed nature, not a complete permission token. Multiple
records can have c12's same header nature while their holder, target, and
action operands make them different grants. A Pack must bind each c12 to its
specific operation and actor, and the service adapter must establish the
authenticated `rec`, authenticated `for`, and Register subject owner. A Pack's
membership and a Store action grant do not by themselves confer log-write
authority.

The authority implementation is version-specific. Stream's v0.1b Python
Reader specifies 709 followed by 706 and the lab probe exercises those guards.
The 24 November Rust v0a build instead checks a recorder's `record` grant for
a different `actor`; its current `check_entry` path does not check a
log-targeted 709 right, and its `actor` field is not the v0.1b `for` contract.
The existing Rust scenario `authority_retries_and_gaps` was run directly: its
`human:op-03` submission and `scale:s1` measurements have no log-scoped writer
grant and are accepted. Run `20261204T082639728142Z` passed with that exact
scenario selected. This confirms the source-level difference for the Rust
crate tested; it does not make the 24 November build a 128-position Reader.
Therefore Genero must pin the Reader/spec contract used by each writer and may
not treat “Stream supports 709” as a version-independent runtime guarantee.

## Limits and next step

The reference Reader probe proves synthetic grant separation; the Rust scenario
proves the current writer-version difference. Neither authenticates a
production Genero service identity or executes MAKE Store promotion. Before
activation, select the writer implementation/version and verify its
authentication and 709 behavior end to end; retain the business operation
grant and native Store identity gate as separate checks.
