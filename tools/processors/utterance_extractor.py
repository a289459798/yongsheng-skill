def extract_signature_phrases(text: str) -> list[str]:
    phrases = []
    for candidate in ["先别急", "慢慢来", "说白了", "其实"]:
        if candidate in text:
            phrases.append(candidate)
    return phrases
