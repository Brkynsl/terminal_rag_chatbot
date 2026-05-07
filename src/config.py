import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Model Konfigürasyonları
EMBEDDING_MODEL_NAME = "BAAI/bge-m3" # veya "intfloat/multilingual-e5-large"
VECTOR_DB_PATH = "db/faiss_index"
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# LLM Seçimi (varsayılan)
DEFAULT_LLM = "groq" # veya "openai"
OPENAI_MODEL = "gpt-3.5-turbo"
GROQ_MODEL = "llama3-70b-8192"
