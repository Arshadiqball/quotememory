"""quotememory — store the quote and the pointer, never a paraphrase."""
from __future__ import annotations


def save(quote: str, file: str, start: int, end: int) -> dict:
    if not quote.strip() or not file.strip():
        raise ValueError("quote and file required")
    if end <= start or start < 0:
        raise ValueError("invalid offsets")
    return {"quote": quote.strip(), "file": file, "start": start, "end": end}


def reject_paraphrase(payload: dict) -> dict:
    if "paraphrase" in payload:
        raise ValueError("paraphrases are not stored")
    return save(payload["quote"], payload["file"], payload["start"], payload["end"])
