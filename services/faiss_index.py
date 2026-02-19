import faiss
import numpy as np
import pickle
import os

def build_index(embeddings_data):
    """
    Builds a FAISS index from the embeddings data.
    Returns the index and the metadata.
    """
    # Extract embeddings
    embeddings = np.array([item['embedding'] for item in embeddings_data])
    dimension = embeddings.shape[1]

    # Create FAISS index
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    return index, embeddings_data

def save_index(index, meta, index_path=None, meta_path=None):
    """
    Saves the FAISS index and metadata to files.
    """
    if index_path is None:
        index_path = os.path.join(os.path.dirname(__file__), '..', 'vector_store', 'faiss.index')
    if meta_path is None:
        meta_path = os.path.join(os.path.dirname(__file__), '..', 'vector_store', 'meta.pkl')
    faiss.write_index(index, index_path)
    with open(meta_path, 'wb') as f:
        pickle.dump(meta, f)
    print(f"Index saved to {index_path} and meta to {meta_path}")

def load_index(index_path=None, meta_path=None):
    """
    Loads the FAISS index and metadata from files.
    """
    if index_path is None:
        index_path = os.path.join(os.path.dirname(__file__), '..', 'vector_store', 'faiss.index')
    if meta_path is None:
        meta_path = os.path.join(os.path.dirname(__file__), '..', 'vector_store', 'meta.pkl')
    index = faiss.read_index(index_path)
    with open(meta_path, 'rb') as f:
        meta = pickle.load(f)
    return index, meta