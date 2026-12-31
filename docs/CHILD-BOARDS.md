# Child boards in the Writer

Status: built on branch `feat/child-boards`; not adopted by the owner as a
design or spec change. Written by claude, 2026-12-31. Finding FND-176,
Backlog BL55.

## What the kernel already does

gen-spec-2 §3.1 and §11.4 (the law the Writer judges with) let a board be
opened by INITIATE under a parent. The Writer could not reach it: it kept one
board per log and treated every act as being about that log's board.

## What the Writer does now

| Matter | Rule |
|---|---|
| Log and board | A log may hold several boards. Callers name the board; the Writer finds the log from the opening records. |
| Sub-board | Opened and kept in its parent's log. |
| Separate child log | Opening with `log` equal to the board's name. The parent's log records the opening; the child log starts with a copy. |
| What a separate child is judged against | The parent's history up to the opening, then its own. Later parent acts do not reach it. |
| Names | One name is one board across a workspace. |
| Reading | A board shows only its own records, so owner and privacy are per board. |
| Retry keys | Belong to a board, not to a log. |
| Positions | Each board numbers its own records; export, rows and receipts use them. |
| Openings | A first opening counts only in its own log; a child only in the log holding its parent. |
| Import | Takes records of the target board only. |
| Parent owner | When a child has another owner, an ordinary grant lets the parent owner act on it. |

HTTP: `/api/writer/provision` takes `parent` and `own_log`;
`/api/writer/boards/tree` lists board, parent, owner and log
(`/api/writer/boards` is the Boards screen's discovery).

## Limits

- Anyone who can read a log file reads every board in it.
- The station token is still the only gate on creating a board.
- Suspending a parent does not stop its children.
- A board that has a child name cannot be moved to its own log later.
- Kinds are per board, as §8.5a has it.
- The board list is read by scanning the logs.

## Open for the owner

1. Should suspension or severance of a parent reach its children? (A kernel
   rule; none today.)
2. Suggested spec wording, to be promoted from a lab if wanted: "Boards may
   share one log or have their own. A child with its own log is judged against
   its parent's history as it stood at initiation, and the initiation is
   recorded in the parent's log."
3. What a child may read from its parent is outside the kernel. It is left to
   the application.
