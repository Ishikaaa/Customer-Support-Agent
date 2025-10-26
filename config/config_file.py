import os
from dotenv import load_dotenv

load_dotenv()

# Gemini API Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")  # Load API key from .env file
GEMINI_MODEL = "gemini-2.0-flash-exp"  # Gemini model to use
GEMINI_TEMPERATURE = 0.1  # Temperature for response generation
GEMINI_MAX_TOKENS = 800  # Maximum tokens in response

# Embedding Model Configuration
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"  # Sentence transformer model for embeddings

# Chunking Configuration
CHUNK_SIZE = 1800  # Characters per chunk (~300-500 tokens)
CHUNK_OVERLAP = 200  # Character overlap between chunks

# FAISS Index Paths
FAISS_INDEX_PATH = "faiss_index/faiss_index.bin"  # Path to FAISS index file
METADATA_PATH = "faiss_index/faiss_meta.pkl"  # Path to metadata file

# Search Configuration
TOP_K = 5  # Number of top results to retrieve from FAISS

# Excel Log File
EXCEL_LOG_FILE = "feedback/feedback_log.xlsx"  # Excel file to store feedback

# PDF File
PDF_FILE = "data/Knowledge_Base.pdf"  # Knowledge base PDF file
