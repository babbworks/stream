# Outer Mach Run lifecycle and the c98/c99 candidate

## Question

Can the proposed c98 START / c99 FINISH pair represent the native Mach Run
itself, or does that confuse the Run's approval and handback lifecycle with
the provider execution interval inside it?

## Source basis

- MAKE `f670eb4`: `docs/regional-routing.md`,
  `assembly/regional_route.py`, and `assembly/handback.py`.
- Mach current local `main` `c8f1e90`: `lib/mach_runs.py` and
  `lib/mach_exec.py`.
- Stream's open 128-position proposal:
  `labs/2026-11-30-primitives-verbs-lineage-muse/artifacts/verb-table-0-127.html`.

This is source inspection, not a live run, event capture, or adopted mapping.
The prior child-process note cites Mach `ea804d6`; that revision is not the
current local checkout. Its specific `agent.process.*` event claims remain
historical evidence from that inspected revision, not a claim about current
Mach `main`.

## Native lifecycle observed in source

Mach has six run statuses: `queued`, `running`, `waiting-approval`, `done`,
`failed`, and `cancelled`. A run may be queued without execution, wait at a
before-run gate, become cancelled while queued or waiting, and fail before a
provider invocation (for example, when the tool is unavailable). For a
prompt run, `continue_prompt_run` sets status to `running` before checking
tool availability and invoking the provider. `exec_ai` writes separate
`agent_start` and `agent_end` timestamps around the provider call. Completion
may be followed by another approval gate before the native Run reaches `done`.

MAKE's `assembly route start` creates the Mach Run and stops at its native
before-run approval. Its later `approval` command re-reads the exact native
Run and requires `status=running`, the recorded before-run approval, and
matching route, executor, machine, work folder, and brief. That read is a
current authorization check, not a durable transition event. MAKE's handback
collapses `queued` to `dispatched`, both `running` and `waiting-approval` to
`running`, `done` to `awaiting-confirmation`, and `failed`/`cancelled` to
`failed`.

## Fit against c98/c99

The proposed positions remain exactly:

- c98 START: `world · substance · fact · self · is · into`
- c99 FINISH: `world · substance · fact · self · is · out of`

They differ only on D. Their earning prose describes the actual beginning and
ending of work. This can describe a factual provider execution interval if
the subject is that invocation and an authenticated owner/actor mapping earns
O=self. It does not automatically describe the full native Run record:

1. `queued` and `waiting-approval` are not factual starts of work.
2. A pre-invocation failure or cancellation has no c98 beginning to pair
   with c99.
3. Native `running` is written before tool availability is checked, so that
   status alone does not prove provider work began.
4. `agent_start`/`agent_end` bracket the provider call, while the Run may
   remain waiting for a later outward/apply gate after that call. The
   execution interval and Run lifecycle are different scopes.
5. `done`, `failed`, and `cancelled` are distinct outcomes. c99 may assert
   that an actual execution ended, but cannot compress those outcomes into
   business success or accepted evidence.
6. The current source does not establish the Stream owner/recorder identity
   needed to prove O=self for a c98/c99 Run record.

## Conclusion

Keep the native Run lifecycle unpositioned for now. c98/c99 remain plausible
for a specific observed execution interval, but the status field alone is
not enough evidence to emit them, and the owner mapping remains open. Keep
Run identity, provider invocation identity, child-process identity, Digest
receipt, and Digest review as separate subjects. A later typed contract may
reuse c98/c99 for both a Run and an invocation only if each subject separately
earns all six facets and carries its own reliable start/end evidence.

This distinction follows the table's nature bits: a convenient shared name
such as “run started” cannot excuse an O or subject mismatch, and D remains
the into/out-of axis rather than a success/failure code. Phase remains
separate from all six coordinates.

## Next

Extend the source-grounded workflow signature review with this split: Run
permission and current gate observation, provider invocation start/end,
terminal outcome, returned artifact, Digest receipt, and Digest review. Mark
each boundary as positioned, unpositioned, or merely service evidence. Do not
design the Reader or View interface until those compositions are reconciled.
