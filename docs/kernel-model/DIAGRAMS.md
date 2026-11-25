# Kernel architecture diagrams

Mermaid source for the kernel designs compared in [`OVERVIEW.md`](OVERVIEW.md).
Diagrams 1–4 compare the iterations; 5–7 show the current design in detail;
8 places them on two axes.

Colour key: blue = fixed code; green = data and logs; yellow, dashed = context
notes; red = gaps and problems; purple = identity and hashes; orange = people.

## 1. Kernel v1: the text descriptor (as built)

```mermaid
flowchart LR
  classDef code fill:#e3ecff,stroke:#2741c4,color:#111
  classDef data fill:#e6f4ea,stroke:#2e7d32,color:#111
  classDef note fill:#fff8dc,stroke:#c9a227,stroke-dasharray:4 3,color:#333
  classDef warn fill:#fde8e8,stroke:#b42318,color:#111
  classDef id fill:#f1e8fb,stroke:#7a3fc2,color:#111

  subgraph SPEC["The kernel = one prose file"]
    DESC["kernel.descriptor<br/>68 lines · 3,688 bytes<br/>10 parts: preamble, grammar, canonical JSON,<br/>primitives, type byte, 64 verbs,<br/>8 bootstrap verbs, seals, core rules"]:::data
    KH["SHA-256 of the file<br/>= kernel identity"]:::id
  end
  DESC --> KH

  subgraph LOGV1["A log"]
    direction TB
    L1["Line 1 (not an entry)<br/>STREAM/1 kernel=sha256:…"]:::id
    G1["1:1 OPEN kind=genesis<br/>log · root · clock · tz"]:::data
    EN["1:2 … entries<br/>time TYPE object canonical-JSON"]:::data
    SL["COMMIT kind=seal<br/>sha256 + chain"]:::data
    L1 --> G1 --> EN --> SL
  end
  KH -->|named on line 1| L1

  subgraph KCR["stream-kernel crate: checks ONE line"]
    direction TB
    K1["grammar + canonical JSON"]:::code
    K2["type byte = phase×64 + block×8 + index<br/>over ZAKO's 64 verbs"]:::code
    K3["8 bootstrap verbs + required keys<br/>CREATE BIND GRANT REVOKE AMEND OPEN COMMIT ACK"]:::code
  end
  subgraph LCR["stream-log crate: checks the SEQUENCE"]
    direction TB
    R1["authority: roots + grants"]:::code
    R2["Register: CREATE · BIND packs · AMEND set"]:::code
    R3["seals + chain verify"]:::code
  end
  EN --> KCR
  EN --> LCR

  N1["Trust model: the reader must already<br/>understand the prose to read anything"]:::note
  N2["Gap: nothing says genesis is first and only once.<br/>A 2nd genesis mid-file replaced the root in testing"]:::warn
  N3["Gap: retries, refusals and hash agility<br/>are not in the kernel text"]:::warn
  N4["'The kernel' is really two things:<br/>a line checker + sequence rules"]:::note
  N1 -.- DESC
  N2 -.- G1
  N3 -.- KCR
  N4 -.- LCR
```

## 2. Iteration 2: a kernel that unfolds itself from a node tree

```mermaid
flowchart TB
  classDef code fill:#e3ecff,stroke:#2741c4,color:#111
  classDef data fill:#e6f4ea,stroke:#2e7d32,color:#111
  classDef note fill:#fff8dc,stroke:#c9a227,stroke-dasharray:4 3,color:#333
  classDef id fill:#f1e8fb,stroke:#7a3fc2,color:#111

  SEED["SEED (fixed forever)<br/>flat-JSON string reader<br/>grammar engine · check engine"]:::code
  subgraph TREE["Kernel nodes, each readable only after its parent"]
    direction TB
    A["alphabet<br/>95 printables + LF"]:::data
    T["tokens"]:::data
    P["primitives<br/>decimal · address · hash"]:::data
    CJ["canonical-json"]:::data
    EG["entry grammar"]:::data
    V["verbs table (64)"]:::data
    TY["type byte"]:::data
    BS["bootstrap (8 verbs)"]:::data
    GN["genesis rule"]:::data
    SE["seals + chain"]:::data
    CR["core rules"]:::data
    A --> T
    T --> P --> CJ --> EG
    T --> V --> TY --> EG
    TY --> BS
    BS --> GN
    BS --> SE
    BS --> CR
  end
  CL["close node<br/>lists every node hash"]:::data
  MR["Merkle root<br/>= kernel identity"]:::id
  SEED -->|reads in order| A
  CR --> CL
  GN --> CL
  SE --> CL
  CL --> MR

  N1["Kernel = fold(extend, Seed, nodes)<br/>each node teaches the reader one more thing"]:::note
  N2["Fixed-point test: the finished kernel<br/>must accept its own nodes as a valid pack"]:::note
  N3["Partial unfolding: a meter needs only<br/>grammar + seals, provable by node hashes"]:::note
  N4["Risk: a dishonest seed. Defence: several<br/>independent seeds must reach the same root"]:::note
  N1 -.- SEED
  N2 -.- CL
  N3 -.- SE
  N4 -.- MR
```

