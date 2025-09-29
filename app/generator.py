# app/generator.py
# Use the correct, modern import style for the new SDK
from google import genai 
from app.config import GEMINI_API_KEY, GEMINI_MODEL

# 1. Initialize the client using the API key
# The new SDK often uses the Client class
client = genai.Client(api_key=GEMINI_API_KEY) 

def generate_answer(query, context_chunks):
    context = "\n\n".join(context_chunks)
    prompt = f"""
You are HireSync's Navigation Assistant. Use the following knowledge base context to answer user queries clearly.

Context:
{context}

User Query: {query}

Answer:
"""
    # 2. Call generate_content on the client's models module
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    return response.text