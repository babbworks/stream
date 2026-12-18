# Adversarial issue hunt — STREAM, Dec 16

Read-only hunt against main `db10091`, draft PR #138 (`bc627eb`), and the bulk branch context. Nothing adopted, no PR/push. **Confirmed** = observed in a lab/PR. **Likely** = same pattern, not yet probed — treat as a probe to run, not a finding.

## The pattern
Every confirmed hole is one of three shapes: (1) authority assumed instead of checked, (2) absence treated as permission/wildcard, (3) unmodelled counted near agreement. Assume more of each until probed.

## Ranked issues

### 1. Authority assumed, not checked — CONFIRMED, high
Evidence: FND-157 (PR #138) — PR137 model accepts child initiation without grant, grant creation by a stranger, act without grant, acceptance without an offer, offer by a stranger, omitted grant scope, force-close with any nonempty reason.
Likely siblings: suspend/resume by stranger, promote by stranger, transfer/place without grant, amend widening via omitted fields, revoke by non-granter, anchor delegation by non-holder.
Probe: stranger-matrix — every act × {owner, grantee, stranger, revoked grantee, expired grantee}; expect refusal except owner/grantee-in-scope.
Fix: guard per act tracing to statement/decision; each hole a frozen counterexample; no act defaults to allowed.

### 2. Absence-as-wildcard beyond scope — CONFIRMED in scope, LIKELY elsewhere, high
Evidence: FND-158 — A07 `None` scope = wildcard; fail-closed fix breaks frozen C02/C03 legacy standing grants (71/74). Restatement audit: same shape was the 1/24 restated-without-record.
Likely siblings: omitted validity = forever, omitted uses = unlimited, omitted counterparty/kind/boundary in ordinary grants, omitted horizon = standing, omitted reason = any reason (confirmed in force-close), omitted owner in O derivation (d-113 says refuse — verify implemented).
Probe: omission sweep — delete each optional field one at a time from a legal log; verdict must refuse or declare explicitly open, never silently widen.
Fix: fail-closed defaults everywhere; explicit-open is a value, absence is refusal; declared-break rows for legacy vectors.

### 3. Revoke/expiry races — LIKELY, high
Evidence: d-112 says revocation kills pending consent, completed stand; PR121 ordinary grants behaved so in one shape. Unprobed: revoke between offer and accept, revoke between pending and settlement under C, expiry mid-suspend, grant uses consumed by refused act, double-spend of one-use grant across boards, amend-after-revoke resurrection (d-096 forbids).
Probe: interleaving matrix revoke/expire/amend × offer/accept/pending/settle/close; check no completed act undone, no pending act completes on dead authority.
Fix: authority checked at settlement/acceptance time, not only creation; uses consumed once per accepted act only.

### 4. Replay / retry / duplicate — LIKELY, high
Evidence: card 13 distinguishes co-caused vs identical retry vs rival; F1 S2 double-count probe was unmodelled in PR132 (retry/rival among 6 unmodelled probes). Content-addressed birth ids are beta-two proposal, not kernel.
Likely: identical entry replayed after seal, retry with new recorder/time counted twice, rival merges silently picking winner, replay across board path prefix.
Probe: duplicate every entry in S1–S3 at each position; digest must equal single-run or refuse typed.
Fix: idempotency key / identical-retry rule in kernel, rival = no-supremum gap, never silent winner.

### 5. Clock / anchor abuse — PARTLY CONFIRMED shape, medium-high
Evidence: card 10 — low-privilege recorder could jump clock (measured max single jump 16,383s; alice/bob expiry refusal 705). Anchor grant delegable root-default (PR123), but delegation scope/rate/max-jump enforcement unprobed; clock shrank in 2 entries (monotonicity PR114); anchor reversal → unsupported marking is Reader-side.
Likely: delegated anchor exceeding rate/max-jump accepted, anchor on wrong board, backdated anchor resurrecting expired grant, suspend-holding vs consuming confusion charging wrong party.
Probe: anchor attacks — stranger anchor, over-rate, over-jump, backward, cross-board, post-reversal acts.
Fix: anchor acts checked like grants (scope/rate/jump/validity); kernel clock monotone or typed refusal; unsupported never silently enacted.

### 6. Stratum crossing — LIKELY, medium-high
Evidence: F-bit stored+checked kept (d-111) because derived/dropped accepts src-stripped reported grant as enacted. PR132: two stratum probes refused for a different reason than intended (reported fact without source) — right verdict, wrong clause hides missing check.
Likely: reported grant + enacted act citing it, projected reserve blocking enacted spend, promotion without source/authority, sample 00 citing pending marking settled (50 v0.1c bug candidates, PR121), F flip outside sealed segment (unmeasured, PR114).
Probe: cross-stratum matrix enacted/reported/projected × grant/reserve/act/promote/sample; assert refusal code/clause, not just verdict.
Fix: stratum clause refuses fresh acts too, not only continuations; promotion is the only crossing, with authority.

### 7. Closure with pending books — LIKELY, medium
Evidence: PR137 pending gaps recorded not absorbed in its probes; but authority holes (issue 1) mean closure path itself is under-guarded. Unprobed: close with live reserves/grants/children, force-close child with standing grants, offer expiry, accept after horizon expiry, close-then-act via child board, suspended board force-closed losing holding charge.
Probe: closure matrix pending {reserve, grant, child, consent request} × {offer+accept, carry-out, force}; books settle/transfer/typed-gap, never vanish; digest accounts every unit.
Fix: closure guard enumerates pending state; typed gaps in end-state/2 effect digest.

### 8. Unmodelled counted near agreement — CONFIRMED process risk, medium
Evidence: PR132 — 20/44/15 entries unmodelled per scenario, digests equal only dropping openings; PR104 — 40 not-modelled entries, refusal corpus 26; Legal() clause core shared with prototype, so PR128 pass is not independent evidence.
Likely: future labs reporting pass rates over modelled subset only; centre/annotation equality by construction.
Probe/fix: every report states modelled/total and verdicts only over modelled; independent implementation for clause core before adoption gate; unmodelled = open, never agreement.

### 9. Trace gaps — CONFIRMED, medium
Evidence: restatement audit — 27/52 ported vectors empty `covers`; judgement sample 24 pairs, not census. DC1 parked by Morgen, so no restatement record — trace discipline is the only guard.
Likely: new checks/vectors landing without statement trace (check discipline PR125 requires it; enforcement is review, not tooling).
Fix: CI-style check — vector without covers, check without statement+decision id fails lab check; backfill 27 traces in bulk.

### 10. Mapping/name-only validation — CONFIRMED limit, medium
Evidence: PR138 README — coordinate names agree with Verb Table v1, but that proves neither roles, phase, authority, nor transition legality. Balance/genealogy/rival unmappable (FND-156).
Likely: other mappings validated by name/coordinate only; phase pairings one-by-one done for 37/48 coordinates (PR121), 11 remain.
Fix: mapping validation = roles+phase+authority+continuation probes per mapped act; finish remaining coordinates.

### 11. Scope/compatibility debt — CONFIRMED, medium
Evidence: FND-158 — legacy standing grants omit scope; compatibility unresolved. Case-folding/d-039 renumbering open; names must not be case-sensitive (standing rule) — unprobed in prototype.
Probe: old-log replay under new rules with loss report; case-variant names/ids.
Fix: migration declared-break table, never silent reinterpretation.

### 12. Shared-core / single-implementation risk — CONFIRMED, medium
Evidence: PR128 clause core shared with Legal() lab; PR137 independent model still had 7 holes — independence helps, one model is never proof.
Fix: second implementation from statements only (not code) for adoption gate; differential fuzzing between models on generated logs.

## Suggested order
1. Stranger-matrix + omission sweep (issues 1–2) inside PR138 continuation.
2. Revoke/replay interleavings (3–4).
3. Anchor + stratum clause-asserting probes (5–6).
4. Closure-pending matrix (7).
5. Process fixes: modelled/total reporting, trace CI, mapping depth (8–10) — bulk, cheap.
6. Compatibility + second implementation before any adoption claim (11–12).

Bottom line: yes, likely more issues — same three shapes. None blocks lab work; all block adoption until probed.
