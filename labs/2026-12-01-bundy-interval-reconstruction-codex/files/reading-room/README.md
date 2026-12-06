# Bundy Lab reading room

This self-contained local reader exposes the lab catalog, paired readings, source pack, and Bundy results explorer. The HTML and application code are part of the lab artifact. The results explorer uses the complete round-14 Reader snapshot bundled under `files/references/source-pack/stream-reader-round14/reader/python`.

Run from the STREAM repository root:

```sh
python3 labs/2026-12-01-bundy-interval-reconstruction-codex/files/reading-room/serve.py
```

Open http://127.0.0.1:8765/. The server binds only to loopback. It reads the catalog and sources from the STREAM checkout containing this folder and does not fetch external content.
