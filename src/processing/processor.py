from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


DEFAULT_BASE_DIR = Path(__file__).resolve().parents[2]
DEFAULT_RAW_DIR = DEFAULT_BASE_DIR / "data" / "raw"
DEFAULT_WIKI_DIR = DEFAULT_BASE_DIR / "data" / "wiki"
DEFAULT_METADATA_DIR = DEFAULT_BASE_DIR / "data" / "metadata"


def _ensure_directory(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path


def _classify_category(title: str, content: str) -> str:
    combined = f"{title} {content}".lower()
    if any(keyword in combined for keyword in ["project", "milestone", "plan", "implement", "build"]):
        return "Projects"
    if any(keyword in combined for keyword in ["area", "workflow", "routine", "habit", "review"]):
        return "Areas"
    if any(keyword in combined for keyword in ["resource", "tool", "library", "streamlit", "python"]):
        return "Resources"
    return "Archives"


def _generate_summary(title: str, content: str) -> str:
    cleaned = re.sub(r"\s+", " ", f"{title} {content}").strip()
    if len(cleaned) <= 140:
        return cleaned
    return cleaned[:137].rstrip() + "..."


def _generate_tags(title: str, content: str) -> List[str]:
    combined = f"{title} {content}".lower()
    tags = []
    if "project" in combined or "implement" in combined:
        tags.append("project")
    if "streamlit" in combined or "python" in combined:
        tags.append("tech")
    if "plan" in combined or "milestone" in combined:
        tags.append("planning")
    if not tags:
        tags.append("note")
    return tags


def _build_embedding(title: str, content: str) -> List[float]:
    vectorizer = TfidfVectorizer(stop_words="english")
    texts = [f"{title} {content}"]
    matrix = vectorizer.fit_transform(texts)
    return matrix.toarray()[0].tolist()


def _load_raw_captures(base_dir: Optional[str] = None) -> List[Dict[str, Any]]:
    base = Path(base_dir or DEFAULT_BASE_DIR)
    candidate_dirs = [
        base,
        base / "raw",
        base / "data" / "raw",
        base / "data",
    ]

    captures: List[Dict[str, Any]] = []
    seen_paths = set()

    for raw_dir in candidate_dirs:
        if not raw_dir.exists():
            continue
        for path in sorted(raw_dir.glob("*.json")):
            if path in seen_paths:
                continue
            seen_paths.add(path)
            try:
                payload = json.loads(path.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                continue
            if isinstance(payload, dict) and payload.get("id") and payload.get("source_type"):
                captures.append(payload)

    return captures


def process_capture(raw_capture: Dict[str, Any], base_dir: Optional[str] = None) -> Dict[str, Any]:
    base = Path(base_dir or DEFAULT_BASE_DIR)
    wiki_dir = _ensure_directory(base / "data" / "wiki")
    metadata_dir = _ensure_directory(base / "data" / "metadata")

    title = raw_capture.get("title", "Untitled")
    content = raw_capture.get("content", "")
    category = _classify_category(title, content)
    summary = _generate_summary(title, content)
    tags = _generate_tags(title, content)
    embedding = _build_embedding(title, content)

    processed_id = raw_capture["id"]
    wiki_path = wiki_dir / f"{processed_id}.md"
    metadata_path = metadata_dir / f"{processed_id}.json"

    wiki_content = f"# {title}\n\nCategory: {category}\n\nSummary: {summary}\n\nTags: {', '.join(tags)}\n\nSource: {raw_capture.get('id')}\n"
    wiki_path.write_text(wiki_content, encoding="utf-8")

    metadata_payload = {
        "id": processed_id,
        "source_capture_id": raw_capture["id"],
        "title": title,
        "category": category,
        "summary": summary,
        "tags": tags,
        "embedding": embedding,
        "related_note_ids": [],
        "wiki_path": str(wiki_path),
        "metadata_path": str(metadata_path),
        "status": "processed",
    }
    metadata_path.write_text(json.dumps(metadata_payload, indent=2), encoding="utf-8")

    return metadata_payload


def process_all_captures(base_dir: Optional[str] = None) -> List[Dict[str, Any]]:
    base = Path(base_dir or DEFAULT_BASE_DIR)
    captures = _load_raw_captures(str(base))
    processed_notes = []

    for capture in captures:
        processed_notes.append(process_capture(capture, base_dir=str(base)))

    if len(processed_notes) > 1:
        texts = [f"{note['title']} {note['summary']}" for note in processed_notes]
        vectorizer = TfidfVectorizer(stop_words="english")
        matrix = vectorizer.fit_transform(texts)
        similarity_matrix = cosine_similarity(matrix)

        for index, note in enumerate(processed_notes):
            related_ids = []
            for other_index, other_note in enumerate(processed_notes):
                if index == other_index:
                    continue
                similarity_score = similarity_matrix[index][other_index]
                if similarity_score >= 0.2:
                    related_ids.append(other_note["id"])
            note["related_note_ids"] = related_ids
            metadata_path = Path(note["metadata_path"])
            metadata_path.write_text(json.dumps(note, indent=2), encoding="utf-8")

    return processed_notes


if __name__ == "__main__":
    processed_notes = process_all_captures()
    print(f"Processed {len(processed_notes)} captures")
