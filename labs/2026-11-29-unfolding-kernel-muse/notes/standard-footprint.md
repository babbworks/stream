# Standard footprint: the unfolding kernel

How this Lab relates to the STREAM standard. Each row names a modular
element of the standard (`design/register/elements.csv`) and the relation
the Lab bears to it — what the Lab *did* to the element, not just that it
is "about" it. Section rows come from the Lab's recorded engages;
element rows are stated here.

## Section rows (from engages)

- **tests** `unfolding-kernel` — Stage C and Stage D run against this
  section's claim that a seed acquires vocabulary.
- **tests** `relations-and-matrix` — the 128 positions are the thing under
  test: can six stored bits recover them?
- **uses** `kernel-identity` — the Lab relies on the kernel's identity
  hash and the section's core rules.
- **uses** `the-books` — Books conservation is checked identical in
  Stage C.

## Element rows

- **tests** `relations-and-matrix-can-the-stored-bits-recover-the-context`
  — the Lab's question, verbatim as a standard question. Answer: not as
  specified; best candidate 6/75.
- **tests** `relations-and-matrix-earn` — "every bit must earn its place".
  Stage C and derive_context v2 are the earning test for F/S/O: the bits
  do not earn their context without the verb table.
- **tests** `unfolding-kernel-finite-closure` — Reader A *is* the finite
  closure; the discriminator shows where it separates from the forest
  reader.
- **tests** `unfolding-kernel-supplied` — "what the reader must be
  given". derive_context v2 names the three inputs: kind table, owner
  boundary, frame anchor.
- **uses** `the-books-book-rules` — the five rules of the Books, checked
  identical across the corpus in Stage C.
- **uses** `kernel-identity-identity` — the kernel identity the Lab's
  runs are sealed under.

## File and Lab rows (from engages)

- **tests** `file:docs/kernel-model/test/corpus.json` — the 75-entry
  corpus the Lab ran.
- **uses** `lab:2026-11-28-mark-boundary-peers8862` — the mark-boundary
  experiment this Lab builds on.
