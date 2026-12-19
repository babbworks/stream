# Service-menu qualification, 2026-12-19

App branch `app/service-menu-integration`: discovery and disconnected seams only.
Qualification pins: Stream `6ba564e`, Assemble `54e09a1`, Bonjour `0d63fa7`.
The app branch itself is based on Stream `26fbe4b` with the polish files; it
has not incorporated the current main or the separate privacy lane.

## Evidence

Against disposable workspaces, with `STREAM_REPO` set to the pinned Stream tree:

- `python3 -m unittest discover -s provider/tests` in Assemble: 63 tests,
  11 failures and 21 errors. Provider-generated keys such as
  `dispatch.assign:local:k2:act` are refused by the current Writer's request-key
  grammar; dependent tests then lack act receipts. This is a distinct issue
  from the earlier facet-subject mismatch against `26fbe4b`.
- `python3 -m unittest discover -s tests -p 'test_publishing_filing*.py'`:
  12 tests, one failure and three errors. Publishing fails with
  `KeyError: 'publishing.publish'` in `WriterLog.OPS`, and the kind declaration
  count differs from the test expectation. Publishing calls its destination
  adapter before the Writer append; these tests used a temporary local folder.
- Assemble's Bonjour subprocess `provider/provider.py` routes Dispatch,
  Returns and Review but does not route Publishing/Filing. A declaration or a
  tested service class is not evidence that the app has a provider connection.

The Genero tab remains paused under Assemble issue #5. The branch
`claude/stream-app-depth` contains a viewer privacy change but the requested
Muse raw Writer/CAS/receipt/export and Publishing sensitivity fixes must be
verified as landed before integration. Do not expose operation forms or private
material on the strength of discovery alone. Re-run the qualification when
those fixes and the provider compatibility changes land; preserve `refused`,
`partial` and `unknown` distinctly. Destination writes and merging require
owner authorization.
