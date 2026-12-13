import tempfile
import unittest
from pathlib import Path

from coordinator import decide, prepare, retry


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)

    def test_only_layout_retries(self):
        record = prepare(self.folder, "Study")
        self.assertEqual(record["events"], ["design / 1 / ready",
                                             "layout / 1 / timeout",
                                             "layout / 2 / ready"])
        self.assertFalse(list(self.folder.glob("approved-*")))

    def test_timeout_limit(self):
        with self.assertRaises(TimeoutError):
            prepare(self.folder, "Study", 3)
        self.assertFalse((self.folder / "review.json").exists())

    def test_permanent_error(self):
        with self.assertRaises(ValueError):
            retry("design", lambda _: int("bad"), [])

    def test_changed_draft(self):
        rev = prepare(self.folder, "Study")["sha256"]
        (self.folder / "preview.md").write_text("changed")
        with self.assertRaises(ValueError):
            decide(self.folder, "approve", rev)

    def test_rejection(self):
        rev = prepare(self.folder, "Study")["sha256"]
        decide(self.folder, "reject", rev)
        with self.assertRaises(ValueError):
            decide(self.folder, "approve", rev)
        self.assertFalse(list(self.folder.glob("approved-*")))

    def test_exact_approval(self):
        rev = prepare(self.folder, "Study")["sha256"]
        decide(self.folder, "approve", rev)
        self.assertEqual((self.folder / f"approved-{rev}.md").read_bytes(),
                         (self.folder / "preview.md").read_bytes())
        with self.assertRaises(ValueError):
            decide(self.folder, "approve", rev)

