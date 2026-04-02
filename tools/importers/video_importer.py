from pathlib import Path


def load_video_manifest(path: str) -> dict:
    video_path = Path(path)
    return {"path": str(video_path), "exists": video_path.exists()}
