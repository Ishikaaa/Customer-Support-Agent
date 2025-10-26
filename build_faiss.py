"""
Build FAISS index from Knowledge Base PDF
Run this script to process the PDF and create the FAISS index
"""

import os
from pathlib import Path

from config.config_file import *
from utils.preprocessing import (
    extract_text_from_pdf,
    chunk_text,
    embed_chunks,
    build_faiss_index,
    save_metadata
)

def ingest(pdf_path, force=False):
    """
    Create FAISS index and metadata from PDF file
    """
    os.makedirs("faiss_index", exist_ok=True)
    if not force and Path(FAISS_INDEX_PATH).exists() and Path(METADATA_PATH).exists():
        print("Index and metadata already exist. Use force=True to rebuild.")
        return

    print("Extracting text from PDF...")
    text = extract_text_from_pdf(pdf_path)
    print(f"Extracted {len(text)} characters.")

    print("Chunking text...")
    chunks = chunk_text(text)
    print(f"Created {len(chunks)} chunks (chunk_size={CHUNK_SIZE}, overlap={CHUNK_OVERLAP}).")

    print("Embedding chunks with Sentence-Transformers...")
    embeddings = embed_chunks(chunks)

    print("Building FAISS index...")
    build_faiss_index(embeddings, FAISS_INDEX_PATH)
    print(f"FAISS index saved to {FAISS_INDEX_PATH}")

    print("Saving metadata...")
    save_metadata(chunks, METADATA_PATH)
    print(f"Metadata saved to {METADATA_PATH}")

if __name__ == "__main__":
    ingest(PDF_FILE)

