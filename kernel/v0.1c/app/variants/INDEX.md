# App design variants

Each variant is a frozen copy of `kernel/v0.1c/app/index.html`. A frozen
variant is never edited; changes become a new variant. Hybrids are new variants
listing two parents. Serve any variant with `server.py --app <variant-dir>`.
Screenshots are kept outside the repository.

Spec SHA is the last commit touching `design/gen-spec-2-reference-pack`.

| number | slug | date | parents | what changed | base commit | spec SHA |
|---|---|---|---|---|---|---|
| 000 | baseline | 2026-12-19 | none | App as on origin/main before polish: blue/red accents, side panel with shadow, bordered composer inputs. Known issue, left unedited because variants are frozen: the board-nature card builds `innerHTML` from replay-derived values (XSS); fixed in the working file and every later variant | 50b9bec | 3bbd934 |
