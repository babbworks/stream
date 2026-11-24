# Interface mock-up

*From the design canvas "STREAM interface mock-up", 2026-11-23. The reasoning behind it is in [analysis 17](../../creation/analysis/17-interface-design.md).*

Two artboards, built on the principle that **every element on screen is a STREAM primitive made visible**. The `.dc.html` files here are their source, in the canvas's component format. They need that canvas's runtime to render, so they are kept here as a record of the design, not as a running page.

## Now · agent operator ([`now-agent-operator.dc.html`](now-agent-operator.dc.html))

What an operator sees while an agent works. The page is fluid and stacks at phone width.

| Area | Built from |
| --- | --- |
| **Running** | Every interval begun and not ended, paired by run. Agent task k42 with its tool call and model call nested underneath, showing type, actor and recorder, elapsed time, use so far, and an End button. |
| **Act** | The 8 of 64 verbs that this operator's grants and profile R allow. Each says whether it is an instant tap or a begin/end toggle. |
| **Live** | A meter's MEASURE samples as a sparkline, with the missing sample shown as a gap, never smoothed over. |
| **Attention** | A refused entry, a capture gap, and an unaccounted remainder. |
| **Books** | A closed task's totals per unit, the unaccounted remainder, how each figure is known, and a provisional price. |
| **Receipts** | Accepted, duplicate (a retry returns its original receipt) and refused. |
| **Header and side menu** | The as-of time with timezone, the clock source, the offline spool, and the seven default screens: Now, Act, Timeline, Books, Things, Attention, This app. |

The figures come from the trial scenario. The "so far" figures on running acts are illustrative.

## The 64 acts ([`the-64-acts.dc.html`](the-64-acts.dc.html))

The universal action palette.

- **The grid.** Eight blocks of eight. Each block has a colour and a glyph shape, so colour is never the only cue. Each verb shows its code, and the eight kernel verbs are marked.

  | Block | Colour | Glyph |
  | --- | --- | --- |
  | System | slate | square |
  | Identity | violet | circle |
  | Structural | grey | bars |
  | Exchange | green | diamond |
  | Work | blue | triangle |
  | Observe | teal | ring |
  | Schedule | amber | hexagon |
  | Learning | rose | plus |

- **The phase decides the control.** An instant is a button, begin starts a toggle, end stops it, and a sample is a live gauge.
- **One byte per act.** ATTEND-begin is `01 110 110` = `0x76`, which a device with one coloured light could show as steady amber.
