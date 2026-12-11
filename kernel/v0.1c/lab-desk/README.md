# Reader lab desk

A local read-only browser for this lab's notes, artifacts, saved files, evidence,
current working files and source references. Its catalog is rebuilt on refresh;
no upload or hosted service is involved. HTML artifacts run in a sandbox.
Search matches file names and paths, not document contents. Large files over 2 MB
are listed but cannot be opened in the desk.

Start from the Reader working folder (replace the lab path if it is elsewhere):

```sh
python3 kernel/v0.1c/lab-desk/serve.py <lab-record-directory>
```

Open the printed address. Press Ctrl-C to stop the server. For the separate
Reader app, start `kernel/v0.1c/cli/stream serve ~/making --port 18878` in a
second terminal; its button points to that port. Both listen only on loopback.
