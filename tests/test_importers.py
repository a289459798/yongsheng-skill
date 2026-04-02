from pathlib import Path

from tools.importers.chat_importer import load_chat_text


def test_load_chat_text(tmp_path: Path) -> None:
    file_path = tmp_path / "chat.txt"
    file_path.write_text("hello", encoding="utf-8")
    assert load_chat_text(str(file_path)) == "hello"