## 3. Iteration 3: unfolding from the zero byte (32 positions)

```mermaid
flowchart LR
  classDef code fill:#e3ecff,stroke:#2741c4,color:#111
  classDef data fill:#e6f4ea,stroke:#2e7d32,color:#111
  classDef note fill:#fff8dc,stroke:#c9a227,stroke-dasharray:4 3,color:#333
  classDef id fill:#f1e8fb,stroke:#7a3fc2,color:#111

  subgraph SD["Seed"]
    direction TB
    S1["head layout (40 bits)"]:::code
    S2["meaning of type bits<br/>phase·2 F M R·2 D x"]:::code
    S3["3 starting fields: id kind text"]:::code
    S4["ordering rule"]:::code
    S5["SHA-256 + small evaluator"]:::code
  end
  subgraph SG0["Segment 0 (data, stored by hash)"]
    direction TB
    Z0["00 OPEN kernel"]:::data
    Z1["04 CREATE field:… (declare fields)"]:::data
    Z2["04 CREATE phase:… · position:… ×32"]:::data
    Z3["04 CREATE rule:…<br/>first type is 00 · 00 only after 02"]:::data
    Z4["04 CREATE spelling:… (optional)"]:::data
    Z5["02 COMMIT seal<br/>count + hash"]:::data
    Z0 --> Z1 --> Z2 --> Z3 --> Z4 --> Z5
  end
  K["K: tables of fields, names,<br/>positions, rules"]:::code
  KID["seal hash = kernel identity"]:::id
  RD["Seed + K = full reader"]:::code
  LG["Logs naming this kernel"]:::data
  SD -->|reads| Z0
  Z5 --> KID
  SG0 -->|builds| K
  K --> RD -->|reads| LG

  N1["Genesis = byte 0x00: every question at its default.<br/>Bootstrap verbs = even bytes 0x00–0x0E"]:::note
  N2["Each bit usable only after the act it depends on:<br/>reverse after forward · phases after clock · world after rules"]:::note
  N3["Genesis hole closed by construction:<br/>0x00 may only follow 0x02"]:::note
  N4["Later split: logic + shape fixed, spelling free.<br/>The 40-bit head became optional"]:::note
  N1 -.- Z0
  N2 -.- S4
  N3 -.- Z3
  N4 -.- S1
```

## 4. Current architecture: seed, segment 0, label packs, logs, the four containers

