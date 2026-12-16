"""Keep large checkpoint polling bounded and share one scan per revision."""
from collections import deque
from concurrent.futures import ThreadPoolExecutor
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import threading
from types import SimpleNamespace
import unittest
import uuid
from unittest.mock import patch

from test_uploader import u

ROOT = Path(__file__).resolve().parents[1]


class StatusPollingTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        with patch.dict(os.environ, {"LOCALAPPDATA": str(self.root)}):
            spec = importlib.util.spec_from_file_location("polling_gui", ROOT / "gui/app.py")
            self.gui = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(self.gui)
        self.api = self.gui.API.__new__(self.gui.API)
        self.api.project = {}
        self.api.proc = None
        self.api.lock = threading.Lock()
        self.api.lines = deque(maxlen=1000)
        self.api._checkpoint_lock = threading.Lock()
        self.api._checkpoint_module = u
        self.cp = self.gui.DATA / "upload.jsonl"

    def test_date_preview_saved_and_revised_private_plans(self):
        def export(name, body):
            path = self.root / name
            rows = [{"date": "2025-05-04", "sender": "A", "message": "early"},
                    {"date": "2025-05-05", "sender": "B", "message": body}]
            path.write_text(json.dumps({"nomi": {"name": "Simulator", "chat": rows}}))
            return str(path)

        files = [export("saved.json", "original")]
        plan = u.private_upload_plan(u.plan_text(files, "Simulator", "", "US", 2025,
                                                u.PRIVATE_UPLOAD_LIMIT, chunk_mode="chars"))
        u.record(self.cp, dict(event="start", files=files, nomi_name="Simulator",
                 nomi_uuid="nomi", room_uuid="room", passes=1, messages_per_pass=len(plan),
                 manifest=u.digest(plan), order="US", year=2025, chunk_mode="chars",
                 chunk_limit=u.PRIVATE_UPLOAD_LIMIT, upload_destination="private"))
        self.api.project["queue"] = [{"path": export("new.json", "revised")}]
        before = self.cp.read_bytes()
        for revised, body in [(False, "original"), (True, "revised")]:
            match = self.api.preview_date_restart("legacy", revised, "2025-05-05T00:00")
            self.assertEqual((match["index"], match["sender"]), (2, "B"))
            self.assertIn(body, match["text"])
        self.assertEqual(before, self.cp.read_bytes())

    def write_checkpoint(self, count):
        events = [{"event": "start", "nomi_name": "Simulator", "nomi_uuid": "nomi",
                   "room_uuid": "room", "passes": 1, "messages_per_pass": count}]
        for index in range(1, count + 1):
            events.append({"event": "confirmed", "pass": 1, "index": index,
                           "kind": "prompt" if index > count - 100 else "content"})
            if index > count - 100:
                events.append({"event": "reply_committed", "pass": 1, "index": index,
                               "prompt": "Reflect", "reply": {"messageText": "Reply " + str(index)}})
        self.cp.write_text("".join(json.dumps(e) + "\n" for e in events), encoding="utf-8")

    def test_31000_messages_share_one_scan_and_only_keep_recent_replies(self):
        self.write_checkpoint(31000)
        with patch.object(u, "active_records", wraps=u.active_records) as scan:
            recovery = self.api.recovery_status()
            for _ in range(20):
                status = self.api.status()
            self.assertEqual(scan.call_count, 1)
        self.assertEqual(recovery["state"], "COMPLETE")
        self.assertEqual(status["confirmed"], 31000)
        self.assertEqual(status["total"], 31000)
        self.assertEqual(len(status["replies"]), 50)
        self.assertEqual(status["replies"][-1]["index"], 31000)

    def test_concurrent_status_calls_share_the_checkpoint_scan(self):
        self.write_checkpoint(31000)
        with patch.object(u, "active_records", wraps=u.active_records) as scan:
            with ThreadPoolExecutor(max_workers=16) as workers:
                statuses = list(workers.map(lambda _: self.api.status(), range(64)))
            self.assertEqual(scan.call_count, 1)
        self.assertTrue(all(s["confirmed"] == 31000 for s in statuses))

    def test_append_and_manual_restart_invalidate_snapshot(self):
        self.write_checkpoint(1)
        with patch.object(u, "active_records", wraps=u.active_records) as scan:
            self.assertEqual(self.api.status()["confirmed"], 1)
            start = {"event": "start", "nomi_name": "Simulator", "nomi_uuid": "nomi",
                     "room_uuid": "room", "passes": 1, "messages_per_pass": 2}
            u.record(self.cp, {"event": "manual_restart", "pass": 1, "index": 1,
                               "start": start, "prefix_prompts": []})
            self.assertEqual(self.api.status()["confirmed"], 0)
            self.assertEqual(self.api.status()["total"], 2)
            u.record(self.cp, {"event": "confirmed", "pass": 1, "index": 1, "kind": "content"})
            self.assertEqual(self.api.status()["confirmed"], 1)
            self.assertEqual(scan.call_count, 3)

    def test_deleting_checkpoint_clears_cached_status(self):
        self.write_checkpoint(1)
        self.api.status()
        self.cp.unlink()
        self.assertEqual(self.api.status()["confirmed"], 0)
        self.assertEqual(self.api.recovery_status()["state"], "NO_CHECKPOINT")

    def test_subprocess_log_is_bounded(self):
        process = SimpleNamespace(stdout=iter(f"line {i}\n" for i in range(5000)))
        with patch.object(self.gui.subprocess, "Popen", return_value=process), \
             patch.object(self.gui.threading, "Thread") as worker:
            self.api._run(["--dry-run"])
            worker.call_args.kwargs["target"]()
        self.assertEqual(len(self.api.lines), 1000)
        self.assertEqual(self.api.lines[-1], "line 4999")


    def test_saved_batch_loads_messages_and_debug_from_selected_pass(self):
        self.write_checkpoint(2)
        (self.gui.DATA/"plan.json").write_text(json.dumps({"passes": 2, "batches": 2, "messages": [
            {"text": "first", "batch": 1}, {"text": "second", "batch": 2}]}), encoding="utf-8")
        (self.gui.DATA/"debug.log").write_text(
            "1:2 · message 2/2 · batch 2/2 · confirmed\n"
            "2:2 · message 2/2 · batch 2/2 · sending content\n", encoding="utf-8")
        details = self.api.run_details("legacy", batch=2, pass_number=2)
        self.assertEqual(details["messages"], [{"text": "second", "batch": 2, "index": 2}])
        self.assertEqual(details["debug"], ["2:2 · message 2/2 · batch 2/2 · sending content"])

    def test_large_history_plan_pages_messages_and_jumps_to_batch_1800(self):
        self.write_checkpoint(1)
        plan = self.gui.DATA/"plan.json"
        messages = [{"text": f"Message {index}", "batch": 1} for index in range(1, 140001)]
        messages.extend({"text": f"Batch {batch}", "batch": batch} for batch in range(2, 1801))
        plan.write_text(json.dumps({"messages": messages, "batches": 1800, "passes": 1}),
                        encoding="utf-8")
        (self.gui.DATA/"debug.log").write_text(
            "1:1800 · message 1800/141799 · delivery unverified\n"
            "1:1801 · message 1801/141799 · confirmed\n", encoding="utf-8")
        first = self.api.run_details("legacy", at_checkpoint=True)
        self.assertEqual(len(first["messages"]), 200)
        self.assertEqual(first["pages"], 700)
        with patch.object(Path, "read_text", side_effect=AssertionError("plan should be cached")):
            target = self.api.run_details("legacy", message_index=1800)
            self.assertEqual(target["page"], 9)
            self.assertEqual(target["messages"][-1]["index"], 1800)
            self.assertEqual(target["position"], (1, 1800))
            self.assertEqual(len(target["debug"]), 1)
            self.assertIn("delivery unverified", target["debug"][0])
            last = self.api.run_details("legacy", batch=1800)
            self.assertEqual(last["messages"], [{"text": "Batch 1800", "batch": 1800, "index": 141799}])

    def test_warning_covers_unselected_room_and_accepts_override(self):
        other = uuid.uuid4().hex
        room, nomi = str(uuid.uuid4()), str(uuid.uuid4())
        directory = self.gui.DATA/"runs"/other
        directory.mkdir(parents=True)
        (directory/"upload.jsonl").write_text(json.dumps({
            "event": "start", "room_uuid": room, "nomi_uuid": nomi, "nomi_name": "Saved Nomi"})+"\n",
            encoding="utf-8")
        with patch.object(u.legacy, "list_rooms", return_value=[{"uuid": room}]), \
             patch.object(u.legacy, "room_contains_nomi", return_value=True), \
             patch.object(u.legacy, "api_request", return_value=(200, {})) as transport:
            warning = self.api.room_action("delete", "offline", nomi, room)
            self.assertEqual(warning, {"warning": [{"id": other, "nomi": "Saved Nomi"}]})
            transport.assert_not_called()
            self.assertTrue(self.api.room_action("delete", "offline", nomi, room, confirmed_runs=[other])["ok"])
            transport.assert_called_once_with("/rooms/"+room, "DELETE", None)
        self.assertTrue(self.api.delete_run(other))
        self.assertFalse(directory.exists())
        self.assertFalse(self.api.room_runs(room))

    def test_account_room_can_be_deleted_without_a_receiving_nomi(self):
        room = str(uuid.uuid4())
        orphan = {"uuid": room, "name": "Former Nomi's room", "nomiUuids": []}
        with patch.object(u.legacy, "list_rooms", return_value=[orphan]), \
             patch.object(u.legacy, "api_request", return_value=(200, {})) as transport:
            listed = self.api.room_action("list", "offline")
            self.assertEqual([item["uuid"] for item in listed], [room])
            self.assertEqual(self.api.room_action("list", "offline", str(uuid.uuid4())), [])
            self.assertTrue(self.api.room_action("delete", "offline", room_uuid=room)["ok"])
            transport.assert_called_once_with("/rooms/"+room, "DELETE", None)

    def test_completed_journal_without_marker_can_finalize(self):
        self.write_checkpoint(2)
        self.assertEqual(self.api.recovery_status()["state"], "COMPLETE")
        with patch.object(self.api, "_run", return_value=True) as run:
            self.assertTrue(self.api.recover_resume(run_id="legacy", generation=1))
        self.assertIn("--resume", run.call_args.args[0])
        with self.assertRaisesRegex(ValueError, "generation changed"):
            self.api.recover_resume(run_id="legacy", generation=2)

    def test_continue_after_private_receipt_rejects_other_pending_retries(self):
        self.write_checkpoint(2)
        status = {"state": "SAFE_TO_RESUME", "generation": 1, "retryable_replies": [(1, 2)]}
        with patch.object(self.api, "recovery_status", return_value=status), \
             patch.object(self.api, "_run", return_value=True) as run:
            with self.assertRaisesRegex(ValueError, "No retry was authorized"):
                self.api.continue_after_received_replies("legacy", 1)
            run.assert_not_called()
            status["retryable_replies"] = []
            self.assertTrue(self.api.continue_after_received_replies("legacy", 1))
            self.assertFalse(any(arg.startswith(("--recover-", "--retry-")) for arg in run.call_args.args[0]))

    def test_advanced_recovery_accepts_numeric_pass_and_message(self):
        self.write_checkpoint(2)
        with patch.object(self.api, "recovery_status", return_value={"state": "SAFE_TO_RESUME"}), \
             patch.object(self.api, "_run", return_value=True) as run:
            self.assertTrue(self.api.advanced_resume("noreply", " 1:499 "))
            self.assertIn("1:499", run.call_args.args[0])

    def test_private_chat_documented_errors_have_distinct_send_outcomes(self):
        for error in ("NomiNotFound", "InvalidRouteParams", "InvalidContentType",
                      "NomiStillResponding", "NomiNotReady", "OngoingVoiceCallDetected",
                      "MessageLengthLimitExceeded", "LimitExceeded", "InvalidBody"):
            with self.subTest(error=error):
                self.assertEqual(u.private_send_outcome(400, {"type": error}), "rejected")
        self.assertEqual(u.private_send_outcome(503, {"type": "NoReply"}), "unverified")
        self.assertEqual(u.private_send_outcome(None, {"error": {"type": "TimeoutError"}}), "unverified")
        self.assertEqual(u.private_send_outcome(None, {"error": {"type": "URLError", "message": "timed out"}}),
                         "unverified")
        self.assertEqual(u.private_send_outcome(200, {"sentMessage": {"uuid": "confirmed"}}), "confirmed")
        self.assertEqual(u.private_send_outcome(503, {"type": "NoReply", "sentMessage": {"uuid": "confirmed"}}),
                         "confirmed")
        self.assertEqual(u.private_send_outcome(503, {"type": "Unavailable"}), "unknown")

    def test_new_reply_attempt_does_not_inherit_old_rejection(self):
        events = [
            {"event": "start", "room_uuid": "room", "passes": 1, "messages_per_pass": 1},
            {"event": "confirmed", "pass": 1, "index": 1, "kind": "prompt"},
            {"event": "reply_attempt", "pass": 1, "index": 1},
            {"event": "reply_uncertain", "pass": 1, "index": 1, "http_status": 409,
             "api_response": {"type": "RoomNomiNotReadyForMessage"}},
        ]
        self.assertEqual(u.checkpoint_summary(self.cp, events)["state"], "SAFE_TO_RESUME")
        events.append({"event": "reply_attempt", "pass": 1, "index": 1})
        self.assertEqual(u.checkpoint_summary(self.cp, events)["state"], "AMBIGUOUS_REPLY")

    def test_history_reads_only_the_start_of_large_checkpoint(self):
        self.write_checkpoint(31000)
        with patch.object(Path, "read_text", side_effect=AssertionError("whole-file history read")):
            runs = self.api.list_runs()
        self.assertEqual(len(runs), 1)
        self.assertEqual(runs[0]["nomi"], "Simulator")
