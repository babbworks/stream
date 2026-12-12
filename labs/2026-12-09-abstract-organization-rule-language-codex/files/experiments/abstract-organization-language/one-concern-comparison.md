# One concern across sole-owner and partnership seeds

**Standing:** Proposed research by Codex, 2026-12-09. This examines a STREAM record model, not legal status, custody, or control of an actual bank account. It continues `sole-owner-partnership-seed-space.md` and keeps its alternative starting points open.

## Common question

A person or undertaking identifies an account-like concern Q and wants to distinguish (1) whose identity owns its STREAM book, (2) who is permitted to transfer from that book, and (3) what decision procedure should precede a transfer. What is the smallest composition of existing STREAM structures that distinguishes these properties under a sole-owner and a partnership seed?

A concern is not automatically an `in` fact: a book can be a concern by an interpretation or link without containment. Conversely, placing or including an identity in a boundary does not by itself prove who owns it, who may transfer from it, or that a particular governance decision was made. Each desired consequence needs a specific contract and test.

## Candidate constructions, not selected designs

| Seed | Undertaking arrangement | Q and its authority | What remains unresolved |
|---|---|---|---|
| Sole, founder-centered | Root B; no separate undertaking principal required for this probe. | B creates book Q; B is its actor-owner. Give a non-root D a separate right to record on the log and a scoped `may` transfer grant over Q. | Whether Q should also belong to an undertaking boundary; succession and an independent undertaking identity. |
| Sole, distinct undertaking | Root B and separate principal P, optionally paired with a boundary. | Intend a P-controlled Q, with B or D acting for P under specified authority. | Exact valid birth with P as actor, grants for `for`, access, succession, and whether this gives the desired protections. Not tested. |
| Partnership, two roots | B and C are independent GENESIS roots; an optional P or boundary represents the undertaking. | B creates book Q. A root can satisfy target authority even without a Q-specific grant, so B-owned Q is not isolated from root C by ownership alone. | Whether individual control needs other root topology, external policy/enforcement, or a different design. Membership or shared domain does not determine quorum. |
| Partnership, collective principal | P is separate from B and C, possibly root; B and C participate and act through defined authority. | Compare P-controlled shared Q and separate B/C-controlled concerns. | Exact genesis and representation, collective decision formation, enforcement, and whether root B/C/A remain bypass routes. Not tested. |
| Recovery A | A remains a root alongside a chosen arrangement, intended only for emergencies. | Q's intended ordinary controller may be B or P; A is an available recovery route. | As a root, A's actual current powers may exceed the intended emergency-only role; test a real trigger/enforcement/recovery design. Keep this option. |

These rows deliberately leave choices independent where possible. The phrase 'equal partnership' alone does not select unanimity, resource ownership, economic shares, or a specific root topology. Privacy of a record's content is separate from authority to change or transfer it and has not been evaluated here.

## Minimal native-kernel probe

`concern_authority_probe.py` starts from `kernel/v0.1c/vectors/kernel-v0.1c-step3.jsonl#KU01`, reuses its `book:ops` and EUR funding and target grant, and runs **four independently encoded logs** through the native v0.1c kernel. B = `actor:owner`; D = `actor:alice`; C = `actor:auditor`; Q = `book:ops`. B's funding entry creates Q and gives it 500.00 EUR in the internal ledger. D's `record` grant on the log is included in the single-root tests, so the contrast is target authority rather than lack of a log-writing grant. Each case starts fresh; log equality or identity equality across cases is not assumed.

| Case | Selected change | Transfer result | Final Q balance |
|---|---|---|---|
| One root; D has log record permission only | D attempts 40 EUR from Q without Q grant | Refused 705 | 500.00 |
| One root; D has record and Q grant | Q grant limit 50 EUR; D transfers 40 | Accepted | 460.00 |
| One root; D has record and Q grant | Same 50 EUR grant; D attempts 60 | Refused 705 | 500.00 |
| Two independent roots | C, a second root, transfers 40 without Q-specific grant | Accepted | 460.00 |

Each preceding entry and the resulting balance is checked; the transfer's cell is c=14 (enacted, record-class source, other-owned subject, committed, `to`, into), instant phase. The vectors use root `actor:owner` and root `actor:auditor`; the stored O bit tracks actor versus source owner and does not itself enforce authority. Recorded run `20261209T230507973887Z` passed.

### What follows, and what does not

1. **A single-root arrangement can represent scoped authority for a non-root** on this internal book: log-write permission alone is insufficient; a target grant within the tested limit allows transfer; over-limit is refused. This demonstrates the kernel's existing authority machinery rather than a new permission model.
2. **Ownership is not an exclusion boundary against another root in this test.** The second root's transfer passed without a target-specific grant. This matters for B-private concerns in a two-root partnership and for a retained recovery root. It does not mean all private concerns must share one log or that separate root systems are impossible.
3. **This is not a test of governance equality or the collective principal design.** No votes, partnership membership, unanimity rule, P-controlled book, or enforcement of a constitution appear in these logs. No general claim about every action or every scope follows.
4. **No actual privacy, external bank authorization, signature verification, or legal ownership is tested.** These are synthetic identities and internal ledger entries.

## The next discriminating compositions

- Verify whether an `in` fact connecting Q or a related object to a boundary changes only membership or also any actual target authority; compare otherwise identical prefixes and avoid assuming inheritance.
- Try a P-owned Q created with an authorized `for` record. Record the exact proof of actor/recorder, ownership, and grants; first determine whether current wire and native kernel support the proposed construction.
- Compare B/C as ordinary principals under P versus B/C as roots, while keeping the intended shared and private concerns constant. Specify what constitutes a valid shared decision before testing how it is enforced.
- Compare a retained recovery root A to alternatives; state actual permissions, what limits are enforced, and what is merely an operational promise.

These experiments serve BL44–BL47. They preserve options and investigate existing mechanisms before proposing additions. The math, seed distinctions, pattern catalog, and prior 128/512/768 analysis remain active research, not replaced by this test.
