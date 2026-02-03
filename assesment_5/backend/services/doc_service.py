import os


def load_docs(folder_path: str):
    text_data = ""

    for f in os.listdir(folder_path):
        full_path = os.path.join(folder_path, f)
        if os.path.isfile(full_path) and f.endswith(".txt"):
            with open(full_path, "r", encoding="utf-8") as file:
                text_data += file.read() + "\n"

    return text_data


def chunk_text(text_data: str, chunk_size: int = 250):
    chunks = []
    start = 0

    while start < len(text_data):
        end = start + chunk_size
        chunks.append(text_data[start:end])
        start = end

    return chunks
