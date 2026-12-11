# Reader visual study

`reader-study/` contains a fictional v0.1c company log with 33 entries and its
named local policy. The bytes are built by `make_reader_study.py` using the
reference encoder and replayed by the kernel during construction. Entry 8 is
intentionally refused (500); entry 30 reverses the later time anchor and
provides a test of time-sensitive support. These are design fixtures, not
accounts of real people or events.

Entries 9–11 are text-valued `is` notes. “Journal note” is an unbound local
preview label, not a kernel-defined journal type. The experimental Comments
View uses that explicit local label and text value as its criterion. Entries
12–33 extend the scenario with an operator, order, task, machine, inspection,
reported observation, pending and settled movements, a handoff, an in-progress
act, a compound inspection/comment, and the hierarchy workshop machine →
production zone → workshop building. This gives the Reader real links,
locations, comments, verdicts and clock changes to navigate.

The original eight-entry segment remains byte-for-byte intact; entries 9–11
are in a second sealed segment and the company scenario in a third.

To explore the sample log from the repository's working folder:

```sh
kernel/v0.1c/cli/stream serve kernel/v0.1c/examples --port 18878
```

Choose `reader-study` from the log selector. The top-right mark offers several presentations. To show the fictional
names, use the log menu’s **Preview a label pack** and select
`kernel/v0.1c/examples/reader-study/labels.json`. The label pack is an unbound
local preview; choose **Use plain identities** to remove it. Select an entry number, then expand **Compare entry treatments**
in the side panel to compare that same entry across all seven. These are
provisional visual studies; the shape marks are not a v0.1c encoding or a
historical dictionary. Choose **Comments view** in the search-line menu to see
text notes when the local label pack is previewed. Selecting a book, kind or
place opens context: exact references are ranked by that identity's role,
clock-anchor scope is available at the selected entry, and location follows
only explicit `in` facts. These are recorded links, not inferred causal
relations. In the top-right display menu, **Align columns by fact type** sizes
invisible role columns to the longest values in each relation/phase type.
Preview-labeled comments appear below the compact fact line in full, in blue.
Open another workspace with `stream serve` to work with its logs.
The sample workspace is separate from ordinary user logs.

To regenerate the same fixture in a new directory, run
`python3 kernel/v0.1c/examples/make_reader_study.py <new-directory>`.
The generator refuses an existing directory.
