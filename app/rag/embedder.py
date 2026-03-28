from sentence_transformers import SentenceTransformer
from app.config import EMBEDDING_MODEL

_model = SentenceTransformer(EMBEDDING_MODEL)


def embed_texts(texts):
    return _model.encode(texts, convert_to_numpy=True)


def embed_query(query: str):
    return _model.encode([query], convert_to_numpy=True)[0]