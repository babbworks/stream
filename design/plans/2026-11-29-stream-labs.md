# Stream Labs Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Dated, authored lab folders that hold only what a lab changed and produced, with recorded evidence, index references, and publication that freezes them.

**Architecture:** A standard-library Python tool, `design/tools/record.py`, backed by small modules in `design/tools/recordlib/`. Git does the hard parts: a lab's base is a tree object, its working folder is a detached worktree, and its patch comes from a temporary index. Registers are CSV files; status is an append-only list.

**Tech Stack:** Python 3.11 standard library, Git, `unittest`.

**Spec:** [`design/specs/2026-11-29-labs-and-releases-design.md`](../specs/2026-11-29-labs-and-releases-design.md). Read it with this plan.

**Scope:** spec section 14, phases 0 to 2. The website (phase 3) and releases (phase 4) get their own plans; see the end.

## Execution

Chosen by `peers8862` on 2026-11-29: **one agent builds this, tasks in order**
(superpowers:executing-plans). A separate reviewer checks the whole branch
before it is merged. Where the header above recommends otherwise, this applies.

- Start from current `main`, in one worktree (on deb: `~/work/stream--na-0-lab-tooling`,
  branch `feat/labs-record`). Commit after each task. Open one pull request at
  the end and leave merging to the owner.
- Say in the pull request, or an early draft of it, that the build has started,
  so no second agent begins.
- Task 1, steps 4 and 5, need a babb-home worktree of its own. To build the site
  on deb without installing anything, set `BUNDLE_PATH` to an existing
  `vendor/bundle` (at planning time,
  `~/work/babb-home--na-0-nav-logo/vendor/bundle`). Do not edit other agents'
  worktrees.
- Task 8 needs the authors from the owner. If they have not been given, finish
  Tasks 1 to 7, open the pull request and ask.
- Other work is being added to `docs/`. If the inventory test fails after
  bringing in `main`, regenerate `design/inventory.json`.

## Global Constraints

- Python 3.11 standard library only. No network access in the tool or tests.
- Commands never commit, push, or fetch. "On main" means reachable from the local `origin/main` ref.
- Lab id: `YYYY-MM-DD-<short-title>-<author>`, lowercase, hyphen-joined. An id never changes once published.
- Authors are those listed in `design/register/authors.csv`.
- Lab `kind` is `changes` or `in-place`. `base.commit` is always 40 characters and on main.
- Engagement `how`: `tests`, `changes`, `demonstrates`, `uses`.
- Statuses: `open`, `accepted`, `rejected`, `deferred`, `withdrawn`, `superseded`. `rejected` requires `learned`; `accepted` and `rejected` require `--by peers8862`.
- Symbolic links are refused wherever the tool reads or writes lab content.
- Published lab folder limit: 5 MB.
- Working folders: `$STREAM_LAB_WORK` (default `~/work`) `/stream-lab--<id>`. Build output: `$STREAM_CACHE` (default `~/.cache`) `/stream-lab/<id>`.
- Tool entry: `record.main(argv: list[str]) -> int`; global option `--repo PATH` (default: the checkout holding the tool). Exit `0` done, `1` refused or checks failed, `2` bad usage. Refusals print to stderr.
- Do not change section text, labels, versions or states. Only the owner changes them.
- After adding or changing tracked files outside `design/`, regenerate the inventory: `BABB_HOME=<babb-home checkout> python3 design/tools/stream-inventory.py . --write design/inventory.json`.
- Full check, run before every commit, naming the test modules that exist by then (all of them at the end):
  `python3 -B -m unittest design.tests.test_design design.tests.test_inventory design.tests.test_elements design.tests.test_labs design.tests.test_working design.tests.test_engage design.tests.test_evidence design.tests.test_status design.tests.test_publish`

## Review Focus

