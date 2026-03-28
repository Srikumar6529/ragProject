import os
import faiss
import numpy as np
from app.config import FAISS_INDEX_PATH, FAISS_METADATA_PATH


def build_and_save_index(embeddings: np.ndarray, metadata: list):
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings.astype("float32"))

    os.makedirs(os.path.dirname(FAISS_INDEX_PATH), exist_ok=True)
    faiss.write_index(index, FAISS_INDEX_PATH)
    np.save(FAISS_METADATA_PATH, np.array(metadata, dtype=object))


def load_index_and_metadata():
    index = faiss.read_index(FAISS_INDEX_PATH)
    metadata = np.load(FAISS_METADATA_PATH, allow_pickle=True).tolist()
    return index, metadata