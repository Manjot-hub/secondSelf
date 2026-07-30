from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Optional
from uuid import uuid4


DEFAULT_BASE_DIR = Path(__file__).resolve().parents[2]
DEFAULT_RAW_DIR = DEFAULT_BASE_DIR / "data" / "raw"


def _ensure_directory(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path


def capture_input(
    source_type: str,
    title: str,
    content: str,
    file_path: Optional[str] = None,
    base_dir: Optional[str] = None,
) -> Dict[str, Any]:
    if not source_type:
        raise ValueError("source_type is required")
    if not title:
        raise ValueError("title is required")

    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    capture_id = str(uuid4())

    raw_dir = Path(base_dir or DEFAULT_RAW_DIR)
    if not raw_dir.exists():
        raw_dir = _ensure_directory(raw_dir)

    storage_path = raw_dir / f"{capture_id}.json"

    payload = {
        "id": capture_id,
        "timestamp": timestamp,
        "source_type": source_type,
        "title": title,
        "content": content,
        "file_path": file_path,
        "tags": [],
        "status": "raw",
    }

    storage_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    payload["storage_path"] = str(storage_path)
    return payload
