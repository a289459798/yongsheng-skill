from pathlib import Path


def list_versions(persona_dir: str) -> list[str]:
    versions_dir = Path(persona_dir) / "versions"
    if not versions_dir.exists():
        return []
    return sorted(path.name for path in versions_dir.iterdir() if path.is_dir())
