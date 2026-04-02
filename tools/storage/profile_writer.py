from pathlib import Path


def write_markdown(path: str, content: str) -> None:
    Path(path).write_text(content, encoding="utf-8")
