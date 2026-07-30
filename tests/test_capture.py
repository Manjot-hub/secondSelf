import json
import tempfile
import unittest
from pathlib import Path

from src.capture.capture import capture_input


class CaptureTests(unittest.TestCase):
    def test_capture_note_creates_raw_record(self):
        capture = capture_input(source_type="note", title="Sprint plan", content="Ship phase 0")

        self.assertEqual(capture["source_type"], "note")
        self.assertEqual(capture["title"], "Sprint plan")
        self.assertEqual(capture["content"], "Ship phase 0")
        self.assertEqual(capture["status"], "raw")
        self.assertTrue(capture["id"])
        self.assertTrue(capture["timestamp"])
        self.assertTrue(Path(capture["storage_path"]).exists())

    def test_capture_file_writes_json_record_to_temp_dir(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = Path(tmpdir) / "example.txt"
            file_path.write_text("hello from temp", encoding="utf-8")

            capture = capture_input(
                source_type="file",
                title="Temp file",
                content="",
                file_path=str(file_path),
                base_dir=tmpdir,
            )

            self.assertEqual(capture["source_type"], "file")
            self.assertEqual(capture["file_path"], str(file_path))
            payload = json.loads(Path(capture["storage_path"]).read_text(encoding="utf-8"))
            self.assertEqual(payload["id"], capture["id"])


if __name__ == "__main__":
    unittest.main()
