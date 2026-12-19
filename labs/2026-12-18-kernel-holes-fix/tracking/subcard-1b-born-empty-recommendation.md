# Sub-card 1B — Born-empty grant: DECIDED 2026-12-18 (allow), applied staged EMPTY-01

Date: 2026-12-18. Follows card 1A decision (boundary pin + forbid
syntactic join, PIN-01, applied staged). Morgen tapped allow 2026-12-18; applied staged, see lab README born-empty section.

## Question plainly
Should Stream mint a grant that authorises nothing — empty actions
and/or uses=0 — as a recorded bottom of the permission order?
Today: empty actions refuses 704, uses=0 refuses 710 at creation
(spec §5.2, F6). Revocation/exhaustion can reach nothing, but
"granted nothing, on the record" cannot be said, attenuation to
nothing must be spelled revoke (conflating never-authorised with
authority withdrawn), and meet of disjoint scopes has no bottom
to land on.

## Recommendation
**Allow minting a born-empty grant that authorises nothing, as the
bottom of the permission order** — paired with 1A: pin made the
order sound, a bottom makes it complete at the low end. Conditions:
every act under an empty grant refuses 702 (absence never wildcard
re-proved by attack tests over all action kinds); empty grant is
narrower than every grant under the pinned comparison; meet of
disjoint scopes may land on it only where spec says so, otherwise
meet still refuses; declared break (704/710 mint verdicts change);
second implementation + vectors updated; Phase 2/3 rerun.

Weakest point: symmetry is not a requirement, no named surface yet
demands minting one, and every new mintable shape is attack surface
(empty-as-wildcard is the bug class HOLE-01/02 closed). Parking is
cheap: 1A stands without 1B, question returns when delegation
attenuation or meet-landing is first built, as a small declared
break rather than a retrofit.

## Exact clickable options (one tap)
1. `Allow minting a born-empty grant that authorises nothing, as the bottom of the permission order`
2. `Keep refusing empty grants: nothing is represented only by absence or revocation`
3. `Allow a grant to become empty but never be born empty`
4. `Park the born-empty grant question and move to the next card`

Option 3 is not recommended: two kinds of empty with different
provenance rules for every implementation to keep straight.
