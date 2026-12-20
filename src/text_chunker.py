def chunk_text(text, chunk_size=500, overlap=50):

    if chunk_size <= 0:
        raise ValueError("chunk_size must be a positive integer.")
    if overlap < 0 or overlap  >= chunk_size:
        raise ValueError("Overlap must be between 0 and chunk_size.")

    words = text.split()
    chunks = []

    step = chunk_size - overlap

    for start in range(0, len(words), step):
        chunk = words[start:start + chunk_size]

        if chunk:
            chunks.append("".join(chunk))

        if start + chunk_size >= len(words):
            break
        
    return chunks