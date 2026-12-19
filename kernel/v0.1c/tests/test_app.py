"""Exercise the local v0.1c Reader server and its creation boundary."""
import io
import hashlib
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("reader_app", HERE / "app" / "server.py")
app_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app_module)


class AppVariantResolution(unittest.TestCase):
    def test_default_is_working_file(self):
        self.assertEqual(app_module.resolve_app(None), app_module.HERE / "index.html")

    def test_frozen_variant_by_name(self):
        page = app_module.resolve_app("000-baseline")
        self.assertEqual(page, (app_module.HERE / "variants/000-baseline/index.html").resolve())

    def test_traversal_and_paths_refused(self):
        for bad in ("..", "../app", "000-baseline/..", "/etc", "variants/000-baseline", "..\\x", ".hidden", "000-baseline/index.html", "nope"):
            with self.assertRaises(ValueError, msg=bad):
                app_module.resolve_app(bad)

    def test_symlink_out_of_variants_refused(self):
        link = app_module.HERE / "variants" / "999-escape"
        try:
            link.symlink_to(app_module.HERE.parent, target_is_directory=True)
        except OSError:
            self.skipTest("symlinks unavailable")
        try:
            with self.assertRaises(ValueError):
                app_module.resolve_app("999-escape")
        finally:
            link.unlink()


