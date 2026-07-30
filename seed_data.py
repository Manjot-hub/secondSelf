import json
from pathlib import Path

from src.capture.capture import capture_input


ROOT = Path(__file__).resolve().parent


def seed_sample_captures() -> list[dict]:
    with (ROOT / "sample_captures.json").open("r", encoding="utf-8") as handle:
        items = json.load(handle)

    created = []
    for item in items:
        capture = capture_input(
            source_type=item["source_type"],
            title=item["title"],
            content=item["content"],
            base_dir=str(ROOT / "data" / "raw"),
        )
        created.append(capture)

    return created


if __name__ == "__main__":
    seed_sample_captures()
    print("Seeded sample captures")
