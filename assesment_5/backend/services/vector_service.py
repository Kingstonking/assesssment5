from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import os

from backend.services.doc_service import load_docs, chunk_text

embed_model = SentenceTransformer("all-MiniLM-L6-v2")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS_DIR = os.path.join(BASE_DIR, "docs")

docs_text = load_docs(DOCS_DIR)
doc_chunks = chunk_text(docs_text, chunk_size=250)

embeddings = embed_model.encode(doc_chunks)
embeddings = np.array(embeddings).astype("float32")

dim = embeddings.shape[1]
index = faiss.IndexFlatL2(dim)
index.add(embeddings)


def retrieve_chunks(query: str, top_k: int = 3):
    q_embed = embed_model.encode([query])
    q_embed = np.array(q_embed).astype("float32")

    distances, indices = index.search(q_embed, top_k)

    results = []
    for idx in indices[0]:
        results.append(doc_chunks[idx])

    return results