1. `files/` edited by hand, then `lab save`: refused, nothing overwritten (Task 3).
2. Changed files with spaces or non-ASCII names: save, patch and publish carry them (Tasks 3 and 7).
3. A test command that does not exist: recorded as a run with exit 127, no traceback (Task 5).
4. A published lab edited and its `published.json` rewritten: check fails against main (Task 7).
5. No `origin/main`, or a base not present locally: clear refusal, no folder created (Task 2).

## Files

| Path | Responsibility |
|---|---|
| `design/tools/record.py` | Argument parsing and dispatch |
| `design/tools/recordlib/repo.py` | Git access, safe paths, hashing, `Refused` |
| `design/tools/recordlib/registers.py` | CSV reading and writing, authors, tools |
| `design/tools/recordlib/elements.py` | Element index from prose marks |
| `design/tools/recordlib/labs.py` | Lab ids, folder, `lab.json` |
| `design/tools/recordlib/working.py` | Base tree, working folder, changes |
| `design/tools/recordlib/engage.py` | References to indexes |
| `design/tools/recordlib/evidence.py` | Runs, notes, attachments |
| `design/tools/recordlib/status.py` | Status list and generated tables |
| `design/tools/recordlib/publish.py` | Checks and freezing |
| `design/tests/support.py` | Temporary repository fixture |

---

### Task 1: Element index and explicit question ids

**Files:** Create `recordlib/__init__.py`, `recordlib/repo.py`, `recordlib/registers.py`, `recordlib/elements.py`, `record.py`, `design/register/{index.csv,elements.csv,authors.csv}`, `design/tests/{support.py,test_elements.py}`. Modify the 15 files in `design/stream/`.

**Interfaces — produces:**
- `repo.Refused(Exception)`; `repo.Repo(root: Path)` with `git(*args) -> str`, `commit(ref: str) -> str`, `on_main(sha: str) -> bool`, `file_at(sha: str, path: str) -> bytes | None`; `repo.inside(root: Path, relative: str) -> Path` (raises `Refused` on any symbolic link or escape); `repo.sha256(data: bytes) -> str`.
- `registers.read(path) -> list[dict]`, `registers.write(path, columns: list[str], rows: list[dict]) -> None`.
- `elements.collect(repo) -> list[dict]` with keys `id, section, kind, name`; id is `<section>-<local>`; order is section order from `design/stream.json`, then file order.
- CLI: `record.py elements build`, `record.py elements check` (1 when `elements.csv` is stale).
- `support.RepoCase`: temp upstream plus clone holding `design/stream.json` (one section `alpha`), `design/stream/alpha.md`, `design/register/authors.csv`, `spec/kernel.descriptor`, `crates/a/lib.rs`; `self.run_tool(*args) -> tuple[int, str]`; `self.write(path, text)`; `self.commit_upstream(message)`.

- [ ] **Step 1: Write the failing tests** in `test_elements.py`, using this fixture text for `alpha.md`:

```markdown
---
---
Plain.
{: .plain}

### Ground

A log.
{: #log data-kind="definition" data-name="Log"}

### Open questions

#### Is it enough?
{: #is-it-enough data-state="open" data-from="log"}
```

