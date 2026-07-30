from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.processing.processor import process_all_captures


def main() -> None:
    processed_notes = process_all_captures(base_dir=str(ROOT))
    print(f"Processed {len(processed_notes)} capture(s)")
    for note in processed_notes:
        print(f"- {note['title']} -> {note['category']} | {note['summary']}")


if __name__ == "__main__":
    main()
