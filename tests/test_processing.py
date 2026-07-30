import tempfile
import unittest
from pathlib import Path

from src.capture.capture import capture_input
from src.processing.processor import process_capture, process_all_captures


class ProcessingTests(unittest.TestCase):
    def test_process_capture_creates_processed_note(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            raw_dir = Path(tmpdir) / "raw"
            raw_dir.mkdir(parents=True, exist_ok=True)

            raw_capture = capture_input(
                source_type="note",
                title="Project kickoff",
                content="We are implementing the first version of SecondSelf.",
                base_dir=str(raw_dir),
            )

            processed = process_capture(raw_capture, base_dir=tmpdir)

            self.assertEqual(processed["source_capture_id"], raw_capture["id"])
            self.assertIn(processed["category"], {"Projects", "Areas", "Resources", "Archives"})
            self.assertTrue(processed["summary"])
            self.assertTrue(processed["tags"])
            self.assertTrue(processed["embedding"])
            self.assertTrue(Path(processed["wiki_path"]).exists())
            self.assertTrue(Path(processed["metadata_path"]).exists())

    def test_process_all_captures_links_related_notes(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            raw_dir = Path(tmpdir) / "raw"
            raw_dir.mkdir(parents=True, exist_ok=True)

            first = capture_input(
                source_type="note",
                title="Project plan",
                content="We are building a project plan for the SecondSelf implementation.",
                base_dir=str(raw_dir),
            )
            second = capture_input(
                source_type="note",
                title="Project plan review",
                content="We are building a project plan for the SecondSelf implementation again.",
                base_dir=str(raw_dir),
            )

            processed_notes = process_all_captures(base_dir=tmpdir)

            self.assertEqual(len(processed_notes), 2)
            second_note = next(note for note in processed_notes if note["id"] == second["id"])
            self.assertIn(first["id"], second_note["related_note_ids"])


if __name__ == "__main__":
    unittest.main()
