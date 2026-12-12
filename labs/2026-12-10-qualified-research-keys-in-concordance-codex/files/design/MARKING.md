# Marking guide

How to give a part of the standard a stable id, cite one, and check them. The concordance (`design/registers/stream-concordance`) is built from these marks, so anything not marked cannot be found by it. Applies to current work: v0.1c and later spec pages, the glossary, kernel code, vectors, registers and new lab notes. Historical documents (`docs/`, `research-archive/`) are indexed later, per document.

Status: written 2026-12-08 (BL38). The scanner is `design/tools/concordance.py` (v2); it finds nothing by matching words.

## 1. What gets an id

Anything someone may need to cite, change or test on its own: a rule, a table row (a flag, an extra, a refusal code, a link kind), a definition, a decision, a backlog item, a code symbol that implements a rule, a vector. A section heading alone is not enough: sections get renumbered.

## 2. Id forms

| Where | Form | Example |
|---|---|---|
| Glossary | `term-<name>` | `term-cell` |
| Spec page | `<version>-<name>`, version without dots | `v01c-context-scope`, `v01c-extra-step` |
| Design prose | the section's existing element ids | `replay-test` |
| Decisions, proposals | `d-NNN`, `p-NNN` | `d-063` |
| Register rows | the sheet's id column | `BL38`, `OA04` |
| Vectors | the vector id | `W02` |

Lower case, digits and hyphens. Never rename or reuse an id: the website links to them. A replaced element keeps its id and is marked replaced, with the id of what replaces it.

## 3. Marking

**Markdown** (spec, glossary, design prose): the line after the paragraph, table or list it marks. Marks inside `labs/` do not define anything: a lab keeps copies, and the living copy outside the lab is the definition.

```
**Context scope (d-063).** A line may name only a context written in the current segment.
{: #v01c-context-scope data-kind="rule" data-name="Context scope" data-from="d-063"}
```

`data-kind` is one of: `term`, `rule`, `row`, `format`, `law`, `logic`, `math`, `question`. `data-from` lists the ids it depends on, separated by commas or spaces; in design prose a bare name means an element of the same section. A table row that needs its own id gets a one-row table or a following line `{: #id …}` naming the row in `data-name`.

**Code**: a comment on the line before the function or constant that implements it.

```python
# implements: v01c-extra-step d-057
```

**Vectors**: a `covers` list in the vector's JSON: `"covers": ["v01c-move-record", "d-070"]`.

**Registers**: the id in the sheet's id column; mentions of other items go in a Refs column as ids separated by spaces, not in prose.

**Decisions**: the `target` column names the element: `spec:v0.1c#v01c-context-scope`.

## 4. Citing

- In Markdown, link the id: `[context scope](../spec/versions/v0.1c.md#v01c-context-scope)`. Rendered pages keep the id as an HTML anchor, so the same link works on the website.
- In lab notes, `@v01c-context-scope` is enough; the publishing step turns it into a link.
- In code comments and registers, the bare id.

Write the id every time; never rely on a word or phrase to identify something.

## 5. Checking

```sh
python3 design/tools/concordance.py where <id>    # definition (file and lines) and every reference
python3 design/tools/concordance.py impact <id>   # everything that depends on it; read before changing it
python3 design/tools/concordance.py new <id>      # is the id free, and the number it will get
python3 design/tools/concordance.py check         # errors: a dependency, implements, covers or decision target that names nothing; an id defined twice
python3 design/tools/concordance.py build         # rewrites design/registers/stream-concordance and the number ledger
```

`check` runs with the repository checks in `AGENTS.md`. Every register row and vector also has a **qualified id**, unique by its home: `<workbook>:<sheet>:<id>` for a row (sheet in lower case with dashes, as `stream-init-ledger:operation-ledger:B01`) and `<vector file>:<id>` for a vector (as `wire-v0.1c:W01`). Short ids shared before d-088 (listed in `design/register/concordance-ambiguous.txt`: B01, W01 …) stay as they are, since ids are public link targets; `where B01` lists their qualified ids, and citing a shared id bare is a warning. Give new rows ids no other sheet uses: a new shared short id is an error (d-088).

Research workbooks or individual sheets listed in
`design/registers/concordance-scopes.json` use their row labels as **local
keys**, not new global short ids. Other sheets retain their ordinary IDs. The concordance
indexes each as its full workbook-and-sheet-qualified id; a bare key still
identifies any existing global element with that short id. This preserves the
research workbook's existing local labels and does not add them to the d-088
duplicate baseline. Duplicates within one qualified sheet and duplicate global
short ids remain errors. Fully qualified identities are required when citing
these research rows. A workbook listed in the scope file must exist: an absent
workbook or sheet is an error, not a silently omitted research source.
In a scoped `Traces` sheet with a `Step` column, repeated trace IDs name one
trace with distinct positive-integer steps. The first row defines the qualified
trace and later rows are recorded as `trace-step` locations. Repeating the same
step for a trace is an error.
