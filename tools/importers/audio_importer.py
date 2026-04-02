from pathlib import Path


def load_audio_manifest(path: str) -> dict:
    audio_path = Path(path)
    return {"path": str(audio_path), "exists": audio_path.exists()}
