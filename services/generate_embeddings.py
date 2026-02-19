from sentence_transformers import SentenceTransformer
import json
import pickle
import sys
sys.path.append('.')
from utils.text_cleaning import preprocess_question

def generate_embeddings():
    """
    Generates embeddings for the questions using SentenceTransformer model.
    Saves the embeddings along with metadata (question and answer) to a pickle file.
    """
    # Load the model
    model = SentenceTransformer('all-MiniLM-L6-v2')

    # Load Q&A pairs
    with open('data/kcc_qa_pairs.json', 'r') as f:
        qa_pairs = json.load(f)

    # Generate embeddings
    embeddings_data = []
    for pair in qa_pairs:
        question = preprocess_question(pair['Question'])
        embedding = model.encode(question)
        embeddings_data.append({
            'question': question,
            'answer': pair['Answer'],
            'embedding': embedding
        })

    # Save to pickle
    with open('embeddings/kcc_embeddings.pkl', 'wb') as f:
        pickle.dump(embeddings_data, f)

    print("Embeddings generated and saved to embeddings/kcc_embeddings.pkl")

if __name__ == "__main__":
    generate_embeddings()