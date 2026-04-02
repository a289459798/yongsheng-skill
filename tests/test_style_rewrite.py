from tools.runtime.style_renderer import rewrite_in_style


def test_rewrite_in_style_uses_signature_phrase() -> None:
    text = rewrite_in_style("我们慢慢拆。", ["先别急"])
    assert text.startswith("先别急")
