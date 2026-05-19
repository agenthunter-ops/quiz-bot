import hashlib


def normalized_highlight_hash(text: str, source_url: str | None) -> str:
    normalized = " ".join(text.strip().lower().split())
    source = (source_url or "").strip().lower()
    material = f"{normalized}::{source}"
    return hashlib.sha256(material.encode("utf-8")).hexdigest()
