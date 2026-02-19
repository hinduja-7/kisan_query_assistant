from sentence_transformers import SentenceTransformer
from services.faiss_index import load_index
import sys
sys.path.append('.')
from utils.text_cleaning import preprocess_question

# Load model and index once
model = SentenceTransformer('all-MiniLM-L6-v2')
index, meta = load_index()

def search_top_k(query, k=5):
    """
    Searches for the top k similar questions using FAISS.
    Returns a list of dictionaries with question, answer, and distance.
    """
    query_clean = preprocess_question(query)
    query_embedding = model.encode([query_clean])
    distances, indices = index.search(query_embedding, k)

    results = []
    for i in range(k):
        idx = indices[0][i]
        results.append({
            'question': meta[idx]['question'],
            'answer': meta[idx]['answer'],
            'distance': distances[0][i]
        })
    return results

def get_offline_answer(query):
    """
    Gets the best offline answer for the query.
    """
    results = search_top_k(query, k=1)
    if results:
        return results[0]['answer']
    return "No relevant answer found in the database."