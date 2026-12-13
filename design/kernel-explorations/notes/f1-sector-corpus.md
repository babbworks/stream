# F1 sector corpus v0 (driver lane, 2026-12-13)
Proposal corpus, nothing adopted. Each scenario: legal sequence + illegal probes.
Encode A gen-spec initiation-centre, B alpha+annotation. Compare verdicts,
entries, bytes, author steps.

## S1 Manufacturing cell
Root initiate purpose make brackets horizon bounded 30d pace daily.
Spawn machining (serves), inspection (serves), rework (contests defect claim).
Acts: grant operator, reserve stock, begin cut, sample dimension (00),
complete batch, quality hold, promote reported defect to enacted,
suspend machining consuming horizon, resume before expiry, transfer
brackets to assembly book, close inspection, closure offer to rework.
Illegal: act after horizon expiry; resume after consuming expiry;
sample takes reserve; reported defect moves stock without promotion;
child grant exceeds parent; close parent forces child close.

## S2 Research dispatch
Root initiate purpose weekly scan horizon standing-review pace weekly.
Spawn scan A/B parallel causes, review board, publish board.
Acts: grant executor manifest hash, observe sources reported,
contact publish, promote finding, suspend scan holding horizon,
resume, spawn correction replaces prior, close scan, genealogy cite.
Illegal: identical retry counted twice; rival findings merged no supremum;
publish reported as enacted; executor exceeds manifest grant;
suspended-holding charged horizon.

## S3 Money settlement
Root initiate purpose settle invoice horizon bounded pace instant legs.
Spawn escrow child, counterparty boards per party (no outside catch-all).
Acts: place funds escrow, grant release condition, sample balance,
transfer on condition, partial settlement, reversal D=1 linked,
close escrow, books zero check.
Illegal: transfer exceeds escrow; release without condition grant;
foreign member admitted boundary-only variant; own member placed
foreign boundary; double settlement identical retry; negative book.

## Expected discriminators
Centre wins if B annotation accepts expiry/pace/promotion violations A
refuses, or A entries/bytes >=20% lower. Annotation wins if verdicts equal
and B cheaper. Record per-probe, no aggregate hiding.
