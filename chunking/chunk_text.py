def chunk_text(text):
    """
    Splits text into semantic chunks based on section breaks.
    This avoids mixing multiple policies in one chunk.
    """
    chunks = []

    # Split by double newlines (common in PDFs)
    sections = text.split("\n\n")

    for section in sections:
        clean = section.strip()
        if len(clean) > 80:   # ignore very small noise
            chunks.append(clean)

    return chunks