```mermaid
flowchart TB
  classDef code fill:#e3ecff,stroke:#2741c4,color:#111
  classDef data fill:#e6f4ea,stroke:#2e7d32,color:#111
  classDef note fill:#fff8dc,stroke:#c9a227,stroke-dasharray:4 3,color:#333
  classDef id fill:#f1e8fb,stroke:#7a3fc2,color:#111
  classDef human fill:#fdf0e1,stroke:#b5640f,color:#111

  subgraph PRE["Before the first byte"]
    direction LR
    PH["a held difference"]:::human --> MC["a machine"]:::human --> CH["characters (ASCII)"]:::human --> HS["hash (SHA-256)"]:::human
  end
  AG["People agree on a seed<br/>short text + test vectors, both hashed"]:::human
  HS --> AG

  subgraph SEED["Seed (fixed, named by its hash)"]
    direction TB
    P3["3 primitives: boundary · next · same"]:::code
    TB7["meaning of the 7 position bits + 2 phase bits"]:::code
    FS["fact shape: relation · direction ·<br/>subject · object · kind · measure"]:::code
    ST["4 step rules: in→structure · is→Register ·<br/>may→authority · to→Books"]:::code
    EV["evaluator: equal and not count every first previous"]:::code
    SC["seal check + one plain text spelling"]:::code
  end
  AG --> SEED

  subgraph S0["S0: four empty containers"]
    direction LR
    C1["structure (in)"]:::data
    C2["Register (is)"]:::data
    C3["authority (may)"]:::data
    C4["Books (to)"]:::data
  end
  SEED --> S0

  subgraph SG["Segment 0 = the kernel (logic only)"]
    direction TB
    B0["0x00 boundary"]:::data
    B1["kinds the rules look up<br/>record·admin · conserved · segment·seal · fingerprint·count"]:::data
    B2["rules as expressions over codes"]:::data
    B3["optional spellings (binary, BitPads fork)"]:::data
    B4["0x01 seal: count + fingerprint"]:::data
    B0 --> B1 --> B2 --> B3 --> B4
  end
  S0 -->|fold| B0
  KF["kernel fingerprint<br/>never changes for wording"]:::id
  B4 --> KF

  LP["Label packs (outside the kernel)<br/>English · ZAKO names · local words"]:::data

  subgraph LOG["A log"]
    direction TB
    HD["first line: seed hash + kernel fingerprint"]:::id
    GB["genesis bundle: in (boundary) · is (name, clock, tz) · may (root)"]:::data
    FB["entries = bundles of facts"]:::data
    HD --> GB --> FB
  end
  KF --> HD
  LP -->|BIND, usually first| FB
  FB -->|each fact, by its relation| S0
  VW["Views: questions asked of the four containers<br/>balances · running · gaps · what changed"]:::code
  S0 --> VW

  N1["Kernel = fold(step, S0, segment 0)<br/>Log state = fold(step, S0, log)<br/>the same fold for both"]:::note
  N2["Along containment: in transitive · is inherits ·<br/>may scopes · to rolls up and balances"]:::note
  N3["Names are is-facts applied last.<br/>Identity = address of the creating act"]:::note
  N4["Self-check: kernel re-reads segment 0 under its own rules,<br/>then must judge the conformance logs as EXPECTED"]:::note
  N5["Tested: 74/75 real entries round-trip byte for byte;<br/>Books from flow facts = today's rules"]:::note
  N1 -.- SG
  N2 -.- ST
  N3 -.- LP
  N4 -.- B4
  N5 -.- FB
```

## 5. Current: anatomy of one entry (a tool call ending)

```mermaid
flowchart LR
  classDef code fill:#e3ecff,stroke:#2741c4,color:#111
  classDef data fill:#e6f4ea,stroke:#2e7d32,color:#111
  classDef note fill:#fff8dc,stroke:#c9a227,stroke-dasharray:4 3,color:#333
  classDef id fill:#f1e8fb,stroke:#7a3fc2,color:#111

  E["Entry at address 1:18<br/>ACT ending (agent tool call)"]:::data

  subgraph TY["Type"]
    direction TB
    POS["position 0x60 = 1100000<br/>world · substance · fact · self · in · into<br/>ZAKO label: ACT"]:::code
    PHS["phase: end"]:::code
  end

  subgraph MF["Main fact"]
    direction TB
    M1["relation in · out of"]:::code
    M2["subject: agent:claude-07 (identity)"]:::id
    M3["object: run k83.t1 (identity)"]:::id
  end

  subgraph AF["Attached facts (each its own modality)"]
    direction TB
    A1["to · subject host pool · object task-83<br/>kind xs · measure 24.5"]:::data
    A2["to · subject host pool · object task-83<br/>kind J · measure ~343 (estimate)"]:::data
    A3["may · subject host:build-01 · kind record<br/>(who wrote it)"]:::data
    A4["in · measure ps 6<br/>(position in the recorder's stream)"]:::data
  end

  E --> TY
  E --> MF
  E --> AF

  N1["Role decides encoding:<br/>subject/object = address · kind = code ·<br/>measure = as the kind declares"]:::note
  N2["Flows post to the Books directly:<br/>no special 'implied posting' rule"]:::note
  N3["Same line today: ~160 bytes of JSON.<br/>As facts: ~15 bytes binary"]:::note
  N1 -.- MF
  N2 -.- A1
  N3 -.- E
```

