from pathlib import Path


def list_memory_files(persona_dir: str) -> list[str]:
    base = Path(persona_dir) / "memories"
    return sorted(str(path) for path in base.rglob("*.md"))
