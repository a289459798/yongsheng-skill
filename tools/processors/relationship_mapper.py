def build_relationship_summary(counterpart_name: str, notes: list[str]) -> str:
    summary = f"Relationship with {counterpart_name}: "
    return summary + "；".join(notes)
