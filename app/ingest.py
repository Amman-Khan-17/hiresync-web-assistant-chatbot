import os
import faiss
import numpy as np
from app.chunker import chunk_text
from app.embedder import embed_texts
from app.config import KB_PATH, VECTOR_STORE_PATH

def build_vector_store():
    with open(KB_PATH, "r", encoding="utf-8") as f:
        kb_text = f.read()

    chunks = chunk_text(kb_text)
    embeddings = embed_texts(chunks)

    dim = len(embeddings[0])
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings).astype("float32"))

    os.makedirs(os.path.dirname(VECTOR_STORE_PATH), exist_ok=True)
    faiss.write_index(index, VECTOR_STORE_PATH)

    return chunks, index

def load_vector_store(chunks_only=False):
    chunks = None
    with open(KB_PATH, "r", encoding="utf-8") as f:
        chunks = chunk_text(f.read())

    if os.path.exists(VECTOR_STORE_PATH):
        index = faiss.read_index(VECTOR_STORE_PATH)
        return chunks, index
    else:
        return build_vector_store()
