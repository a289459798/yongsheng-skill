from pathlib import Path


def load_chat_text(path: str) -> str:
    return Path(path).read_text(encoding="utf-8")
