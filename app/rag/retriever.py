from app.rag.embedder import embed_query
from app.rag.vector_store import load_index_and_metadata


def retrieve(query: str, top_k: int = 3):
    index, metadata = load_index_and_metadata()
    query_vector = embed_query(query).astype("float32").reshape(1, -1)

    distances, indices = index.search(query_vector, top_k)

    results = []
    for score, idx in zip(distances[0], indices[0]):
        if idx < len(metadata):
            item = metadata[idx]
            results.append({
                "text": item["text"],
                "source": item["source"],
                "score": float(score)
            })

    return results