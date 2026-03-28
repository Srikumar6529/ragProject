from app.config import DOCS_PATH, CHUNK_SIZE, CHUNK_OVERLAP
from app.rag.loader import load_txt_documents
from app.rag.chunker import chunk_text
from app.rag.embedder import embed_texts
from app.rag.vector_store import build_and_save_index


def index_documents():
    docs = load_txt_documents(DOCS_PATH)

    all_chunks = []
    metadata = []

    for doc in docs:
        chunks = chunk_text(doc["text"], chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP)
        for chunk in chunks:
            all_chunks.append(chunk)
            metadata.append({
                "text": chunk,
                "source": doc["source"]
            })

    embeddings = embed_texts(all_chunks)
    build_and_save_index(embeddings, metadata)

    return {
        "documents_loaded": len(docs),
        "chunks_indexed": len(all_chunks)
    }