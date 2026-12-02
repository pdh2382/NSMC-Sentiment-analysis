def clean_text(text):
    """Preprocess a single review."""
    if not isinstance(text, str):
        return ""

    return text.strip()
