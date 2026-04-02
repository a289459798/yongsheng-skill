from pathlib import Path


def load_relationship(persona_dir: str, counterpart_slug: str) -> str:
    path = Path(persona_dir) / "relationships" / f"{counterpart_slug}.md"
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8")
