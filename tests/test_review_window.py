"""Test the optional quality counter with synthetic review histories."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/job-pipeline-review/scripts/review_window.py"
spec = importlib.util.spec_from_file_location("review_window", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def vote(item, rating="useful"):
    return {"item": str(item), "rating": rating}


def result(task, events):
    return module.summarize({"task": task, "scope": "sample-scope", "events": events})


class ReviewWindowTests(unittest.TestCase):
    def test_skips_and_reposts_cannot_advance_an_incomplete_window(self):
        events = [vote(i) for i in range(9)] + [vote(0), vote(" 0 "), vote(9, "skip")]
        for task in ("role", "contact"):
            self.assertEqual(result(task, events)["reviewed"], 9)
            self.assertFalse(result(task, events)["threshold_met"])
            self.assertTrue(result(task, events + [vote(9, "missed")])["threshold_met"])

    def test_revision_neither_counts_twice_nor_pushes_an_old_item_into_window(self):
        # The first item falls outside the active window even when reviewed again.
        events = [vote(i) for i in range(9)] + [vote(9, "missed"), vote(10, "missed"), vote(0)]
        self.assertFalse(result("role", events)["threshold_met"])
        self.assertTrue(result("role", events + [vote(9)])["threshold_met"])

    def test_smaller_windows_require_every_review_to_pass(self):
        for task, size in (("resume", 5), ("answer", 3)):
            history = [vote(i) for i in range(size)]
            self.assertFalse(result(task, history[:-1])["threshold_met"])
            self.assertTrue(result(task, history)["threshold_met"])
            self.assertFalse(result(task, history + [vote(0, "missed")])["threshold_met"])
            self.assertTrue(result(task, history + [vote(0, "missed"), vote(size)])["threshold_met"])

    def test_failure_reset_discards_old_window_even_without_a_vote(self):
        history = [vote(i) for i in range(12)] + [{"reset": True}, vote("new")]
        self.assertEqual(result("contact", history)["reviewed"], 1)
        self.assertFalse(result("contact", history)["threshold_met"])

    def test_mixed_scopes_and_unrecognized_feedback_fail_closed(self):
        for event in (dict(vote(1), scope="other"), vote(1, "sent"), {"reset": 1}, vote(" ")):
            with self.assertRaises(ValueError):
                result("role", [event])

    def test_cli_returns_counts_only_and_does_not_echo_bad_input(self):
        data = {"task": "answer", "scope": "sample-scope", "events": [vote("private-item")]}
        for payload in (json.dumps(data), "private-item: broken"):
            run = subprocess.run([sys.executable, str(SCRIPT)], input=payload,
                                 text=True, capture_output=True)
            self.assertNotIn("private-item", run.stdout + run.stderr)
            if payload.startswith("{"):
                self.assertEqual(run.returncode, 0)
                self.assertEqual(json.loads(run.stdout)["reviewed"], 1)
            else:
                self.assertNotEqual(run.returncode, 0)
                self.assertEqual(run.stdout, "")
