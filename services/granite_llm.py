import os
from dotenv import load_dotenv
import requests

load_dotenv()

# Placeholder for IBM Watsonx Granite API
API_KEY = os.getenv('WATSONX_API_KEY')
API_URL = 'https://api.us-south.assistant.watson.cloud.ibm.com/instances/your-instance-id/v2/assistants/your-assistant-id/message'  # Replace with actual URL

def generate_online_answer(query, context):
    """
    Generates an online answer using IBM Watsonx Granite LLM.
    If API is not available, returns a simulated response.
    """
    if not API_KEY:
        return simulate_llm_response(query, context)

    # Prepare the prompt
    prompt = f"Context: {context}\nQuestion: {query}\nProvide a helpful answer:"

    # API call (placeholder, adjust based on actual API)
    headers = {
        'Authorization': f'Bearer {API_KEY}',
        'Content-Type': 'application/json'
    }
    payload = {
        'input': {'text': prompt}
    }

    try:
        response = requests.post(API_URL, json=payload, headers=headers, timeout=10)
        if response.status_code == 200:
            # Assuming the response has 'output' with 'text'
            return response.json().get('output', {}).get('text', 'API response error')
        else:
            return simulate_llm_response(query, context)
    except Exception as e:
        print(f"API call failed: {e}")
        return simulate_llm_response(query, context)

def simulate_llm_response(query, context):
    """
    Simulates an LLM response when API is unavailable.
    """
    return f"Simulated AI Answer: Based on the provided context '{context[:100]}...', the answer to '{query}' is a helpful response generated offline."