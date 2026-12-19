# Stream

Stream is the main interface for loading Views and interacting with
bridged services (Free Form, Questions, Logger, Registry). Reader is
the component term for its fold/View layer; Writer is the submission
boundary. Built on the experimental v0.1c Reader foundations lab app. It
uses the v0.1c wire codec and reference kernel. It does not declare a new
standard version or adopt the proposed pack formats.

From the repository root, one command (workspace defaults to
`~/stream-workspace`, created if missing; loopback only):

```sh
python3 -I kernel/v0.1c/app/server.py
# open http://127.0.0.1:8765/  tabs: Free Form / Questions / Logger / Registry
python3 -I kernel/v0.1c/app/server.py ~/making --port 8766
python3 -I kernel/v0.1c/app/server.py --doctor   # workspace/board/provider checks
```

Open the printed local address in a browser. The workspace lists log directories
that are immediate children of the selected directory. Press Ctrl-C to stop the
server. It listens only on loopback; opening the app does not adopt a pack.

The Reader opens as a compact log canvas. Use the nucleus in the upper right
to choose human wording, a combined Unicode/Braille stamp, plain text, header
slots, a Braille coordinate portrait, or two experimental interlaced treatments; use the
adjacent log menu to select or create a log, or explicitly preview a local label pack.
Preview labels are not proven bound to the log; use plain identities to remove them. The search field filters the
actual decoded entries. The small line below it is a read-only characteristic
index, not yet the proposed include/exclude filter. Enter `/genesis`, `/entries`, `/entry 1` or `/verify`
to use the local read-only CLI commands. Select an entry, field or verdict to
inspect decoded details in the side panel. Select an entry and open **Compare entry treatments** to see the same fact
in all seven treatments. The raised and layered forms are proposals; selecting
their header explains the marks and their source bits. The portrait represents the cell
coordinate, not the complete wire entry. Compact lines can omit visible fields;
the side panel retains the full decoded entry, verdict and GENESIS details.
The previous visual experiment is preserved as `earlier-canvas-study.html`.

To use the terminal:

```sh
kernel/v0.1c/cli/stream workspace ~/making
kernel/v0.1c/cli/stream catalog
kernel/v0.1c/cli/stream catalog PK03 --json
kernel/v0.1c/cli/stream --help
```

The catalog distinguishes usable local previews from proposed reference
material and unbuilt profiles. Money and Flow/System entries are independent
references, not inferred mappings. A local label preview and seed word preview
never write to the log. A pack hash in a bind entry does not, by itself, prove
the pack bytes or declarations have been verified.

The app checks the known seed and named policy before showing kernel verdicts.
It marks clock-dependent entries unsupported after an anchor reversal without
changing original verdicts. This assessment is experimental and has targeted
coverage; it has not yet been proven for every possible history. The app is
not yet a full v0.1c implementation: pack-dependent wire defaults, common
pack resolution, account profiles, and other catalog candidates remain open.

## Time anchors

An anchor is prepared and replayed before it can be appended. In the app, open
a log and choose **Propose a time anchor**. In the CLI:

```sh
kernel/v0.1c/cli/stream anchor ~/making/stream-example --time 1796630400
kernel/v0.1c/cli/stream anchor ~/making/stream-example --time 1796630400 --confirm REVIEW_ID
```

The review ID changes when the log or proposal changes. A refused preview is
not appended. Confirmation appends a new sealed segment and keeps the previous
bytes intact. Writers using this command coordinate with an advisory file lock;
other writers must cooperate with that lock. A durable pending record enables
explicit recovery of a matching interrupted append using `stream anchor-recover`
or the app; conflicting bytes or a missing policy require investigation.
Keep backups of logs with unique data.

## Focus-first entry prototype

The **New entry** line above search offers nine labeled focus families: people,
groups, machines, things, places, information, claims, activities, and time
spans. A family is a navigation cue, not a kernel type. This first path records
one newly born generic focus resource, associates it with the open log, and
stores the family, focus label, and commentary as a text value. It does not yet
create distinct person, machine, document, or time-span kinds, and it does not
claim that every family can use every verb or position.

Review constructs a real v0.1c entry and replays the complete log through its
named kernel and policy. Recording is enabled only for an accepted preview, and
the review ID binds confirmation to the exact proposed log bytes. If the log or
text changes between review and confirmation, the entry must be reviewed again.
Appending uses an advisory lock and fsync; concurrent writers must cooperate
with that lock. This prototype does not yet have the anchor writer's durable
pending-append recovery journal, so keep backups of unique logs.

The nine focus families are a first seed set for the planned compatibility
study. They do not replace the separate mapping work for the 128 positions,
their phases, or the 1152 focus-position pairs.
