from sentence_transformers import SentenceTransformer

_model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_texts(texts):
    if isinstance(texts, str):
        return _model.encode([texts]).tolist()[0]
    return _model.encode(texts).tolist()
