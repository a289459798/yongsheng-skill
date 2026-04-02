from tools.storage.consent_manager import is_authorized


def test_is_authorized_allows_self_authorized() -> None:
    assert is_authorized("self_authorized") is True
