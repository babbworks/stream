# Cross-actor cited-end audit (BQ-05, BQ-51, BQ-52)

**Status:** source and code-path analysis, not a conformance test and not a
Bundy rule. No Reader/kernel code or fixtures were changed.

## Finding: actor identity is not part of the end's `c` equality

In v0.1b §5.2 the Reader derives `actor = for, else rec`, and derives
`O = owner(s) != actor`. The `c` position value describes the record form,
including relation and F/S/O classifications; it does not encode the actor's
name. Section 5.5 says an end cites a live in-progress begin with the same
`c`. Therefore, same `c` does not imply same actor.

For the same shared subject `s`, let its owner be actor C, distinct from A and
B. If both A and B are root actors, each has `O=1` for `s`; both end/begin
forms can have the same relation, F/S bits and `c`. The round-14 authority
guard lets roots act without a separate grant. The cited begin can therefore
be ended by a different derived actor while preserving the same `c`, subject
to all other record and policy checks. More generally, two authorized
non-owner actors can share `O=1`. Since the subject has one owner, distinct
actors cannot both have `O=0` for it. If one actor is the owner and the other
is not, O differs, `c` differs, and the end is refused with 603.

This conclusion follows from the spec's bit definitions and equality rule;
the repository does not currently have a conformance vector or recorded test
for the cross-actor case. The distinction between “allowed by the written
condition” and “covered by executable evidence” must remain visible.

## Separate gap: does an end have to repeat the begin's subject?

The wording in §5.5 requires the end to cite a live begin with the same `c`;
it does not state that `s`, `o`, or `k` must also match. The round-14 Python
reference code's end path checks that the cited item is live, is an in-progress
begin, and has the same `c` (`reader/python/stream01b/kernel.py:679–683`). The
path then continues to apply the end using the current entry's slots. Unlike
`retire`, whose spec explicitly requires the same position and subject, the
end path contains no apparent slot-equality check for the target. Its later
authority guard checks the current end's subject (`kernel.py:863–877`). No
existing conformance case was found that distinguishes a same-`c` end with a
different subject.

This matters to a lens: the adapter pairs by cites, but then excludes an
interval when begin and end subjects or actors differ. Subject equality is a
reasonable interval interpretation, but the current spec/code evidence does
not establish it as a Reader acceptance requirement. Reader acceptance and
Bundy eligibility must stay separate. A future method must state whether a
same-`c` cited end with altered slots is (a) an interval boundary with a
disposition, (b) an ineligible close while the begin remains open in the lens,
or (c) invalid input under a clarified Reader contract.

## Bundy implications

The current adapter's rule is stricter than the observed Reader gate:

1. resolve the cited begin exactly;
2. require selected `is/activity` eligibility for the begin;
3. require begin/end actor equality and subject equality;
4. attribute the interval to the begin actor;
5. apply actor selection after pairing, on that begin actor.

Step 3 is a Bundy candidate exclusion, not established by `c` matching. If a
different actor closes an interval, begin attribution assigns the full span
to the opener; end attribution assigns it to the closer; shared attribution
needs explicit segment evidence; and same-actor-only semantics exclude it.
Those alternatives change actor-time and actor filtering. The end recorder
is a separate identity again: `for` may make the derived actor differ from
the recorder, with a 706 recording grant required.

## Evidence and next work

- **Spec evidence:** `spec/versions/v0.1b.md` §§5.2, 5.5 and 5.6.1.
- **Implementation evidence:** `reader/python/stream01b/kernel.py:679–683`
  end-target lookup and same-`c` check; `863–887` current-entry authority and
  recorder/actor grant checks.
- **Comparison:** `labs/2026-12-01-bundy-interval-reconstruction-codex/files/experiments/bundy-projection/bundy.py`
  performs additional actor and subject matches before creating a closed
  interval (`100–120`).
- **Test coverage:** `reader/python/tests/` currently has no identified case
  for a different actor or changed subject at a cited end. We did not run or
  add tests in this analysis.

Priority questions: Is same subject required for an `end` in the standard?
If yes, must the Reader refuse mismatch or preserve it as accepted evidence
for a lens to classify? If cross-actor close is valid, what does the actor
filter name: opener, closer, recorder, or another explicit attribution? Keep
these as separate decisions; `c` equality answers none of them by itself.
