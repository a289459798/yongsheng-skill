def rewrite_in_style(text: str, signature_phrases: list[str]) -> str:
    if not signature_phrases:
        return text
    return f"{signature_phrases[0]}，{text}"
