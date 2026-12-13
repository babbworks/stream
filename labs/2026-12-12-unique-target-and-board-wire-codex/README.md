# Unique target and board wire

## Question

Which deterministic target rules make a two-byte move unambiguous, how do board paths price, and how do declared legality breaks affect wire costs?

## What was done

Compared three target rules, priced an explicit structural board-path envelope, and challenged legality classification against wire and recorder costs. The saved experiment provides assumptions, counterexamples and byte-by-byte arithmetic. Its toy encoder and decoder round-trip path depths 1–4; recorded runs test the arithmetic, not the STREAM kernel. The latest run reflects FND-113, which landed while this study was under way. The first run is preserved as an earlier state.

## What was learned

Most-recent-open can point at an unrelated item; sole-legal needs complete shared legality; declared focus needs authenticated shared ordering and invalidation. All need an explicit fallback. Current gen-spec-1 does not define a board-path wire grammar, so the experiment's encoding is a candidate, not a spec. Under its assumptions four depths cost 12/15/18/21 bytes with time and a short recorder, without shared setup or transport costs. The 3,192-candidate classification does not establish wire-format agreement or cost equivalence. Nothing adopted.
