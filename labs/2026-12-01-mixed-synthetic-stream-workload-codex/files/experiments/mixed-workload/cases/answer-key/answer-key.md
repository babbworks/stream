# Hand-worked case: expected answers

Fictional times below are seconds after 2026-01-01 00:00:00 UTC. The query window is `[0,120)` and evaluation is at 120, using the entire supplied prefix ending at 116. Source positions include genesis as position 1. These are manually specified expectations for this scenario, not an approved Bundy method or a general conformance oracle.

| Actor | Begin → end positions | Interval | Duration |
| --- | --- | --- | ---: |
| Human | 4 → 11 | [10,70) | 60 s |
| Agent | 6 → 13 | [40,100) | 60 s |
| Tool | 8 → 10 | [50,60) | 10 s |
| Machine | 12 → none | starts at 80 | open; age 40 s |

For completed intervals only: **run time 130 s**, **actor time 130 s**, **wall coverage 90 s**, **peak concurrency 3**. The machine open span is excluded from those four totals under the draft's candidate rule. The queue's recorded entry at position 2 is withdrawn at position 3: **10 s** elapsed. The resource credit intake at position 14 is 10; the transfer at position 15 is 3, leaving **7 credits** in `book:funds` and **3 credits** in `book:spent`. These credits are fictional units, not currency or real measurements.

The activity assignment and parent fields are text-valued `is` properties describing the scenario, not formal STREAM delegation or an authority grant. The actual reference reader validates the records and `cites` links; it does not validate that the narrative relationship is true. All four fictional actors are roots under the chosen policy.