## 6. Current: how the model multiplies from one boundary

```mermaid
flowchart TB
  classDef code fill:#e3ecff,stroke:#2741c4,color:#111
  classDef data fill:#e6f4ea,stroke:#2e7d32,color:#111
  classDef note fill:#fff8dc,stroke:#c9a227,stroke-dasharray:4 3,color:#333
  classDef warn fill:#fde8e8,stroke:#b42318,color:#111

  M["the mark (2)"]:::code
  D["direction: into / out of (2)"]:::code
  A["assertion: is / is not (2)"]:::code
  R["4 relations: in · is · may · to"]:::code
  AC["8 acts (each relation into/out of)"]:::data
  FP["× fact / possible = 16"]:::data
  FW["× frame / world = 32"]:::data
  SS["× sign / substance = 64"]:::data
  SO["× self / other = 128 positions"]:::data
  PZ["× 4 phases"]:::data
  XR["crossings between rows<br/>sensing · realising · recording …"]:::data
  RL["4 roles inside every fact<br/>subject · object · kind · measure"]:::data
  KT["kind trees (repeated is / is not)"]:::data

  M -->|cross| D
  M -->|call| A
  D -->|combine| R
  A -->|combine| R
  R -->|cross| AC
  AC -->|call an act| FP
  FP -->|re-enter the log| FW
  FW -->|call what crosses| SS
  SS -->|call 'same' on subject/object| SO
  SO -->|re-enter time| PZ
  SS -->|cross a context line| XR
  R -->|combine inside a fact| RL
  RL -->|call, repeated| KT

  N1["Forced: mark → relations → acts, and phase"]:::note
  N2["Strong: fact/possible · frame/world · sign/substance · roles"]:::note
  N3["Newest, softest: self / other"]:::warn
  N4["Collapsed, no bit: must/may · authority over authority ·<br/>acts about acts · information about information"]:::note
  N1 -.- AC
  N2 -.- SS
  N3 -.- SO
  N4 -.- PZ
```

## 7. Current: the loading sequence, step by step

```mermaid
sequenceDiagram
  autonumber
  participant P as People
  participant SD as Seed
  participant S0 as Four containers
  participant K0 as Segment 0
  participant LP as Label pack
  participant LG as Log
  participant V as Views

  P->>SD: agree on seed text + test vectors (hashed)
  Note over P,SD: The regress ends here, in human agreement,<br/>as a log's authority ends in its root
  SD->>S0: create structure, Register, authority, Books (all empty)
  Note over S0: S0 = the unmarked state
  SD->>K0: read 0x00 boundary
  K0->>S0: in-fact → structure holds the kernel boundary
  SD->>K0: read operational kinds (by code, no names)
  K0->>S0: is-facts → Register holds kinds the rules need
  SD->>K0: read rules
  K0->>S0: is-facts → Register holds rule expressions
  SD->>K0: read seal 0x01
  SD-->>SD: check count + fingerprint
  Note over SD,K0: Kernel complete. Optional: re-read segment 0<br/>under its own rules (self-check), run conformance logs
  LG->>SD: first line names seed hash + kernel fingerprint
  SD->>LG: read genesis bundle
  LG->>S0: in (log boundary) · is (name, clock, tz) · may (root)
  LP->>LG: BIND a label pack (names become readable)
  loop every later entry
    LG->>SD: entry = type + bundle of facts
    SD-->>SD: check rules (evaluator)
    SD->>S0: each fact to its container by relation
  end
  V->>S0: ask questions: balances, running, gaps
```

## 8. Comparing the iterations

```mermaid
quadrantChart
  title Kernel iterations compared
  x-axis Large trusted seed --> Small trusted seed
  y-axis Fixed vocabulary --> Derived vocabulary
  quadrant-1 Small seed, derived logic
  quadrant-2 Big seed, derived logic
  quadrant-3 Big seed, fixed list
  quadrant-4 Small seed, fixed list
  v1 text descriptor: [0.15, 0.15]
  v2 node tree: [0.45, 0.3]
  v3 zero byte, 32 positions: [0.6, 0.6]
  v4 facts and 128 positions: [0.85, 0.85]
```
