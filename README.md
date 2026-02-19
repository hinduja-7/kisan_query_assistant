# AI-Powered Digital Kisan Call Centre (Kisan Call Centre Query Assistant)

An intelligent agricultural helpdesk that answers farmer queries using semantic search and an AI language model. The system works offline using FAISS vector search and can optionally provide online AI-generated answers.

## Features

- **Offline Mode**: Semantic search using FAISS on pre-embedded agricultural Q&A data.
- **Online Mode**: AI-powered answers using IBM Watsonx Granite LLM (simulated if API unavailable).
- **User-Friendly Interface**: Streamlit web app for easy interaction.
- **Modular Design**: Clean, beginner-friendly code structure.

## Project Structure

```
kisan_call_centre/
│
├── data/
│   ├── raw_kcc.csv          # Raw agricultural Q&A data
│   ├── clean_kcc.csv        # Cleaned data
│   └── kcc_qa_pairs.json    # Q&A pairs in JSON format
│
├── embeddings/
│   └── kcc_embeddings.pkl   # Generated embeddings with metadata
│
├── vector_store/
│   ├── faiss.index          # FAISS vector index
│   └── meta.pkl             # Metadata for the index
│
├── services/
│   ├── preprocess_data.py   # Data preprocessing script
│   ├── generate_embeddings.py # Embedding generation
│   ├── search_query.py      # Semantic search functions
│   ├── faiss_index.py       # FAISS index management
│   └── granite_llm.py       # LLM integration
│
├── utils/
│   └── text_cleaning.py     # Text preprocessing utilities
│
├── ui/
│   └── app.py               # Streamlit web interface
│
├── .env                     # Environment variables
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

## Installation

1. Clone or download the project.
2. Navigate to the project directory: `cd kisan_call_centre`
3. Install dependencies: `pip install -r requirements.txt`

## Setup

1. **Preprocess Data**: Run `python services/preprocess_data.py` to clean the data.
2. **Generate Embeddings**: Run `python services/generate_embeddings.py` to create embeddings.
3. **Build FAISS Index**: (This is done automatically in the search module, but ensure embeddings are generated first.)

## How to Run

1. Ensure all setup steps are completed.
2. From the parent directory (`New folder`), run: `& "C:/Users/hindu/OneDrive/Desktop/New folder/.venv/Scripts/python.exe" -m streamlit run kisan_call_centre/ui/app.py`
3. Open the provided URL in your browser.
4. Enter an agricultural question and click "Get Answer".

## Example Queries

- "How to grow tomatoes?"
- "What fertilizer for rice?"
- "Signs of plant diseases?"
- "How to irrigate sugarcane?"

## Dependencies

- streamlit: Web interface
- sentence-transformers: Embedding model
- faiss-cpu: Vector search
- numpy: Numerical operations
- pandas: Data handling
- requests: HTTP requests for LLM
- python-dotenv: Environment variables
- pickle: Data serialization

## Notes

- The system works offline by default.
- For online mode, configure the `.env` file with a valid IBM Watsonx API key.
- If API is unavailable, a simulated response is provided.
- Ensure Python 3.9+ is installed.

## License

This project is for educational purposes.