```python
def test_marked_pieces_and_questions_get_section_prefixed_ids(self):
    self.assertEqual([(e["id"], e["kind"], e["name"]) for e in elements.collect(self.repo)],
                     [("alpha-log", "definition", "Log"), ("alpha-is-it-enough", "question", "Is it enough?")])

def test_a_question_without_an_explicit_id_is_refused(self):
    self.write("design/stream/alpha.md", ALPHA.replace("#is-it-enough ", ""))
    with self.assertRaisesRegex(Refused, "Is it enough"):
        elements.collect(self.repo)

def test_duplicate_ids_are_refused(self):  # second `{: #log data-kind=...}` -> Refused matching "alpha-log"

def test_check_reports_a_stale_index(self):
    self.assertEqual(self.run_tool("elements", "build")[0], 0)
    self.assertEqual(self.run_tool("elements", "check")[0], 0)
    self.write("design/stream/alpha.md", ALPHA.replace('"Log"', '"Journal"'))
    self.assertEqual(self.run_tool("elements", "check")[0], 1)

class RealIndexTests(unittest.TestCase):
    def test_the_stream_index_is_complete_and_current(self):
        found = elements.collect(Repo(ROOT))
        self.assertEqual(len(found), 150)
        self.assertEqual(sum(e["kind"] == "question" for e in found), 46)
        self.assertEqual(found, registers.read(ROOT / "design/register/elements.csv"))
```

- [ ] **Step 2:** Run the module; expect import errors.
- [ ] **Step 3:** Implement the modules. Marks are an attribute line (`{: ...}`) under a block carrying `data-kind`, or under a `####` heading inside `### Open questions`.
- [ ] **Step 4:** Add the 46 question ids. Take them from the website's built `logic.json` (do not re-derive slugs): in babb-home run `bundle exec jekyll build --config _config.yml,_config.preview.yml`, save `_preview/standards/stream/logic.json` as `before.json`, then change each question's `{: data-state=` line to `{: #<id without "<section>-"> data-state=`.
- [ ] **Step 5:** Verify the site reads the same elements. In a babb-home worktree run `scripts/babb-home sync stream <stream worktree> --preview`, rebuild the preview, and compare:
  `python3 -c 'import json,sys; k=lambda p:[(e["id"],e["kind"],e["name"],e["from"]) for e in json.load(open(p))["elements"]]; sys.exit(k("before.json")!=k("_preview/standards/stream/logic.json"))'`
  Expected: exit 0. Discard the preview copies (`git checkout -- _data _design assets standards`).
- [ ] **Step 6:** `record.py elements build`; write `design/register/index.csv` with columns `id,file,sheet_name,title,description,owner,source,generated_by,updated,rows`; `authors.csv` with columns `id,shown` and rows `peers8862,` (empty means no name shown), `claude,Claude`, `muse,Muse`.
- [ ] **Step 7:** Full check passes. Commit `feat(register): element index with explicit question ids`.

After this merges, the website's copies are stale until someone runs `scripts/babb-home sync stream` in babb-home and merges the result. That merge deploys; ask the owner.

---

### Task 2: Create a lab

**Files:** Create `recordlib/labs.py`, `design/tests/test_labs.py`. Modify `record.py`, `design/tools/stream-inventory.py`, `design/tests/test_inventory.py`.

**Interfaces — produces:**
- `labs.Lab` dataclass: `id, folder: Path, data: dict` (the `lab.json` of spec section 8, plus `paths` when in-place).
- `labs.create(repo, title: str, question: str, author: str, base: str | None, date: str, in_place: list[str]) -> Lab`; `labs.load(repo, lab_id) -> Lab`; `labs.all_labs(repo) -> list[Lab]`; `labs.save(lab) -> None`.
- CLI: `lab new <title> --question Q --author A [--base REF] [--date YYYY-MM-DD] [--in-place PATH]...`. `REF` is a commit or a published lab id (lab ids are resolved in Task 3). Default: `origin/main`.

- [ ] **Step 1: Failing tests**

```python
def test_new_creates_the_whole_folder(self):
    code, out = self.run_tool("lab", "new", "Move a Mark", "--question", "Can it move?", "--author", "claude", "--date", "2026-11-30")
    self.assertEqual(code, 0, out)
    lab = self.clone / "labs/2026-11-30-move-a-mark-claude"
    for name in ("AGENTS.md", "CLAUDE.md", "README.md", "lab.json", "files/.gitkeep", "artifacts/.gitkeep", "evidence/.gitkeep", "notes/.gitkeep"):
        self.assertTrue((lab / name).is_file(), name)
    data = json.loads((lab / "lab.json").read_text())
    self.assertEqual(data["base"], {"commit": self.head(), "from": None})
    self.assertEqual((data["kind"], data["removed"], data["engages"]), ("changes", [], []))
    guide = (lab / "AGENTS.md").read_text()
    for text in ("Question: Can it move?", "lab save 2026-11-30-move-a-mark-claude", "Do not mark a lab accepted or rejected"):
        self.assertIn(text, guide)
    self.assertEqual((lab / "CLAUDE.md").read_text(), "@AGENTS.md\n")

def test_unknown_author_is_refused_and_nothing_is_created(self)      # code 1, "labs" absent
def test_the_same_id_twice_is_refused_and_the_first_is_untouched(self)
def test_a_base_not_on_main_is_refused(self)                          # local-only commit -> "not on origin/main"
def test_without_origin_main_the_refusal_says_so(self)                # remove the remote ref -> code 1, no folder
def test_in_place_lab_records_paths_and_has_no_files_folder(self)     # --in-place crates/ ; missing path at base is refused
```

and in `test_inventory.py`:

```python
def test_labs_and_releases_are_left_to_their_own_indexes(self):
    # tracked labs/x/README.md and releases/r/intro.md are not listed
```

- [ ] **Step 2:** Run; expect failures.
- [ ] **Step 3:** Implement. `AGENTS.md` is the template in spec section 7, verbatim, with `<lab-id>`, `<question>`, `<base>` and `<path>` filled. The README template has headings `Question`, `What was done`, `What was learned`. The inventory tool excludes `design/`, `labs/` and `releases/`; remove its now-unused `labs/` half of the `deferred-labs` test (`docs/labs/` stays).
- [ ] **Step 4:** Regenerate the inventory; full check passes.
- [ ] **Step 5:** Commit `feat(labs): create a lab folder with agent guidance`.

---

### Task 3: Open and save a working folder

**Files:** Create `recordlib/working.py`, `design/tests/test_working.py`. Modify `record.py`, `recordlib/labs.py`.

**Interfaces — consumes** `labs.load`, `Repo`. **Produces:**
- `working.base_tree(repo, lab) -> str`: tree id of the base commit with any parent labs' changes applied, oldest first.
- `working.Change(path: str, status: str, sha256: str, base_sha256: str, executable: bool)`; `status` is `new`, `changed` or `removed`; hashes are `""` when absent.
- `working.lab_changes(repo, lab) -> list[Change]` read from `files/` and `removed`.
- `working.open_lab(repo, lab) -> Path`; `working.save_lab(repo, lab) -> list[Change]`; `working.state_hash(changes) -> str` (SHA-256 of sorted `path\0status\0sha256\n` lines).
- CLI: `lab open <id>`, `lab save <id>`.

- [ ] **Step 1: Failing tests**

```python
def test_open_gives_the_base_with_the_labs_files(self)
def test_save_keeps_only_what_differs(self):
    work = self.open()
    (work / "crates/a/lib.rs").write_text("changed\n")
    (work / "docs/new note é.md").parent.mkdir(exist_ok=True); (work / "docs/new note é.md").write_text("new\n")
    (work / "spec/kernel.descriptor").unlink()
    self.save()
    self.assertEqual(self.lab_files(), ["crates/a/lib.rs", "docs/new note é.md"])
    self.assertEqual(self.lab_json()["removed"], ["spec/kernel.descriptor"])
def test_reverting_a_file_removes_it_from_the_lab(self)
def test_ignored_files_are_not_captured(self)
def test_a_symbolic_link_is_refused_and_files_are_unchanged(self)
def test_changes_under_labs_or_releases_are_refused(self)
def test_save_refuses_when_files_were_edited_directly(self):
    self.open(); self.save()
    (self.lab / "files/crates/a/lib.rs").parent.mkdir(parents=True, exist_ok=True)
    (self.lab / "files/crates/a/lib.rs").write_text("hand edit\n")
    code, out = self.run_tool("lab", "save", self.lab_id)
    self.assertEqual(code, 1); self.assertIn("outside the working folder", out)
    self.assertEqual((self.lab / "files/crates/a/lib.rs").read_text(), "hand edit\n")
def test_open_again_is_harmless_when_captured_and_refused_when_not(self)
def test_a_lab_based_on_a_published_lab_starts_from_its_files(self):  # write parent's published.json by hand
def test_a_base_lab_that_is_not_published_is_refused(self)
```

- [ ] **Step 2:** Run; expect failures.
- [ ] **Step 3:** Implement. Build trees with a temporary `GIT_INDEX_FILE` (`read-tree`, `hash-object -w`, `update-index`, `write-tree`). Working changes are `git diff --name-status --no-renames -z <base tree>` plus `ls-files --others --exclude-standard -z`. After `open` and `save`, store the state hash in the worktree's Git directory as `lab-state`; `save` refuses when the lab's current state differs from it.
- [ ] **Step 4:** Full check passes. Commit `feat(labs): open a working folder and capture changes`.

---

### Task 4: Engagement and the tool register

**Files:** Create `recordlib/engage.py`, `design/tests/test_engage.py`, `design/register/tools.csv`. Modify `record.py`, `recordlib/working.py`, `design/register/index.csv`.

**Interfaces — produces:**
- `engage.resolve(repo, lab, ref: str) -> None` raising `Refused` for unknown references (table in spec section 9).
- `engage.add(repo, lab, ref: str, how: str) -> None`; `engage.find(repo, words: str) -> list[tuple[str, str]]` (reference, title).
- `engage.suggestions(repo, changes) -> list[str]`: `section:<id>` whose `sources` name a changed file or a folder containing it.
- `lab.json` entries: `{"ref", "how"}`; automatic ones also carry `"auto": true`.
- `tools.csv` columns: `id,title,kind,path,from_lab,author,date,status`.
- CLI: `lab engage <id> <ref> --how H`, `lab find <words...>`.

- [ ] **Step 1: Failing tests**

```python
def test_each_reference_kind_resolves(self)          # element, section, file (base and lab-only), tool, lab, release
def test_unknown_references_are_refused_and_not_stored(self)
def test_adding_the_same_reference_twice_stores_it_once(self)
def test_save_records_changed_files_automatically(self):
    self.change("crates/a/lib.rs"); self.save()
    self.assertIn({"ref": "file:crates/a/lib.rs", "how": "changes", "auto": True}, self.lab_json()["engages"])
    self.revert("crates/a/lib.rs"); self.save()
    self.assertEqual(self.lab_json()["engages"], [])
def test_save_suggests_sections_without_adding_them(self)   # output contains "section:alpha"
def test_find_matches_names_ids_and_titles_case_insensitively(self)
```

- [ ] **Step 2:** Run; expect failures. **Step 3:** Implement. **Step 4:** Full check passes.
- [ ] **Step 5:** Commit `feat(labs): reference the indexes a lab engaged`.

---

### Task 5: Evidence

**Files:** Create `recordlib/evidence.py`, `design/tests/test_evidence.py`. Modify `record.py`.

**Interfaces — consumes** `working.save_lab`, `working.state_hash`. **Produces:**
- `evidence.run(repo, lab, command: list[str], by: str) -> dict`, appended to `evidence/runs.jsonl` with keys `id, time, by, command, base, state, exit, seconds, stdout, stderr, redactions, changed_files`; `stdout` and `stderr` are `{"file", "sha256"}`.
- `evidence.redact(data: bytes, places: list[tuple[str, str]]) -> tuple[bytes, int]`, longest path first.
- `evidence.runs(lab) -> list[dict]`; `evidence.note(lab, text, by)` (writes `evidence/notes.jsonl`, or `notes/<time>.md` when published); `evidence.attach(lab, source: Path, kind: str)`.
- CLI: `lab test <id> --by A -- <command...>` (exit status of the tool is `0` when the run was recorded, whatever the command returned), `lab note <id> "..." --by A`, `lab attach <id> <path> --as artifact|evidence`.

- [ ] **Step 1: Failing tests**

```python
def test_a_run_records_command_exit_output_and_state(self)
def test_a_failing_run_is_recorded(self):                    # exit 3 -> runs()[-1]["exit"] == 3, tool code 0
def test_a_missing_command_is_recorded_as_exit_127(self)
def test_machine_paths_are_replaced_and_counted(self):
    run = self.test_command([sys.executable, "-c", "import os; print(os.getcwd()); print(os.path.expanduser('~'))"])
    self.assertEqual(self.output(run), b"<work>\n~\n"); self.assertEqual(run["redactions"], 2)
def test_binary_output_is_kept_byte_for_byte(self)           # b"\xff\x00" written to stdout
def test_runs_are_only_appended(self)
def test_a_run_that_changes_lab_files_is_flagged(self)
def test_build_output_goes_to_the_cache(self)                # command prints CARGO_TARGET_DIR
def test_attach_refuses_links_and_existing_names(self)
```

- [ ] **Step 2:** Run; expect failures.
- [ ] **Step 3:** Implement. `run` saves first, runs in the working folder with `CARGO_TARGET_DIR` set, uses bytes throughout, and compares the state hash before and after (saving again afterwards).
- [ ] **Step 4:** Full check passes. Commit `feat(labs): record test runs as evidence`.

---

### Task 6: Status and generated tables

**Files:** Create `recordlib/status.py`, `design/tests/test_status.py`, `labs/{index.csv,labs.csv,engagements.csv,status.csv}`. Modify `record.py`, `recordlib/labs.py`.

**Interfaces — produces:**
- `status.append(repo, lab_id, status, by, date, learned="") -> None`; `status.latest(repo) -> dict[str, dict]`; `status.build(repo) -> dict[str, str]` (file name to CSV text).
- `status.csv`: `date,lab,status,by,learned`. `labs.csv`: `id,title,question,author,created,kind,base,status,learned,published,engagements`. `engagements.csv`: `lab,ref,how`.
- `lab new` appends an `open` row.
- CLI: `lab status <id> <status> --by A [--learned T] [--date D]`, `lab index`.

- [ ] **Step 1: Failing tests**

```python
def test_a_later_row_revises_the_status_and_keeps_the_earlier_one(self)
def test_rejected_needs_what_was_learned(self)
def test_only_the_owner_accepts_or_rejects(self):            # --by claude rejected -> code 1; --by peers8862 -> 0
def test_an_author_may_withdraw_their_own_lab_but_not_anothers(self)
def test_index_lists_latest_status_and_engagements(self)
def test_index_is_the_same_when_run_twice(self)
```

- [ ] **Step 2:** Run; expect failures. **Step 3:** Implement. **Step 4:** Full check passes.
- [ ] **Step 5:** Commit `feat(labs): status list and lab tables`.

---

### Task 7: Check and publish

**Files:** Create `recordlib/publish.py`, `design/tests/test_publish.py`. Modify `record.py`.

**Interfaces — consumes** everything above. **Produces:**
- `publish.problems(repo, lab_id: str | None = None) -> tuple[list[str], list[str]]` (failures, warnings). Writes nothing.
- `publish.publish(repo, lab, date) -> None`: writes `files.csv` (`path,change,sha256,base_sha256`), `changes.patch`, then `published.json` (`{"date", "files": {relative path: sha256}}`, every file except itself).
- CLI: `lab check [<id>]`, `lab publish <id> [--date D]`.

Publishing rules are spec section 12, 1 to 7. Secrets: private key blocks, `ghp_`/`gho_`/`ghs_`/`github_pat_` tokens, `sk-` keys, `AKIA` ids, files named `.env` or `*.pem`. Machine paths: `/home/<name>/`, `/Users/<name>/`, and the resolved checkout, home and working roots. Scan authored files; for a changed file scan only added lines; never scan `changes.patch` or `files.csv`.

- [ ] **Step 1: Failing tests**

```python
def test_publish_writes_the_list_patch_and_hashes(self)
def test_the_patch_rebuilds_the_lab_on_its_base(self):
    self.publish()
    fresh = self.checkout_of(self.base)
    git(fresh, "apply", "--binary", str(self.lab / "changes.patch"))
    self.assertEqual((fresh / "docs/new note é.md").read_text(), "new\n")
    self.assertFalse((fresh / "spec/kernel.descriptor").exists())
# one test per refusal, each asserting code 1, the named reason, and no published.json:
#   base not on main; files differ from working folder; unknown reference; nothing recorded or written;
#   evidence output altered; symbolic link; a token in artifacts/; a home path added to a file; over 5 MB
def test_an_existing_path_in_an_unchanged_line_is_allowed(self)
def test_a_changed_published_file_fails_check(self)
def test_a_deleted_published_file_fails_check(self)
def test_a_new_note_is_allowed_and_any_other_new_file_is_not(self)
def test_rewriting_published_json_fails_once_it_is_on_main(self)   # publish, commit upstream, edit + rehash
def test_status_rows_on_main_must_be_unchanged(self)               # origin/main status.csv is a prefix
def test_check_fails_when_generated_tables_are_stale(self)
def test_publish_twice_is_refused(self)
def test_check_fails_when_a_published_base_leaves_main(self)
def test_a_run_of_an_earlier_state_is_reported_as_a_warning(self)
def test_in_place_lab_reports_machine_paths_as_warnings(self)
```

- [ ] **Step 2:** Run; expect failures.
- [ ] **Step 3:** Implement. The patch is `git diff --cached --binary <base.commit>` against a temporary index holding the base tree with the lab applied. Compare `published.json` and `status.csv` with the `origin/main` versions when they exist.
- [ ] **Step 4:** Full check passes. Commit `feat(labs): check and publish labs`.

---

### Task 8: Index existing work

**Needs from the owner before starting:** the authors of the last three rows.

| Lab | Base | In-place paths |
|---|---|---|
| `2026-11-24-rust-kernel-claude` | `4f086998c49dae31d4f8193828734ecdf12feaf0` | `crates/`, `Cargo.toml`, `Cargo.lock` |
| `2026-11-28-mark-boundary-<author>` | `1dc156307d5f6f912aa41b2513c60917f1254e0c` | `experiments/mark-boundary/` |
| `2026-11-28-header-labs-<author>` | `88e523e036cd0ffaf11cee5c651edb348d7896c0` | the six files in `docs/labs/` at that commit |
| `2026-11-29-unfolding-replies-<author>` | the merge commit of pull request #7, if merged | the eleven files it adds under `docs/labs/` |

**Files:** Create `labs/<id>/` for each row, `tools/README.md`. Modify `design/register/tools.csv`, `design/README.md`, `AGENTS.md`, `design/inventory.json`.

- [ ] **Step 1:** `lab new ... --in-place ... --date ... --base ...` for each row. Write each README from the work's own README or commit message; claim nothing it does not.
- [ ] **Step 2:** Add tools: `web` (interface, from the Rust lab), `now-agent-operator` and `the-64-acts` (mock-ups, `docs/overview/interface/`).
- [ ] **Step 3:** `tools/README.md`: what belongs there, and that `design/tools/` holds record-keeping tools. Add the lab commands to `design/README.md` and `AGENTS.md`, and add the new test modules to their check command.
- [ ] **Step 4:** `lab index`; regenerate the inventory; `lab check` reports no failures (machine-path warnings for `mark-boundary` are expected); full check passes.
- [ ] **Step 5:** Commit `feat(labs): index existing experiments and tools`.

Do not change any "In v1" label. That follows as a separate owner-approved change.

---

## Later plans

- **Website (babb-home):** `sync stream` brings the lab tables and folders; lab pages with original, altered file and differences; a rejected-work view; zips of a lab and of base plus changes. Coordinate with the Labs tab work already under way in babb-home, and with `scripts/babb-home brief stream`.
- **Releases:** the `release` commands, generated notes, and the Alpha blockers in spec section 17, including the licence (owner's choice) and pack conformance cases.
