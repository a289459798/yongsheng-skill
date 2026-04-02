from datetime import datetime


def build_audit_entry(action: str, actor: str) -> dict:
    return {"action": action, "actor": actor, "timestamp": datetime.utcnow().isoformat()}