class ReaderApp(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.app = app_module.App(self.tmp.name)
        self.app.port = 8765

    def tearDown(self):
        self.tmp.cleanup()

    def request(self, method, path, body=None, token=True, extra=None):
        raw = json.dumps(body).encode() if body is not None else b""
        headers = {"Host": "127.0.0.1:8765", "Content-Length": str(len(raw))}
        if token:
            headers["X-Stream-Token"] = self.app.token
        if body is not None:
            headers["Content-Type"] = "application/json"
        headers.update(extra or {})
        handler = app_module.handler(self.app).__new__(app_module.handler(self.app))
        handler.headers = headers
        handler.command = method
        handler.path = path
        handler.rfile = io.BytesIO(raw)
        captured = {}
        def send(status, payload, content_type="application/json; charset=utf-8"):
            captured["status"] = status
            captured["body"] = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
        handler.send_data = send
        getattr(handler, "do_" + method)()
        return captured["status"], captured["body"]

    def create(self, body):
        status, raw = self.request("POST", "/api/prepare", body)
        if status != 200:
            return status, raw
        return self.request("POST", "/api/create", {**body, "review_id": json.loads(raw)["review_id"]})

    def test_init_review_create_and_inspect(self):
        status, raw = self.request("GET", "/api/start")
        model = json.loads(raw)
        self.assertEqual(status, 200)
        self.assertEqual(model["logs"], [])
        self.assertGreater(len(model["trace"]), 1)
        self.assertEqual(len(model["seed_positions"]), 128)
        self.assertEqual(model["seed_axes"], ["F", "S", "M", "O", "R", "D"])
        self.assertEqual(model["seed_positions"][0], [0, 0, 0, 0, 0, 0])
        self.assertEqual(model["seed_positions"][-1], [1, 1, 1, 1, 3, 1])
        self.assertIn("births.objects", model["policy"])
        self.assertEqual(list(Path(self.tmp.name).iterdir()), [])
        body = {"name": "example", "log": "log:example", "root": "actor:owner"}
        self.assertEqual(self.request("POST", "/api/create", body)[0], 400)
        status, raw = self.create(body)
        self.assertEqual(status, 200, raw)
        self.assertTrue(json.loads(raw)["genesis"]["verdict"]["accepted"])
        self.assertFalse((Path(self.tmp.name) / "example" / "labels.json").exists())
        status, raw = self.request("POST", "/api/inspect", {"name": "example"})
        result = json.loads(raw)
        self.assertEqual(status, 200)
        self.assertEqual(len(result["entries"]), 1)
        self.assertTrue(result["genesis"]["policy"]["matches"])
        self.assertEqual(result["word_source"]["mode"], "plain")
        self.assertTrue(all("verb" not in row for row in result["view"]))
        status, raw = self.request("POST", "/api/inspect", {"name": "example", "seed_words": True})
        words = json.loads(raw)
        self.assertEqual(words["word_source"]["mode"], "local preview")
        self.assertTrue(any("verb" in row for row in words["view"]))
        self.assertEqual(words["word_source"]["sha256"], model["seed_words"]["sha256"])
        self.assertEqual(self.request("POST", "/api/inspect", {"name": "example", "seed_words": "yes"})[0], 400)
        self.assertEqual(self.request("POST", "/api/create", body)[0], 400)
        self.assertEqual(self.request("POST", "/api/create", {**body, "name": "../escape"})[0], 400)
        self.assertEqual(self.request("POST", "/api/create", {**body, "name": "empty-roots", "root": ",,"})[0], 400)

    def test_custom_policy_is_reviewed_and_saved(self):
        values = dict(app_module.stream.STARTER)
        values["step.limit"] = 42
        policy = {"policy": "stream/0.1c", "values": values}
        body = {"name": "custom", "log": "log:test", "root": "actor:owner", "policy": policy}
        status, raw = self.request("POST", "/api/prepare", body)
        self.assertEqual(status, 200)
        proposed = json.loads(raw)
        expected = hashlib.sha256(app_module.stream.canonical(policy)).hexdigest()
        self.assertEqual(proposed["policy_hash"], expected)
        changed = {**body, "policy": {"policy": "stream/0.1c", "values": {**values, "step.limit": 43}}, "review_id": proposed["review_id"]}
        self.assertEqual(self.request("POST", "/api/create", changed)[0], 400)
        self.assertEqual(self.request("POST", "/api/create", {**body, "review_id": proposed["review_id"]})[0], 200)
        saved = json.loads((Path(self.tmp.name) / "custom" / "policy.json").read_text())
        self.assertEqual(saved, policy)
        status, raw = self.request("POST", "/api/inspect", {"name": "custom"})
        self.assertEqual(json.loads(raw)["genesis"]["policy"]["named_hash"], expected)
        self.assertEqual(self.request("POST", "/api/prepare", {**body, "name": "incomplete", "policy": {"policy": "stream/0.1c", "values": {}}})[0], 400)

    def test_review_matches_created_genesis_and_input_changes_expire_it(self):
        body = {"name": "review", "log": "log:review", "root": "actor:one"}
        status, raw = self.request("POST", "/api/prepare", body)
        proposal = json.loads(raw)
        self.assertEqual(status, 200)
        self.assertEqual(list(Path(self.tmp.name).iterdir()), [])
        changed = {**body, "root": "actor:other", "review_id": proposal["review_id"]}
        self.assertEqual(self.request("POST", "/api/create", changed)[0], 400)
        self.assertFalse((Path(self.tmp.name) / "review").exists())
        status, raw = self.request("POST", "/api/create", {**body, "review_id": proposal["review_id"]})
        self.assertEqual(status, 200)
        status, raw = self.request("POST", "/api/inspect", {"name": "review"})
        self.assertEqual(json.loads(raw)["entries"][0]["facts"], proposal["entries"][0]["facts"])
        self.assertEqual(json.loads(raw)["genesis"]["policy"]["named_hash"], proposal["policy_hash"])

    def test_missing_policy_does_not_claim_a_refusal(self):
        self.assertEqual(self.create({"name": "unavailable", "log": "log:test", "root": "actor:owner"})[0], 200)
        (Path(self.tmp.name) / "unavailable" / "policy.json").unlink()
        status, raw = self.request("POST", "/api/inspect", {"name": "unavailable"})
        data = json.loads(raw)
        self.assertEqual(status, 200)
        self.assertEqual(data["genesis"]["replay"]["status"], "unavailable")
        self.assertIsNone(data["genesis"]["verdict"])
        self.assertIsNone(data["entries"][0]["verdict"])

    def test_real_cli_reader_commands_are_bounded_and_read_only(self):
        body = {"name": "commands", "log": "log:test", "root": "actor:owner"}
        self.assertEqual(self.create(body)[0], 200)
        path = Path(self.tmp.name) / "commands" / "log.stream"
        before = path.read_bytes()
        for command, extra in (("genesis", {}), ("entries", {}),
                               ("entry", {"position": 1}), ("verify", {})):
            status, raw = self.request("POST", "/api/command", {
                "name": "commands", "command": command, **extra,
            })
            result = json.loads(raw)
            self.assertEqual((status, result["exit_code"]), (200, 0), result)
            self.assertTrue(result["output"])
        self.assertEqual(path.read_bytes(), before)
        for body in ({"name": "commands", "command": "init"},
                     {"name": "commands", "command": "entry", "position": 0},
                     {"name": "../escape", "command": "entries"}):
            self.assertEqual(self.request("POST", "/api/command", body)[0], 400)

    def test_default_catalog_has_real_artifacts_and_honest_gaps(self):
        status, raw = self.request("GET", "/api/start")
        items = {item["id"]: item for item in json.loads(raw)["catalog"]}
        self.assertTrue({f"PK0{i}" for i in range(1, 8)} <= set(items))
        self.assertIn("not built", items["PK03"]["status"])
        status, raw = self.request("POST", "/api/catalog", {"id": "coordinate-view"})
        artifact = json.loads(raw)
        self.assertEqual(status, 200)
        self.assertEqual(len(artifact["content"]["cells"]), 128)
        canonical = app_module.catalog.canonical(artifact["content"])
        self.assertEqual(hashlib.sha256(canonical).hexdigest(), artifact["sha256"])
        self.assertEqual(artifact["sha256"], items["coordinate-view"]["sha256"])
        status, raw = self.request("POST", "/api/catalog", {"id": "PK02"})
        self.assertEqual(json.loads(raw)["sha256"], items["PK02"]["sha256"])
        status, raw = self.request("POST", "/api/catalog", {"id": "PK03"})
        reference = json.loads(raw)["content"]
        self.assertEqual(len(reference["pairs"]), 28)
        self.assertEqual(len(reference["phrases"]), 56)
        phrase = next(p for p in reference["phrases"] if p["Phrase ID"] == "X01-U")
        self.assertEqual(phrase["First account"], "Increases")
        self.assertEqual(phrase["Second account"], "Decreases")
        self.assertEqual(phrase["Net worth"], "Down")
        self.assertEqual(phrase["Profit and loss"], "Down")
        source = app_module.stream.ROOT / reference["source"]
        self.assertEqual(hashlib.sha256(source.read_bytes()).hexdigest(), reference["source_sha256"])
        status, raw = self.request("POST", "/api/catalog", {"id": "PK04"})
        flow = json.loads(raw)["content"]
        self.assertEqual([x["code"] for x in flow["archetypes"]], [f"{i:04b}" for i in range(16)])
        self.assertIn("Unmapped", flow["archetypes"][-1]["status_and_fixtures"])
        self.assertEqual(flow["archetypes"][0]["name"], "Source to Sink")
        self.assertEqual(len(flow["source_sha256"]), 64)
        self.assertEqual(self.request("POST", "/api/catalog", {"id": "unknown"})[0], 400)
        self.assertEqual(list(Path(self.tmp.name).iterdir()), [])

    def test_catalog_reference_units_kinds_clock_and_policy(self):
        status, raw = self.request("POST", "/api/catalog", {"id": "PK01"})
        units = json.loads(raw)["content"]
        self.assertEqual(status, 200)
        self.assertEqual(len(units["units"]), 11)
        self.assertTrue(all(x["v01c_step"] is None for x in units["units"]))
        self.assertEqual(units["source_sha256"], hashlib.sha256((app_module.stream.ROOT / "packs/si-units@1.pack").read_bytes()).hexdigest())
        kinds = json.loads(self.request("POST", "/api/catalog", {"id": "PK05"})[1])["content"]
        self.assertEqual(kinds["names"], ["person", "organisation", "item", "place", "document"])
        clock = json.loads(self.request("POST", "/api/catalog", {"id": "PK06"})[1])["content"]
        self.assertEqual((clock["clock"], clock["time_unit"], clock["timezone"]), ("ntp", "1s", "UTC"))
        policy = json.loads(self.request("POST", "/api/catalog", {"id": "PK07"})[1])
        prepared = json.loads(self.request("POST", "/api/prepare", {"name": "reference", "log": "log:test", "root": "actor:owner"})[1])
        self.assertEqual(policy["sha256"], prepared["policy_hash"])
        self.assertEqual(list(Path(self.tmp.name).iterdir()), [])

    def test_coordinate_table_selection(self):
        table = app_module.table_view
        self.assertEqual(table.selected_cells({}), list(range(128)))
        for relation in range(4):
            cells = table.selected_cells({"R": relation})
            self.assertEqual(len(cells), 32)
            self.assertEqual(cells, [c for c in range(128) if ((c >> 1) & 3) == relation])
        cells = table.selected_cells({"R": 3, "O": 1, "M": 0})
        self.assertEqual(cells, [c for c in range(128) if ((c >> 1) & 3) == 3 and ((c >> 3) & 1) == 1 and ((c >> 4) & 1) == 0])
        body = {"name": "table", "log": "log:test", "root": "actor:one"}
        self.assertEqual(self.create(body)[0], 200)
        status, raw = self.request("POST", "/api/table", {"name": "table", "filters": {"R": 0}})
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(raw)["facts"][0]["path"], "1.0")
        status, raw = self.request("POST", "/api/table", {"name": "table", "filters": {"R": 3}})
        self.assertEqual(json.loads(raw)["facts"], [])
        self.assertEqual(self.request("POST", "/api/table", {"name": "table", "filters": {"R": 4}})[0], 400)
        self.assertEqual(self.request("POST", "/api/table", {"name": "table", "filters": {"F": True}})[0], 400)

    def test_interrupted_anchor_recovery(self):
        import actions
        self.assertEqual(self.create({"name": "recover", "log": "log:test", "root": "actor:owner"})[0], 200)
        directory = Path(self.tmp.name) / "recover"
        data, _, policy = app_module.stream.load(directory)
        proposal, suffix = actions.proposal(data, policy, 100)
        actions.write_pending(directory, proposal, suffix, len(data))
        with (directory / "log.stream").open("ab") as file:
            file.write(suffix[:10])
        start = json.loads(self.request("GET", "/api/start")[1])
        self.assertIn("recover", start["pending"])
        self.assertEqual(self.request("POST", "/api/inspect", {"name": "recover"})[0], 400)
        status, raw = self.request("POST", "/api/recovery/prepare", {"name": "recover"})
        recovery = json.loads(raw)
        self.assertEqual(status, 200)
        self.assertEqual(recovery["written_bytes"], 10)
        self.assertEqual(self.request("POST", "/api/recovery/commit", {"name": "recover", "review_id": "wrong"})[0], 400)
        self.assertEqual(self.request("POST", "/api/recovery/commit", {"name": "recover", "review_id": recovery["review_id"]})[0], 200)
        self.assertEqual((directory / "log.stream").read_bytes(), data + suffix)
        self.assertNotIn("recover", json.loads(self.request("GET", "/api/start")[1])["pending"])

    def test_anchor_requires_review_and_preserves_history(self):
        self.assertEqual(self.create({"name": "anchor", "log": "log:test", "root": "actor:owner"})[0], 200)
        path = Path(self.tmp.name) / "anchor" / "log.stream"
        original = path.read_bytes()
        draft = {"name": "anchor", "time": "100", "recorder": ""}
        status, raw = self.request("POST", "/api/anchor/prepare", draft)
        self.assertEqual(status, 200)
        review = json.loads(raw)
        self.assertTrue(review["verdict"]["accepted"])
        self.assertEqual(path.read_bytes(), original)
        self.assertEqual(self.request("POST", "/api/anchor/commit", draft)[0], 400)
        self.assertEqual(self.request("POST", "/api/anchor/commit", {**draft, "time": "101", "review_id": review["review_id"]})[0], 400)
        self.assertEqual(path.read_bytes(), original)
        self.assertEqual(self.request("POST", "/api/anchor/commit", {**draft, "review_id": review["review_id"]})[0], 200)
        self.assertTrue(path.read_bytes().startswith(original))
        state = json.loads(self.request("POST", "/api/state", {"name": "anchor"})[1])
        self.assertEqual(state["state"]["authority_clock"], "100")
        refused = json.loads(self.request("POST", "/api/anchor/prepare", {**draft, "time": "50"})[1])
        self.assertFalse(refused["verdict"]["accepted"])
        self.assertEqual(refused["verdict"]["code"], 203)
        self.assertEqual(self.request("POST", "/api/anchor/commit", {**draft, "time": "50", "review_id": refused["review_id"]})[0], 400)

    def test_current_state(self):
        self.assertEqual(self.create({"name": "state", "log": "log:test", "root": "actor:owner"})[0], 200)
        status, raw = self.request("POST", "/api/state", {"name": "state"})
        result = json.loads(raw)
        self.assertEqual(status, 200)
        self.assertEqual(result["replay"]["status"], "complete")
        self.assertEqual(result["state"]["balances"], [])
        self.assertIsNone(result["state"]["authority_clock"])
        self.assertEqual(len(result["state"]["roots"]), 1)
        (Path(self.tmp.name) / "state" / "policy.json").unlink()
        self.assertIsNone(json.loads(self.request("POST", "/api/state", {"name": "state"})[1])["state"])

    def test_identity_navigation(self):
        body = {"name": "identities", "log": "log:test", "root": "actor:one,actor:two"}
        self.assertEqual(self.create(body)[0], 200)
        status, raw = self.request("POST", "/api/identity", {"name": "identities", "identity": "1.0.s"})
        result = json.loads(raw)
        self.assertEqual(status, 200)
        self.assertEqual(result["path"], "1.0.s")
        self.assertTrue(any(o["birth"] for o in result["occurrences"]))
        self.assertTrue(any(o["fact"] == 1 and not o["birth"] for o in result["occurrences"]))
        self.assertEqual(self.request("POST", "/api/identity", {"name": "identities", "identity": "r9999"})[0], 400)
        self.assertEqual(self.request("POST", "/api/identity", {"name": "identities"})[0], 400)

    def test_label_preview_does_not_change_log(self):
        body = {"name": "preview", "log": "log:test", "root": "actor:owner"}
        self.assertEqual(self.create(body)[0], 200)
        log = Path(self.tmp.name) / "preview" / "log.stream"
        before = log.read_bytes()
        pack = app_module.stream.canonical({"pack": "stream/labels", "version": 1,
                                             "labels": {"1.0.s": "My log"}, "steps": {}}).decode()
        status, raw = self.request("POST", "/api/inspect", {"name": "preview", "label_pack": pack})
        result = json.loads(raw)
        self.assertEqual(status, 200)
        self.assertEqual(result["label_source"]["mode"], "local preview")
        self.assertEqual(result["label_source"]["binding"], "not checked")
        self.assertTrue(any(x.get("s") == "My log" for x in result["view"]))
        status, raw = self.request("POST", "/api/inspect", {"name": "preview"})
        self.assertEqual(json.loads(raw)["label_source"]["mode"], "plain")
        self.assertEqual(log.read_bytes(), before)
        self.assertEqual(self.request("POST", "/api/inspect", {"name": "preview", "label_pack": "{}"})[0], 400)

    def test_requests_need_token_and_valid_origin(self):
        self.assertEqual(self.request("GET", "/api/start", token=False)[0], 403)
        self.assertEqual(self.request("POST", "/api/create", {}, extra={"Origin": "http://evil.example"})[0], 403)
        self.assertEqual(self.request("GET", "/", extra={"Host": "evil.example"})[0], 403)

    def test_focus_entry_requires_review_and_replays_into_reader(self):
        self.assertEqual(self.create({"name": "entries", "log": "log:test", "root": "actor:owner"})[0], 200)
        log = Path(self.tmp.name) / "entries" / "log.stream"
        before = log.read_bytes()
        body = {"name": "entries", "category": "Machines / systems", "focus": "Line 4",
                "commentary": "Output was 120 units this hour."}
        status, raw = self.request("POST", "/api/entry/prepare", body)
        proposal = json.loads(raw)
        self.assertEqual(status, 200, proposal)
        self.assertTrue(proposal["verdict"]["accepted"], proposal)
        self.assertEqual(log.read_bytes(), before)
        self.assertEqual(self.request("POST", "/api/entry/commit", body)[0], 400)
        status, raw = self.request("POST", "/api/entry/commit", {**body, "review_id": proposal["review_id"]})
        self.assertEqual(status, 200, raw)
        self.assertEqual(json.loads(raw)["position"], 2)
        status, raw = self.request("POST", "/api/inspect", {"name": "entries"})
        inspected = json.loads(raw)
        self.assertEqual(status, 200)
        self.assertEqual(len(inspected["entries"]), 2)
        self.assertTrue(inspected["entries"][1]["verdict"]["accepted"])
        self.assertIn("120 units this hour", str(inspected["entries"][1]["facts"]))

    def test_focus_entry_review_expires_when_text_changes(self):
        self.assertEqual(self.create({"name": "stale", "log": "log:test", "root": "actor:owner"})[0], 200)
        body = {"name": "stale", "category": "People / agents", "focus": "Morgan", "commentary": "Started draft."}
        status, raw = self.request("POST", "/api/entry/prepare", body)
        review_id = json.loads(raw)["review_id"]
        changed = {**body, "commentary": "Finished draft.", "review_id": review_id}
        self.assertEqual(self.request("POST", "/api/entry/commit", changed)[0], 400)
        self.assertEqual(len(app_module.stream.w.read_log((Path(self.tmp.name) / "stale" / "log.stream").read_bytes())[1]), 1)


if __name__ == "__main__":
    unittest.main()
