
import os
from dotenv import load_dotenv

load_dotenv()

APP_TITLE = "Stateful Conversational Agent"

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

MODEL_NAME = "openai/gpt-oss-120b"

DATABASE_PATH = "database/chat_history.db"

CHROMA_PATH = "database/chroma_db"

COLLECTION_NAME = "user_memory"
