# Outside comparison — Naibo & Seiller, "Mathematical proofs as algorithms, formalized proofs as programs" (2026)

**Date:** 2026-12-13. **Introduced by:** the owner, 2026-12-13, with the
instruction to study the whole PDF and engage the standardized
outside-source comparison process. **Source read status:** read in full —
all 21 slides of the deck, via text extraction paged end to end and
deduplicated (the extraction repeats each slide several times). Slides
9–10 present proof-justification examples as images; only their citations
extract, so the examples themselves are recorded as seen-by-citation, not
transcribed. No local copy is committed: the deck is CC BY-NC-ND 4.0, so
this comparison links to HAL and paraphrases, with no quotation beyond
short technical phrases.
**Baselines:** the six-document master overview set (register `README.md`
master-overview baseline section), pinned to main commit `4728683`
(2026-12-13, merge of PR #127), read against the current state that
commit carries: no regular spec adopted, gen-spec-1 a proposal, decision
cards d-094 to d-112, in-rule C, anchor authority closed (d-038, PR
#123), Verb Table v1 affirmed (PR #124), check discipline (PR #125),
adoption gates adopted with scorecard (PR #127), Legal() and sample
discipline evidence (PR #121), and the pure-statement tracker. The Claude
gen-spec-kernel lane and Codex PR #119 lane were running at baseline and
are not touched by this comparison.
**Standing of this file:** research comparison only. Naibo & Seiller are
not authority over STREAM; nothing here is a spec change, a Reader
change, or an adoption. Insights are tagged **confirmed resonance / open
question / amusing comparison only**, with **divergence/break** stated
where the analogy does not carry. An analogy is not a claim. Registration
in the Outside Comparisons Register is not adoption.

**Postures (the owner, 2026-12-12):** this comparison works in Posture A
(compare-as-is against the existing spec) by default. One Posture B
design-change candidate is recorded (DC1, §5) with the guardrail fields:
owner decision required, path/evidence discipline, invariants
preserved/broken, layer, minor-vs-major classification, reversibility,
and the test that would settle it. A candidate is a proposal, never a
disposition. Imported ideas propose; the owner disposes.

---

## 1. What Naibo & Seiller actually say

Source-layer typing first, per the philosophical-ingestion guidance
adopted 2026-12-12 (EXT-WORK-036). This is a conference slide deck in the
philosophy of mathematical practice (8th APMP Meeting, Chapman
University, 13 January 2026; HAL hal-05638932v1, submitted 31 May 2026),
not a peer-reviewed paper and not an empirical study. Its load-bearing
claims are `interpretation` — the authors' proposed analogy — supported
by illustrative examples (Euclidean algorithm, rule of three, a Rocq toy
formalization) and by cited literature (Knuth, Moschovakis, Blass et al.
on algorithm identity, Buzzard, Avigad, Macbeth). No theorem is proved
in the deck. The proof-justification examples on slides 9–10 are
`editorial` in the extraction available here: citations only (Erdős–
Gimbel–Kratsch 1991; Ghys 2017; Ax 1965; Murray–von Neumann 1937), the
quoted justifications themselves being images. Modern standing: the
underlying debate — whether interactive theorem provers (ITPs) should
displace prose proof — is mainstream and live; the Curry–Howard
correspondence the deck invokes is standard; when two algorithms are
"the same" is contested in the very literature the deck cites. The deck
is a framing contribution, and is used here as one.

### 1.1 The thesis: complementarity, not superiority (slide 2)

ITPs let one formalize a prose proof and mechanically check it against
the rules of the assistant's kernel. Against the view that formalized
proofs are simply more reliable, and the speculation that all papers
might one day be written in a proof assistant, the authors argue the two
forms are not in opposition and neither is absolutely superior: they
complement each other, playing different roles in understanding and
serving different epistemic goals. The support offered is an analogy:
mathematical proof is to formalized proof as algorithm is to program.

### 1.2 Algorithms before programs (slides 3–8)

Programs are traditionally implementations of algorithms. An algorithm
is more abstract: not tied to a language, written in semi-natural
language or pseudo-code, a structured finite series of instructions, but
not itself executable. The Euclidean algorithm for gcd (slide 4) does
not say how integers are represented, nor whether division with
remainder is primitive or built from other operations; those details are
fixed only when a programming language and model of computation are
chosen. Implementation then feeds back on algorithm choice (slide 5):
in Python the modulo operation is primitive and the implementation is
three lines; on a binary machine representation modulo must be built up
from sub-steps, Euclidean becomes cumbersome and inefficient, and binary
programs usually rest on Stein's algorithm instead, exploiting parity
testing and bit shifts. Representation decides which operations are
cheap, and therefore which algorithm is the right one to implement.

Algorithms also abstract away from computational cost (slide 6). The
rule of three legitimately treats multiplication as one basic operation;
but a RAM variant with unit-cost multiplication collapses complexity
classes (the deck states P and PSPACE), so cost evaluation only emerges
once a model of computation is fixed. Two conclusions follow (slide 7):
algorithms can be conceived independently of programs — the notion
predates computers and traditionally addressed human executors — and
there is no unique presentation of an algorithm, because which
operations count as basic is a choice. Algorithms convey practical
knowledge to agents, must be understandable by them, and so their
presentation adapts to the agents' background knowledge. Slide 8 makes
this concrete: for a reader who has not learned division, the Euclidean
step E1.3 is decomposed into iterated subtraction (E1.30, E1.300). An
algorithm meant for human communication must be compact; it specifies
the structure of the procedure and leaves representation and primitive
operations aside.

### 1.3 Mathematical proofs as open trees (slides 9–12)

Textbook and article proofs routinely contain terse justifications that
name a strategy rather than spelling out steps (slides 9–10, examples by
citation). The authors hold these are not sketchy or incomplete: they
are full-fledged mathematical proofs. Like algorithms, they omit details
and indicate proof strategies, letting the argument's structure emerge,
remaining compact and communicable, on the assumption that the reader
can fill in the details. Strategy choice and level of detail adapt to
the addressed agents, as with algorithms (slide 11).

Representing a proof as a natural-deduction tree, a mathematical proof
is an "open tree": its leaves are not yet axioms or definitions, other
proofs can be attached there, and the leaves indicate what kind of proof
may attach (induction, a lemma, another theorem). Closing the tree
requires making explicit and fixing the axioms, definitions, and
inference rules allowed — choosing a language and a theory, as choosing
a programming language closes an algorithm into a program. An ITP is
exactly the apparatus that fixes the primitives (slide 12).

### 1.4 Formalized proofs as programs (slide 13)

The correspondence sharpens: an ITP's formal symbolic language admits a
decision procedure for well-formedness and correct rule application, so
a formalized proof can be mechanically checked as a program can be
executed. Symbolic manipulation techniques — tactics — automate part of
proof construction. In Coq/Rocq and Lean the analogy extends further
via Curry–Howard: a formalized proof is a typed lambda-term, literally a
functional program.

### 1.5 The toy example: formalization restates the statement (slides 14–18)

For the sum of the first n natural numbers equalling n(n+1)/2, "by
induction" is a complete mathematical proof — a one-node tree, like a
one-line gcd algorithm naming iteration of modulo (slide 14). A textbook
induction proof expands it (slide 15) yet still leaves passages implicit:
the expression 1 + ... + k is not precisely defined, and why dividing
n(n+1) by 2 yields a natural number is left unjustified. Formalizing in
Rocq forces these open (slide 16): a recursive definition of the finite
sum, which first requires fixing the representation of natural numbers
as an inductive type with zero and successor. Division on naturals
interacts badly with the other operations — dividing then multiplying
back does not always return the starting value — so the formalizer is
led to prove a different statement first, 2 * sum_to n = n * (n+1),
with no division, closable by induction and the linear-arithmetic tactic
precisely because division is absent (slide 17). Recovering the original
statement then needs a separate lemma about natural division and its
supporting results (slide 18). Formalization does not merely transcribe;
it can change which statement is proved first, and the route back to the
original is extra work with its own obligations.

### 1.6 Conclusion: resources, surveyability, and the AI question (slides 19–20)

Formalization forces spelling out the details that allow precise
evaluation of the resources needed to prove a statement, as fixing
representation and primitives allows evaluating a program's cost. But a
formalized proof, like a program, can become so long and intricate that
it is not surveyable by human agents; in practice computers are required
to write, manipulate, and mechanically check it. To make it intelligible
and communicable compactly, details must be set aside while structure
is preserved — which is, again, providing a mathematical proof. The
authors concede some mathematical proofs are themselves long and
specialist-bound (Feit–Thompson; Wiles), and note formalization there
aims not only at verification but at understanding principles and their
relations, yielding a new version of the mathematical proof. They close
with a question: if an automated prover or AI generated a verified
formalized proof of an open conjecture, hundreds of thousands of lines
long, would we be satisfied, or still want the traditional proof? That
is, would we accept a program without knowing which algorithm it
implements?

### 1.7 Minute defects in the source, recorded not corrected

- Slide 5 says Python integers are implicitly represented in decimal
  notation. As a claim about representation this is inaccurate: Python's
  arbitrary-precision integers are not decimal internally, and the
  primitive modulo operator's cost is not constant. The slide's
  structural point — primitive operations differ by language/machine —
  survives; its example wording does not, and is not relied on below.
- Slide 6's collapse claim for unit-cost-multiplication RAMs is stated
  without the model qualifications such results need. Recorded as the
  authors' illustration, not as a result this comparison endorses.
- Slide 15's inductive case is stated for k > 1 where the induction
  needs the step from the base upward; slide 17 names the theorem
  sum_sq although no squares are summed; "reminder" for remainder and
  similar slips occur. None is load-bearing.
- Slides 9–10 examples could not be transcribed from extraction
  (images); only citations are recorded above.


## 2. Glossary and non-identities

Never map by name alone. The nearest STREAM term is named only to state
the non-identity.

| Source term | Work it does in the deck | Nearest STREAM term | Explicit non-identity |
|---|---|---|---|
| algorithm | Abstract method, presentation adapted to agents, primitives unchosen | pure statement / spec prose | A pure statement states a law or rule of the system; an algorithm is a method for solving a problem. Some statements are method-shaped, most are not. |
| program | Executable implementation fixing representation and primitives | kernel implementation; Legal() | Legal() is a decision procedure over acts and board state, not a general program; an implementation also carries encoding, replay, and Reader behaviour no single function names. |
| mathematical proof | Justifies a theorem, omits detail a competent reader fills | spec / decision record | A spec constitutes legality by owner stipulation and adoption; it does not justify a pre-existing truth. See D1. |
| formalized proof | Closed tree checked against fixed axioms and rules | conformance vectors; kernel checks | A vector is a test case with an expected verdict, not a derivation; a check enforces a clause, it does not prove the clause. |
| kernel (ITP) | Small trusted checker core of the assistant | STREAM kernel (128 positions, laws, Legal()) | Homonym. The ITP kernel is trusted because small and surveyable; the STREAM kernel is the object under design and test, with declared and undeclared divergences on record. See D2. |
| open tree leaf | Place where a further proof of an indicated kind attaches | pending item; typed absence; open gate | A STREAM pending item or typed absence must not be filled by reader inference; refusal totality governs what may attach, and by whom, under grant. See D3. |
| closing a tree | Fixing language, theory, primitives | adoption; sealing; board closure | Adoption is an owner act, sealing is a record operation, closure is a board state; none is fixing a logic. Three distinct STREAM notions, none identical to closing. |
| tactics | Symbolic automation of proof construction | Reader views; auto-acceptance grants | A Reader view derives a presentation and changes nothing; an auto-acceptance grant is scoped pre-consent by a party. Neither constructs a proof. |
| representation | Notation for data deciding primitive operations and cost | encoding profile; wire format | Closest genuine neighbour, still not identical: a STREAM encoding also carries authority, stratum, and refusal semantics, not only data notation. |
| resources / cost | What formalization lets one evaluate precisely | fuse cost columns; benchmark | STREAM costs include author steps, wire bytes, state growth, Reader cost, and who pays — operational and human costs, not only proof or compute resources. See D5. |

## 3. Points of genuine contact with STREAM (Posture A)

Each contact is classified structural, verbal, or inversion before
tagging, per protocol. All seven below are structural: the relation
survives deleting both vocabularies.

| # | Contact | STREAM side | Source side |
|---|---|---|---|
| C1 | **Two complementary levels, neither replacing the other.** A compact, human-addressed statement of structure, and a mechanically checked executable form fixing primitives; each does epistemic work the other cannot. | Pure-statement tracker and spec prose beside kernel Legal(), conformance vectors, and implementations. Check discipline (PR #125) already institutionalizes the pair: statement-first checks, every shipped kernel check tracing to a pure statement and decision id, lab probes never shipping, conformance vectors frozen. | Mathematical proof beside formalized proof; algorithm beside program; complementarity thesis (slides 2, 11–13, 19). |
| C2 | **Open leaves must be named before closing.** What is left implicit is legitimate only while its kind and place are indicated; closing forces primitives and stipulations into the open. | Adoption gates and scorecard (PR #127) listing what is open; axes and roles recorded as stipulated rather than derived; F-bit kept stored and checked (d-111) with its revisit condition stated; declared breaks counted rather than smoothed. | Open trees whose leaves indicate what proof may attach; closing fixes axioms, definitions, rules (slide 12). |
| C3 | **Representation decides primitives, and primitives decide the right method.** Same abstract task, different notation, different cheap operations, different best procedure. | Encoding choices: 128-position header geometry, two-byte opener-and-signifier only where shared fold state uniquely selects the target, canonical serialisation and seals, F-bit stored-and-checked at zero byte saving. A law cheap in one encoding can be cumbersome in another, as Euclidean is in binary. | Euclidean vs Stein under decimal-primitive vs binary representation (slides 4–5). |
| C4 | **Formalization can restate the statement.** The executable form may prove or enforce a neighbouring statement first, and the route back to the original is separate work with its own obligations. | Sample purity: v0.1c samples that settled pending items or consumed grants (50 bug candidates, PR #121) forced restated sample rows and a stricter Legal() default; end-state split into history and effect digests; Verb Table uniqueness restated after the c117/c125 collisions. Declared-break discipline is exactly the record of such restatements. | 2 * sum_to n = n * (n+1) proved before, and instead of, the division form; a division lemma needed to return (slides 16–18). |
| C5 | **Surveyability is a layer, not cosmetics.** The mechanically checked form can exceed human survey; a compact structural presentation must be regenerated from it, preserving structure while setting detail aside. | Reader views as derived presentations (contact-history and Reader view set decided as derived views, cards 11–12), pure-statement tracker as the compact story of the laws, decision cards in plain language. Views are computed, never written back, so the surveyable layer cannot silently amend the checked layer. | Formalized proof unsurveyable; intelligibility recovered by providing the mathematical proof (slide 19). |
| C6 | **Presentation adapts to the addressed agent; decomposition is a choice.** Which operations are basic, and how far a step is decomposed, depends on the reader's background. | Pure statements as points and subpoints with standing markers; Verb Table names beside c-coordinates with name never identity without coordinate; naming uniqueness so one name addresses one position for human readers while the coordinate remains the identity. | Iterated-subtraction decomposition for a reader without division; no a priori basic operations (slides 7–8). |
| C7 | **Cost is evaluable only after representation and primitives are fixed.** Abstract-level cost talk without a fixed model is illegitimate. | Benchmark before speed claims (card 8); sequence pricing and benchmark still open in the Codex lane; fuse cost accounting pricing checks, author steps, setup, wire bytes, state growth, Reader cost, latency class, and who pays, with unmeasured costs labelled unmeasured. | Rule of three and unit-cost multiplication; cost emerges at implementation under a fixed model (slide 6). |

Contact is not identity. What makes each row checkable rather than
verbal is named in §6: statement-to-check trace audits (C1, C4),
representation-primitive-cost matrices (C3, C7), and surveyability
probes (C5). C2 and C6 are method resonances already embodied in
existing discipline; they license no new mechanism.

## 4. Sharp divergences — do not force matches

1. **D1 — Direction of authority is inverted.** A proof justifies a
   statement whose truth does not depend on the prover; formalizing it
   checks the justification. A STREAM spec constitutes what counts as a
   legal act, by owner stipulation, decision, and adoption; formalizing
   STREAM checks an implementation against stipulated law, it does not
   prove the law true or well-chosen. The deck therefore cannot settle
   any adoption question, and its complementarity thesis, imported
   carelessly, would disguise stipulations as discoveries. Philosophy
   supplies the distinction; the owner disposes.
2. **D2 — "Kernel" is a homonym, and the trust positions are opposite.**
   The ITP kernel earns trust by being small, fixed, and surveyable —
   the de Bruijn criterion in spirit. The STREAM kernel is the designed
   object itself: 128 positions, phase and authority laws, Legal() with
   declared breaks and, at baseline, undeclared divergences on record
   from the sample-discipline work. STREAM does not yet have a named
   small trusted checker boundary; Legal(), the generator, and the
   frozen vectors are candidates with different trust shapes. Mapping
   kernel to kernel by name would invert the epistemic situation.
3. **D3 — Open leaves must not be filled by the reader.** In the deck,
   omitted detail is legitimate because a competent reader fills it. In
   STREAM, a pending item, a typed absence, or an ungranted authority
   is a recorded state with legal continuations only; a Reader or
   implementer who fills the gap by inference commits exactly the bug
   class PR #121 audited, where a sample settled what it should only
   have read. Refusal totality and in-rule C govern attachment; background
   knowledge does not. The open-tree image is useful only with this
   inversion stated.
4. **D4 — Algorithm identity is unsettled there and here.** The deck
   cites the contested question of when two algorithms are the same.
   STREAM has its own unclosed version: when do two traces, encodings,
   or implementations count as the same STREAM behaviour — same
   verdicts, same end state, same history digest, same effect digest?
   Invariance audit and replay-order probes exist (EXT-WORK-001,
   EXT-WORK-027); the analogy names the question, it does not answer it,
   and equivalence chosen for proofs does not transfer to logs.
5. **D5 — Cost is constitutive in STREAM, abstracted in the deck.**
   Algorithms, on the authors' view, properly abstract away from cost
   until implementation. STREAM design treats wire bytes, author steps,
   and check counts as first-class constraints from the statement level
   — two-byte transmission economy, check-bloat discipline, who pays.
   A statement that is elegant as an algorithm and ruinous per act is a
   bad STREAM law, and no implementation detail later rescues it. The
   cost columns are not the deck's resource evaluation; they are wider
   and earlier.
6. **D6 — No Curry–Howard in STREAM.** Acts are not proofs of
   propositions, grants are not types, boards are not contexts in the
   type-theoretic sense, and no typed lambda-term underlies a log.
   Any proof-as-act phrasing is verbal resemblance only. Likewise the
   deck says nothing about authority, refusal, conservation, identity,
   or multi-party record — the centre of STREAM — and nothing about
   reliability under physical or industrial operation; it must not be
   cited for those.

## 5. Specific insights and questions

### Confirmed resonance

- **R1 — Statement/kernel complementarity is already STREAM discipline,
  now with outside language for it (C1, C5).** Check discipline (PR
  #125) is the institutional form of the deck's thesis: neither the pure
  statement nor the shipped check replaces the other, and unsurveyable
  checked material must be re-presented structurally. This licenses
  citing the deck as framing, never as evidence that any check is
  correct.
- **R2 — Representation-primitive-cost is one triangle, not three
  topics (C3, C7).** Euclidean-vs-Stein is the clean outside instance of
  a STREAM-native fact: encoding choice changes which checks are
  primitive and what an act costs. It supports pricing encodings by
  primitive operations under a fixed model, and refusing cost claims
  made at the abstract level.
- **R3 — Restatement under formalization is normal and must be
  recorded, not hidden (C4).** The division-free theorem is the toy
  form of declared breaks: the executable statement neighbours the
  original, and equivalence back is work. A restatement silently
  presented as the original is the failure mode on both sides.

### Open questions for the owner

- **Q1 — What is STREAM's trusted-checker boundary?** Which artifact
  plays the ITP-kernel role — Legal() alone, Legal() plus frozen
  vectors, the generator, or a future small checker — and what
  surveyability standard must it meet before adoption gates can call
  the kernel checked rather than tested? (D2; EXT-WORK-058.)
- **Q2 — Which pure statements are method-shaped and which are
  law-shaped?** The tracker mixes stipulations, laws, and procedures.
  Would a marker distinguishing them change how checks trace to
  statements, or is the distinction already carried by standing markers?
  Owner framing before any tracker change. (Glossary; no work row until
  framed.)
- **Q3 — Which equivalence defines "the same STREAM"?** Verdicts, end
  state, history digest, effect digest, or some named combination, per
  layer. Extends the existing probe family rather than opening a new
  row. (D4; EXT-WORK-001, EXT-WORK-027 origins extended.)

### Amusing comparison only

- **A1 — Open tree beside child board / kind tree.** Both branch, both
  have leaves where something attaches. Verbal and pictorial only:
  proof leaves are obligations, child boards are initiated action sets
  under authority. Do not build on it.
- **A2 — "By induction" beside a two-byte act.** Both are minimal
  transmissions that work only because the receiver's state — background
  knowledge in one case, shared fold in the other — supplies almost
  everything. Amusing, and already known in STREAM terms; the serious
  form is C6, not this.

### Design-change candidate (Posture B, revisionary)

- **DC1 — Restatement record for statement-to-check pairs.** When an
  executable check, vector set, or kernel clause enforces a restated
  form of a pure statement rather than the statement as written, the
  trace records three things: the original statement, the restated form
  actually checked, and the evidence or obligation connecting them
  (equivalence argument, declared break, or open gap).
  - Proposed change: a restatement field or note convention in the
    statement-to-check trace, wherever check discipline records that
    trace; no kernel, encoding, or Reader change.
  - Fundamental touched: check discipline / statement tracker practice.
  - Layer: semantic, with organizational recording.
  - Change scale: minor.
  - Invariants preserved: statement-first checks, declared-break
    honesty, refusal codes, replay determinism, append-only log,
    views computed never written back. Invariants broken: none
    identified; risk is recording friction per check, priced below.
  - Recurring cost: author steps when a check is shipped or changed
    (setup-side, not per act); no wire bytes, no state growth, no
    Reader cost, no latency. Who pays: the check author, once.
  - Reversibility: the field can be dropped or left blank without
    touching records or checks; set-aside preserves the audit results.
  - Settling test/vector: EXT-WORK-056 audit first — sample existing
    statement-to-check pairs (sample purity, F-bit, naming uniqueness)
    and classify each as same-statement, restated-with-evidence, or
    restated-without-record. The candidate is warranted only if the
    third class actually occurs; a clean audit settles it negatively.
  - Owner decision needed: whether restatement recording becomes part
    of check discipline, through the Decisions log / spec-register
    Backlog gate only. Parked as EXT-WORK-059, gated on EXT-WORK-056;
    nothing adopted.

No other Posture B candidate survives. Importing proof-tree structure,
tactics, or Curry–Howard typing into the kernel would be verbal analogy
dressed as mechanism (D6), and treating spec prose as proof would invert
authority (D1); both are recorded as divergences, not proposals.


## 6. Suggested work — deduplicated, parked

All new rows are parked: recorded, not scheduled, not lost. Scheduling
triage is distinguished from design decision in each row.

1. **EXT-WORK-056 (new, parked, compare_as_is) — Statement-to-check
   restatement audit (C4, R3, DC1).** Sample shipped kernel checks and
   frozen vectors, trace each to its pure statement and decision id, and
   classify same-statement / restated-with-evidence /
   restated-without-record. What would settle it: the classification
   counts; a clean audit is a clean negative for DC1. Prerequisites:
   none beyond baseline `4728683`; does not touch the running kernel
   lane, reads its landed artifacts only. Size S–M.
2. **EXT-WORK-057 (new, parked, compare_as_is) —
   Representation-primitive-cost matrix (C3, C7, R2).** For one named
   law, tabulate across encoding profiles (compact header form,
   two-byte opener-and-signifier under shared fold, verbose body form)
   which operations become primitive, which checks run per act, and
   measured bytes/latency under a fixed model — the Euclidean/Stein
   comparison done in STREAM terms. What would settle it: a matrix with
   measured, not asserted, costs, or a finding that profiles do not
   differ in primitives for the chosen law. Prerequisites: benchmark
   harness direction from card 8; distinct from EXT-WORK-025 (program
   design) and from sequence pricing in the Codex lane, which it must
   not duplicate. Size M.
3. **EXT-WORK-058 (new, parked, compare_as_is) — Trusted-checker
   boundary note (D2, Q1).** State candidate checker boundaries
   (Legal() alone; Legal() plus frozen vectors; generator plus vectors;
   a future small checker), what each trusts, and what surveyability
   each can claim, against the adoption-gate scorecard. What would
   settle it: a note the owner can disposition; no code. Prerequisites:
   owner framing on Q1 is triage for scheduling, the boundary choice
   itself is a design decision. Size S.
4. **EXT-WORK-059 (new, parked, revisionary_candidate/minor) — DC1
   restatement record, gated on EXT-WORK-056.** Implement the recording
   convention only if the audit finds restated-without-record pairs and
   the owner decides for it. Invariants and reversibility as in DC1.
5. **EXT-WORK-001 / EXT-WORK-027 (existing, parked) — equivalence
   question Q3 attaches here.** Origin items extended by this
   comparison; the algorithm-identity framing (D4) is recorded on those
   rows, no duplicate probe row created.
6. **EXT-WORK-017 (existing, parked) — Lean vs scenario trace
   properties.** This comparison's C1/D2 distinction is relevant
   framing for that decision; origin extended, not duplicated. The deck
   does not decide which trace properties merit formalization.

Scope/triage question for the owner, recorded as such and not as a work
row: is Q1 (trusted-checker boundary) a genuinely new decision signal
for the adoption-gate scorecard, or does the scorecard already carry it
under Legal() executable and conformance gates? Parked rows need no
prompt beyond that.

## 7. Paths through the schema (framing)

Per the path-schema proposal, this comparison is a set of paths, not a
verdict. Evidence tags: source inspection (the deck), normative spec
rule and owner decision (STREAM side, at baseline), replay/test
observation (PR #121 evidence as recorded), hypothesis/open question
(everything proposed). Starting conditions: baseline commit given;
source standing derived from the deck itself; STREAM state spec-required
and decision-recorded as cited; all mappings construction choice until
a settling test runs.

| Path | Question + intended capability | Layer | Predicted vs actual | Establishes / does not establish |
|---|---|---|---|---|
| PATH-EXT-027 — statement/check complementarity | Does the algorithm/program distinction sharpen check discipline? Capability: audit statement-to-check traces for restatement. | semantic | Predicted resonance; actual: discipline already embodies it (PR #125), deck adds language and the restatement failure mode. | Establishes framing and DC1 candidate. Does not establish any check correct. |
| PATH-EXT-028 — representation and primitives | Does encoding choice change which STREAM checks are primitive, measurably? Capability: representation-primitive-cost matrix. | encoding_spec, kernel_runtime | Predicted structural contact; actual: unmeasured at baseline, benchmark gate open. | Establishes a testable matrix design. Does not establish any encoding superior. |
| PATH-EXT-029 — trusted checker | What small artifact, if any, is STREAM's ITP-kernel analogue? Capability: boundary note for adoption gates. | kernel_runtime, organizational | Predicted homonym trap; actual: no named boundary at baseline, candidates differ in trust shape. | Establishes the question precisely. Does not settle it; owner decision required. |

Pilot discipline: pursue one path before opening the next; PATH-EXT-027
is sharpest and cheapest (EXT-WORK-056), PATH-EXT-028 depends on
benchmark direction, PATH-EXT-029 on owner framing.

## 8. Minute findings and unprobed areas

- Source defects recorded in §1.7 (Python representation wording,
  unqualified RAM collapse claim, slide slips, image-only examples).
  None is load-bearing; the structural points used above do not depend
  on them. Recorded here and as EXT-OBS-290; no findings-register row
  is added in this pass, to avoid writing a shared register from a
  comparison lane while kernel lanes are running — the observation row
  carries the finding in the register of record for comparisons.
- Unprobed: the authors' wider work (Geometry of Algorithms programme),
  Macbeth on algorithm and abstraction in formal mathematics, and
  Blass–Dershowitz–Gurevich on algorithm identity — all cited by the
  deck, none read for this comparison, none cited from it meanwhile.
  A follow-up read happens only on explicit owner ask (source rule);
  recorded as EXT-OBS-289 scope, no work row.
- Unprobed on the STREAM side: whether any shipped check currently
  restates its statement without record (EXT-WORK-056 not run);
  measured primitive costs per encoding (EXT-WORK-057 not run);
  surveyability of the current Reader/pure-statement layer measured
  with a reader who did not write it (no row; C5 is resonance, not
  evidence).

## Sources

- STREAM baselines: six-document master overview set pinned to main
  `4728683` (2026-12-13); register README and METHOD.md at the same
  commit; check discipline PR #125, adoption gates and scorecard PR
  #127, Legal()/sample evidence PR #121, anchor authority PR #123,
  Verb Table affirmation PR #124, decision cards d-094 to d-112 as
  recorded at baseline. Prior comparisons used for format and
  deduplication: origami (owner's model), domain theory, Ball symmetry
  breaking.
- Naibo, Alberto; Seiller, Thomas. "Mathematical proofs as algorithms,
  formalized proofs as programs." 8th International Meeting of the
  Association for the Philosophy of Mathematical Practice (APMP),
  Chapman University, 13 January 2026. HAL hal-05638932v1, submitted
  31 May 2026. https://hal.science/hal-05638932v1 — read in full, all
  21 slides, 2026-12-13; CC BY-NC-ND 4.0, PDF not committed, paraphrase
  only. Affiliations as stated on slide 1: IHPST, Université Paris 1
  Panthéon-Sorbonne; CNRS LIPN, Université Sorbonne Paris Nord; ANR GoA
  (Geometry of Algorithms).
- Secondary sources named by the deck (Buzzard 2021; Avigad 2019;
  Macbeth 2024; Knuth 1997; Moschovakis 1998; Blass, Dershowitz &
  Gurevich 2009; Harel & Feldman 2012) were not read for this
  comparison and are not cited from it.

*Standing restated: research comparison / inspiration only. Nothing in
this file changes the spec, the kernel, or the Reader, and no analogy
here is a claim about STREAM. DC1 is a proposal for owner disposition.
Registration is not adoption.*

---

## Register-extraction checklist (completed in the same pass)

- [x] Source row added to `sources.csv`: EXT-SRC-027, `read_status`
  `read_in_full` with the slides 9–10 image caveat in notes, baseline
  pinned to main `4728683`, licence CC BY-NC-ND 4.0 recorded, PDF not
  committed.
- [x] Every numbered item (C1–C7, D1–D6, R1–R3, Q1–Q3, A1–A2, DC1,
  §6 items, §8 findings) has an `observations.csv` row
  (EXT-OBS-271 to EXT-OBS-290) or an explicit cross-reference to a
  suggested-work row. R/Q items cross-reference their C/D rows in the
  observation notes rather than duplicating claims.
- [x] Observation one-liners faithful: no row states a stronger claim
  than this document. Resonance is not a STREAM result; analogy is not
  a spec change.
- [x] Tags correct: `confirmed_resonance` / `open_question` /
  `amusing_only` / `divergence_break`, with DC1 as
  `revisionary_candidate` following the domain-theory precedent.
  Layers from the path-schema set.
- [x] Posture fields filled: default `compare_as_is` /
  `change_scale = none`; `revisionary_candidate` only for DC1 /
  EXT-WORK-059, with `fundamental_touched`, `change_scale`, and
  `invariants_at_stake` stated.
- [x] Suggested work deduplicated against `suggested-work.csv`:
  EXT-WORK-001, EXT-WORK-017, and EXT-WORK-027 origins extended instead
  of duplicated; EXT-WORK-025 distinguished from EXT-WORK-057. New rows
  EXT-WORK-056 to EXT-WORK-059 parked; none queued.
- [x] Scope/triage question recorded as such in §6, not as a work row.
- [x] IDs stable and never reused; all `source_ids` /
  `observation_ids` references resolve; CSVs parse with no ragged rows
  (verification recorded in the pull request).
- [x] Philosophical/conceptual material: claims typed by source layer
  (§1), term glossary with non-identities (§2), contacts classified
  structural/verbal/inversion (§3–§5), modern standing checked (§1),
  licence and extraction limits recorded, Posture B candidate carries
  a STREAM-side settling test (EXT-WORK-056).
- [x] This comparison does not change what the baseline says. Nothing
  adopted, no version or state changed, no spec text edited.
