def clean_text(text):
    """
    Cleans the input text by stripping whitespace and converting to lowercase.
    """
    if isinstance(text, str):
        return text.strip().lower()
    return text

def preprocess_question(question):
    """
    Preprocesses a question text for better embedding.
    """
    return clean_text(question)

def preprocess_answer(answer):
    """
    Preprocesses an answer text.
    """
    return clean_text(answer)