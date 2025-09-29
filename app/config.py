import os
from dotenv import load_dotenv

load_dotenv()

# Gemini API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Gemini Model (must include "models/")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "models/gemini-1.5-flash")

# Paths
KB_PATH = os.path.join("data", "hiresync_kb.md")
VECTOR_STORE_PATH = os.path.join("vector_store", "faiss_index")
