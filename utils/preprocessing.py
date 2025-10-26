import PyPDF2
import os
import pickle
import faiss
from sentence_transformers import SentenceTransformer

from config.config_file import *

def extract_text_from_pdf(pdf_path):
    """
    Extract text from all pages of a PDF using PyPDF2
    """
    text_parts = []
    with open(pdf_path, "rb") as fh:
        reader = PyPDF2.PdfReader(fh)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text_parts.append(page_text)
    return "\n".join(text_parts)

def chunk_text(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    """
    Chunk text into overlapping character chunks
    """
    chunks = []
    start = 0
    text_len = len(text)
    while start < text_len:
        end = start + chunk_size
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        start = max(start + chunk_size - overlap, end)  # move window forward
    return chunks

def clean_text(text):
    """
    Clean and normalize text
    """
    # Remove extra whitespace
    text = " ".join(text.split())
    # Remove special characters if needed
    # Add more cleaning logic here as needed
    return text

def embed_chunks(chunks, model_name=EMBEDDING_MODEL_NAME):
    """
    Generate embeddings for text chunks using sentence transformer
    """
    model = SentenceTransformer(model_name)
    embeddings = model.encode(chunks, show_progress_bar=True, convert_to_numpy=True)
    return embeddings

def save_metadata(chunks, metadata_path=METADATA_PATH):
    """
    Save chunk text and metadata to pickle file
    """
    meta = [{"text": c} for c in chunks]
    os.makedirs(os.path.dirname(metadata_path), exist_ok=True)
    with open(metadata_path, "wb") as fh:
        pickle.dump(meta, fh)

def load_metadata(metadata_path=METADATA_PATH):
    """
    Load metadata from pickle file
    """
    with open(metadata_path, "rb") as fh:
        meta = pickle.load(fh)
    return meta

def build_faiss_index(embeddings, faiss_index_path=FAISS_INDEX_PATH):
    """
    Build and save FAISS index from embeddings
    """
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)
    faiss.write_index(index, faiss_index_path)
    return index

def load_faiss_index(faiss_index_path=FAISS_INDEX_PATH):
    """
    Load FAISS index from file
    """
    index = faiss.read_index(faiss_index_path)
    return index
