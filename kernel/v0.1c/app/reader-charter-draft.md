# Reader charter: working draft

This is a proposal for review, not an approved standard or a claim that every
Reader capability is implemented. It applies to the v0.1c Reader experiment.

## Commitments to explore

- Begin with the smallest useful experience: identify the local scope, discover
  available logs, open a log, inspect its records and status, and start creation.
  Details and available actions must remain reachable as the interface grows.
- Distinguish recorded facts, kernel verdicts, Reader assessments and later
  interpretations. Preserve underlying identities, coordinates and raw data.
  A refusal, missing input, incomplete assessment and an unknown answer differ.
- Explain where data came from and which log, history and dependencies were
  actually read. A local log count is not a count of all logs everywhere.
- Optional packs are offered for informed selection; merely opening Reader or
  changing its presentation does not bind a pack. Required GENESIS policy is
  a separate, visible bootstrap dependency.
- Prepare consequential changes for inspection, and commit only after an
  explicit user action. An interpretation or readiness finding does not itself
  write a record, grant authority or perform an external effect.
- Switching interface presentation preserves the current log, unsaved inputs,
  selected previews and existing outcomes. It does not itself execute actions
  or alter the selected interpretation. Avoid hiding warnings or leaving an
  active draft inaccessible.
- Support accessible controls, keyboard operation and reduced motion. The
  initiation sequence should distinguish supplied premises, computations and
  results; people may step, pause or skip before reviewing GENESIS.

## Terms and boundaries

A **View** is an interface block, screen or module for reading, actions,
settings or log-specific organizational experience. A **Lens** is a defined
computational or visual analysis of a distinctive dimension of a log's growth,
rhythms, identities or aspects. A screen or filter is not automatically a Lens.
These terms follow the owner's current direction; reconcile older documents.

Separate source decoding, kernel replay, optional interpretation, presentation
and explicit command submission as responsibilities. This does not require
separate processes or choose a deployment architecture. Service effects and
their receipts remain distinct from what the interface shows or submits.

## Current prototype and open questions

The experimental app implements two presentation arrangements, Essence and
Expanded. Both expose the same controls through collapsible modules; switching
opens or closes those modules and does not choose packs or change the log. It
is an initial test of principles, not a complete stage taxonomy. Individual
modules may be opened or closed regardless of the dropdown. The selector is
session-only and resets to Essence on page reload.

Open work includes a stable result model, full dependency and policy resolution,
the scope and proof of d-092, true Reader modules and lifecycle contracts,
historical versus current interpretation, durable stage preferences, richer
View composition and authored Lenses. A future stage may replace or subsume
another module, but must preserve access to its important information and
actions. The owner has not adopted this charter or the interface stage names.
