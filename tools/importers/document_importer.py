from pathlib import Path


def load_document_text(path: str) -> str:
    return Path(path).read_text(encoding="utf-8")
