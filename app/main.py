from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.capture.capture import capture_input


def main() -> None:
    if len(sys.argv) < 3:
        print("Usage: python app/main.py <note|link|file> <title> [content]")
        return

    source_type = sys.argv[1]
    title = sys.argv[2]
    content = " ".join(sys.argv[3:]) if len(sys.argv) > 3 else ""

    capture = capture_input(source_type=source_type, title=title, content=content)
    print(f"Captured {source_type}: {capture['id']}")
    print(f"Stored at: {capture['storage_path']}")


if __name__ == "__main__":
    main()
