import sys
sys.path.append('.')
from services.faiss_index import build_index, save_index
import pickle

def build_faiss_index():
    """
    Builds the FAISS index from the generated embeddings.
    """
    # Load embeddings
    with open('embeddings/kcc_embeddings.pkl', 'rb') as f:
        embeddings_data = pickle.load(f)

    # Build index
    index, meta = build_index(embeddings_data)

    # Save index
    save_index(index, meta)

    print("FAISS index built and saved to vector_store/")

if __name__ == "__main__":
    build_faiss_index()