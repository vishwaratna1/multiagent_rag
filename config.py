from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL = "llama-3.1-8b-instant"
EMBED_MODEL_NAME = "all-MiniLM-L6-v2"
DB_PATH = "memory.db"
CHROMA_PATH = "./chroma_db"
COLLECTION_NAME = "docs"
TOP_K = 3
HISTORY_WINDOW = 6
