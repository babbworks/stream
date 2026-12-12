# Authority integration across candidate initialization routes

## Question and status

The Stage D dependency graphs (A-082) treat authenticated bootstrap authority as an input node. The Genesis root audit (A-055) compares Credential, key ID, domain Ref, and RootId mappings; the initial-authority audit distinguishes bootstrap stewardship from ordinary MAY grants. This crosswalk tests whether any candidate closes the authority path through Genesis, first IS activation, first quantity initialization, ordinary MAY, and a first attributed claim.

Machine-readable review: [`initialization_authority_integration.csv`](../experiments/context_probe/initialization_authority_integration.csv). It preserves four source/candidate identity mappings and all three viable balance routes.

## Integrated finding

None of the root models closes the entire path. Plan 12's Genesis roots are principals and Genesis lowers into a MAY projection; Note 16 supplies trusted steward Credential C0, distinguishes it from domain `Ref`/`principal(Ref)`, and permits designated bootstrap actions. The sources do not define the typed, prefix-effective adapter from C0 to Genesis root(s) and onward to ordinary MAY. This gap affects more than field choice: it determines who can authorize the first IS definitions, whether an initial balance constructor/source is authorized, and how a later claim actor is represented.

G1/G2/G4 can conditionally separate authenticated bootstrap identity from domain principal identity, but need an explicit Genesis/seed authority adapter. G3 aligns the root with ordinary MAY's domain Ref subject, but risks requiring a preexisting principal/credential binding before the Genesis that would establish or authorize it. A preseeded Ref might resolve that cycle, but is an added constructor and trust premise. None is source-selected.

All authority models remain orthogonal to the quantity source. Genesis-balance routes additionally need a typed Unit and root book before Genesis; seed-native balance routes need a canonical state handoff; post-IS issuance needs a named, authorized boundary-source operation. The authentication mapping alone supplies neither a unit nor an issuance law.

## Milestone requirements and evidence boundary

1. **Genesis admission:** verify the authenticated envelope and root membership under a declared single/threshold policy; do not infer authentication from a stored name or Credential value.
2. **First IS proposal/activation:** identify the bootstrap authority predicate, its source (profile/Genesis/MAY), and effective prefix; Note 16's C0 bootstrap action is a candidate input, not the missing Genesis adapter.
3. **Initial quantity:** distinguish constructor trust from domain TO authority; define which principal can install or issue the initial balance and under what typed boundary rule.
4. **Ordinary MAY/protected operation:** define when domain Ref/principal binding exists and whether bootstrap rights are projected, bridged, or retained separately.
5. **First claim:** keep authenticated actor identity separate from subject/kind references and their admissibility; the protected-move transcript does not execute the first `assert_claim`.

The root-model CSV records these dependencies for each of G1–G4. “Conditionally typeable” and “acyclic” are not acceptance: the selected profile still needs canonical bytes, proof evidence, exact authority references, refusal cases, stable addresses, and replay in independent readers.

## Decision and limits

Keep the four identity mappings and three balance routes separate. Do not treat Genesis-to-MAY lowering as a complete identity binding; do not promote G4 merely because it preserves type distinctions; do not assume G3 is circular without naming the pre-Genesis Ref premises. The integrated result is that all current authority routes remain incomplete at Stage D. No owner choice, runtime behavior, or canonical design status changes. CSV width and unique root-model identifiers were parser-checked; no tests were run.
