import os
from pathlib import Path
current_file = Path(__file__).resolve()
final_dir = current_file.parent.parent /"docs_to_text / converted_to_text"
DATA_PATH = os.path.join(os.getcwd(), "data")
DB_PATH = os.path.join(DATA_PATH, "chroma_db")
RAW_DATA_FILE = os.path.join(DATA_PATH, "raw_docs.json")

EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
USE_GEMINI = True 
GOOGLE_API_KEY = "" ## API here
GEMINI_MODEL = "gemini-3-flash-preview"
OLLAMA_BASE_URL = "" ## config based
OLLAMA_MODEL = ""

BM25_WEIGHT = 0.5
VECTOR_WEIGHT = 0.5 ##

DOCS_PATH = final_dir