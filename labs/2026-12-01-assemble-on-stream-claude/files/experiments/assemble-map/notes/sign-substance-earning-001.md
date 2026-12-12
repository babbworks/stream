# Sign/substance contrast on Run and return

## Question

What calculable distinction does S (sign/substance) make between the actual
work performed and the record that a returned artifact arrived?

## Candidate positions

- c96 ACT: `world · substance · fact · self · in · into`; the published
  proposal describes the work itself acting in the world.
- c64 CAPTURE: `world · sign · fact · self · in · into`; the published
  proposal describes an arrival from the world being captured into the
  record's boundary.

They share F/M/O/R/D and differ only on S. The coordinate contrast is exact;
both names and earning rules remain proposals.

## Source-grounded scenarios

MAKE `assembly route receive` verifies a frozen Dispatch and returned file
hashes before copying returned bytes. It does not reconcile the return to a
provider invocation identity. Mach current source stores `agent_start` and
`agent_end` around the provider call, while the Run may fail before the call
or remain open at a later approval gate. This gives three distinct cases:

1. A provider call starts and returns failure or unusable bytes. A candidate
   c96 work fact may exist; no verified c64 arrival is established.
2. MAKE receives a hash-valid artifact but has no validated process-to-byte
   attribution. c64 may record the verified arrival; c96 remains unknown,
   rather than being inferred from the receipt.
3. Both the work and return are evidenced. The service must correlate distinct
   Run/invocation and artifact subjects through the Dispatch and content hash.
   Their coordinates do not create that binding.

The synthetic case model passed in run `20261204T061213284396Z`; its output is
`traces/sign-substance-earning-001.json`. The trace is a contract thought
experiment, not a live integration or implementation of the 128 table.

## Result and open conditions

The S bit has a concrete candidate consequence: attempted work and a verified
return can vary independently. A receipt cannot stand for the work itself,
and the work itself does not prove that acceptable bytes arrived. This is
consistent with the existing Digest-attribution finding that byte integrity
does not prove which child process produced a return.

Do not adopt c96 for an Assemble Run yet. Its O=self owner mapping is
unresolved, and current source does not provide the full process-to-artifact
correlation. The next contract pass must keep work execution, returned bytes,
Digest receipt, and Digest review as separate subjects and bind them with
explicit service evidence.
