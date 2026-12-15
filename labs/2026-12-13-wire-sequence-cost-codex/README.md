# Wire sequence cost

## Question

How do shared workload sequences price under explicit citation, board paths and focused target selection?

## What was done

Replayed all five generated v0.1c workload presets at four assumed board depths. Built three concrete framed transports of the same source entries: structural path addressing, declared-focus rebinding, and a sole-pending proxy with explicit fallback. Decoded their frames, restored every original byte and replayed the original conformance digest. The actual script and complete output are retained under `files/` and `evidence/`; recorded runs show development and the final result. Tests do not assert gen-spec conformance.

## What was learned

In mixed workload, 51 of 97 settlements had one outstanding pending item and 46 had multiple; focus was consumed each time and required 97 rebinds. The proxy is not full Legal() eligibility. Depth and framing dominate component-level two-byte savings. INITIATE, suspend/resume and PROMOTE lack paired traces in this workload, so their sequence-length and byte differences are unmeasured. The saved report contains the exact costs, caveats and factual handoff to the generator lane. Nothing adopted.
