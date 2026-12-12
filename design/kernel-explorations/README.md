# Kernel Explorations Register

Owner- and agent-posed structural questions about the Stream kernel that are
not yet a lab, not yet a spec decision, and not an imported-material
comparison. Created by owner decision 2026-12-12, mirroring the discipline of
the [Outside Comparisons Register](../outside-comparisons/README.md) and
adapted to questions that originate inside the project.

This register is research guidance, never normative. Registration is not
adoption, a question is not a direction, and an option row is not a design.
Nothing here changes the spec, the kernel, or a version. Promotion happens
only through the owner gate: a question that starts being tested becomes a
lab; an option that bears on the spec enters the spec-register Backlog or
the Decisions log (`spec/decisions/`) only by owner decision.

## Why this register exists

Imported material has a home (Outside Comparisons), investigations have a
home (labs), and dispositions have a home (Decisions log, Backlog). A
structural kernel question posed in conversation — "what other treatment
could be applied at the 128 stage?", "what if there were two logs?" — had
none, and lived only in chat and journals where later agents cannot find it.
This register is that home: questions recorded with their options, invariants
and settling tests, parked honestly until the owner queues, decides, or sets
them aside.

## Baseline the seed questions assume

Recorded so future readers do not have to reconstruct it, and stated at the
standing it actually has:

- A position is a 7-bit coordinate `c = 64F + 32S + 16M + 8O + 2R + D`
  (frame/world, sign/substance, fact/possible, self/other, relation
  in/is/may/to at two bits, direction), giving the 128 positions.
- Phase sits outside `c`: 128 positions × 4 phases = 512 fact-forms.
- The 768 number is the count of lawful ordered continuation pairs under
  the continuation rule — the adjacency structure of the 128, equivalently
  the monoid-image comparisons — not a count of verbs.
- Derivation direction set by the owner 2026-12-03: laws are primary, the
  128 is derived from them, the table is a cache of generated positions, and
  the encoding `c` is the naming of generated positions, not their
  definition. Where a question proposes changing a treatment, it must say
  whether it preserves that direction.

## Files

| File | What it holds |
|---|---|
| `questions.csv` | One row per question (`KEX-QNNN`): title, who posed it and when, layer, standing, invariants at stake, settling test, related register/decision/lab references |
| `options.csv` | One row per candidate answer or treatment (`KEX-ONNN`): the option, its posture, change scale, reversibility, and what would settle it |
| `question-template.md` | Template for writing a question up in prose when a CSV row is not enough |
| `notes/` | Dated prose design notes writing questions up in readable form; the CSV rows remain the register record |

Cite rows by bare id (`KEX-Q001`). Do not prefix them with `@` or write them
as Markdown anchor links: concordance treats those forms as explicit
references to marked elements, and register rows are not marked elements
(see `design/MARKING.md`). The same rule as the Outside Comparisons
Register.

## Schemas

`questions.csv` columns: `question_id, title, question, posed_by,
posed_date, layer, standing, invariants_at_stake, settling_test,
related_refs, next_step, notes`.

Standing values: `open` (posed, not yet triaged), `parked` (recorded, not
scheduled, not lost — the default after triage), `active` (owner has queued
work on it), `decided` (owner disposition recorded; link it in
`related_refs`), `set_aside` (considered and not pursued; not the same as
rejected forever).

`options.csv` columns: `option_id, question_id, option, description,
posture, fundamental_touched, change_scale, reversibility, invariants,
settling_test, standing, notes`.

Posture values follow the two postures: `compare_as_is` (assessed against
the spec and fundamentals as they stand) and `revisionary_candidate`
(proposes adjusting the spec or a fundamental, minor or major). A
revisionary option must state the fundamental touched, invariants preserved
or broken, change scale, reversibility, and the test, vector, probe or
scenario that would settle it. An option without a settling test is
inspiration, and is recorded as such.

## Guidance: logging a kernel question

1. **Log the question first, in the poser's terms.** Record who posed it and
   when, and the question as asked before paraphrasing it into register
   language. Owner questions and agent questions are both welcome; the
   `posed_by` column keeps them distinct, and neither is a direction until
   the owner makes it one.
2. **Name the layer.** Combinatorial/mathematical, semantic,
   encoding/spec, kernel/runtime, profile/Reader, or organisational.
   A question that spans layers says so; most standing inflation starts as
   layer confusion.
3. **State invariants at stake before options.** What must any answer
   preserve — append-only log, replay determinism, derived F/S/O checked
   against stored bits, laws-primary derivation, view discipline — and what
   it is allowed to break, named explicitly.
4. **Options are candidates, not a shortlist.** Record the status quo as an
   option too, so "keep what we have" competes on the same terms. Each
   option gets posture, change scale, reversibility and a settling test, or
   is marked inspiration-only.
5. **Derivation and traceability requirements.** Any proposed treatment of
   the 128, the moves, or the table must state its generators and relations,
   how every extension traces back to base positions or entries, and how
   the trace is checked mechanically (vector, probe, replay). An extension
   that cannot be traced is a new stipulation and must be named as one.
6. **Analogy discipline.** Where a question borrows vocabulary from outside
   material (Petri nets, origami, philosophy), the Outside Comparisons
   rules apply unchanged: structural contact may be recorded, verbal
   resemblance is amusing-only, and the imported source is cited by its
   EXT row, not re-argued here.
7. **Boundaries.** Imported source → Outside Comparisons Register, with a
   cross-reference from here. Work that runs → a lab, linked from the
   question row, standing `active`. Disposition → Decisions log or Backlog
   through the owner gate, standing `decided` with the link recorded.
   This register never holds the decision itself.
8. **No standing inflation.** A question row does not make its subject
   "under consideration" for spec purposes, an option row does not make a
   design "proposed" in the Decisions sense, and counts of rows are not
   evidence of anything. Write standing plainly in every summary.

## Seed questions

- `KEX-Q001` — alternative treatments or monoids at the 128 stage giving
  legitimate, derivable, traceable extensions of the base.
- `KEX-Q002` — rethink the verb table, or posit two or more logs: a verb
  log capturing action, authority and belonging, plus process log(s) meeting
  Petri-net/manufacturing demands (Stream-IRL, industrial and manufacturing
  assistance first).

Both posed by the owner 2026-12-12, both `parked` on creation: recorded with
options and settling tests, not queued, not decided. Prose write-up:
[Beyond the Verb Table: Extensions of the 128 and the Two-Log
Question](notes/2026-12-12-beyond-the-verb-table.md) (2026-12-12).
