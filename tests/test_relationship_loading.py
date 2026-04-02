from tools.runtime.relationship_loader import load_relationship


def test_load_relationship_reads_existing_markdown() -> None:
    content = load_relationship("personas/sample-echo", "you")
    assert "close_friend" in content
