import numpy as np
import faiss
from app.embedder import embed_texts
from app.ingest import load_vector_store
from app.generator import generate_answer

def retrieve(query, k=3):
    chunks, index = load_vector_store()
    query_embedding = np.array(embed_texts(query)).astype("float32").reshape(1, -1)
    distances, indices = index.search(query_embedding, k)
    return [chunks[i] for i in indices[0]]

def answer_query(query):
    retrieved_chunks = retrieve(query)
    return generate_answer(query, retrieved_chunks)
