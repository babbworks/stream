# Binding a reviewed promotion plan to c12

## MAKE source facts

At MAKE source commit `f670eb4`, `assembly/promote.py::build_plan` computes a
plan fingerprint from the initial Store state, ordered Join entries (including
proposal and baseline hashes), resolutions, and the unreviewed flag.
`apply_plan` requires a verified enrolled reviewer, recomputes the plan, checks
Store authority and blocked conditions, and compares the fingerprint before
effect. Each Join commits in its own transaction; its promotion ID is generated
inside that transaction and is only available after commit. A partial commit
therefore needs a new plan and review for the remaining Joins.

## Candidate record composition

The strongest current candidate keeps `service:store` as the stable actor and
adds an explicit reviewed-plan record sequence:

1. **c2 plan fact:** a plan service writes the exact plan SHA-256 as a property
   of a content-addressed plan object.
2. **c10 attestation:** the enrolled reviewer records the same property and
   cites c2. c10 differs from c2 only in O, the owner/other bit; it is the
   other-side `is` record. The reader accepted this relationship.
3. **c12 authority:** the reviewer grants Store the c72 production-membership
   action over the production boundary. c10 and c12 share a batch id derived
   from the plan hash, so the Stream batch accepts or refuses the attestation
   and grant together. The adapter's separate `record` grant lets it record
   for Store; c3/c2 standing reports do not consume the c12 permission.
4. **c72 effect report:** Store reports the Join entering production and cites
   the exact c12 grant with `ev.under`. `uses` on c12 bounds how many c72 rows
   can use it.
5. **c3 then c2 standing replacement:** c3 withdraws the prior Store standing
   by citing its old c2 fact. Since c3's out-of direction leaves the property
   undefined, a new c2 writes the post-promotion hash. c72, c3, and this new c2
   share one effect batch so the log cannot commit a withdrawal without the
   replacement fact.

The candidate natures are unchanged:

- c2: `frame · sign · fact · self · is · into`
- c10: `frame · sign · fact · other · is · into`
- c12: `frame · sign · fact · other · may · into`
- c72: `world · sign · fact · other · in · into`
- c3: `frame · sign · fact · self · is · out of`

In the one-Join reference-reader trace, c10+c12 were accepted atomically,
c72 cited c12 and consumed its one use, and the c72/c3/new-c2 batch atomically
replaced the prior standing. The resulting Reader register holds the new
promotion hash. A second c72 under the exhausted grant was refused with 705.
Evidence: `20261204T050907676128Z`; trace:
`traces/review-plan-binding-001/results.json`.

## What is kernel-enforced, and what remains a Pack/service rule

The v0.1b Reader enforces the six-bit natures, c10's c2 continuation
relationship, atomic acceptance of a valid shared-batch pair, grant authority
for c72 under c12, and the c12 use limit. It does **not** treat the batch id as
a plan hash contract, nor compare the c10 measure with c2 or with a recomputed
MAKE plan. A wrong c10 hash with a shared batch id was accepted by the Reader;
so were separate c10 and c12 rows with mismatched batch ids. The Pack guard in
the experiment rejects both cases. An unregistered c12 actor causes the
Reader to refuse both entries of the shared batch with 403.

The Pack/service must require that the review batch id names the current plan hash,
c10 cites the c2 plan object and repeats its hash, the plan record hash equals
the recomputed MAKE plan, c10/c12 share the verified reviewer, and c12's
holder/scope/actions/use count match the planned ordered Joins. For a plan of
N Joins, `uses=N` can count at most N c72 effects; the Pack still checks each
Join ID, proposal hash, baseline, order, and current state, and verifies that
the new c2 standing matches committed Store history. A new remainder
plan after partial commit needs a new c2/c10/c12 batch. A native grant's
remaining uses do not encode which planned Join may consume them.

## Compared binding choices

- Stable `service:store` plus only an external guard is operationally simple,
  but leaves the review-plan link outside the log.
- A hash-named Store actor makes a changed plan use a new principal and the
  old c12 fails at 705. It creates one principal and recorder delegation per
  plan, while a service guard is still needed to constrain the exact Join set.
- c2→c10 plus an atomic c10/c12 batch and c72 `under` keeps Store identity
  stable and makes the review, grant, and consumed authority visible together.
  It is the strongest candidate so far, but depends on an explicit Pack guard
  for plan-content equality and current-plan selection.

These are study results, not an adopted Genero contract. The integrated
partial-commit continuation is documented in
`plan-bound-promotion-recovery-001.md`; next connect that path to Digest→Join.
Keep Reader and View product design deferred.
