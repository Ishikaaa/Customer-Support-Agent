# IT Support Assistant - System Design Document

## Overview
An AI-powered IT support assistant that helps resolve customer tickets by searching through a knowledge base and generating intelligent, structured responses using Google Gemini AI. The system uses semantic search with FAISS for retrieving relevant knowledge base snippets and provides feedback collection for continuous improvement.

---

## Architecture

### System Components

```
┌─────────────────┐
│   User Input    │ (Ticket ID)
└────────┬────────┘
         │
         ▼
┌─────────────────┐      ┌──────────────┐
│  tickets_db.py  │      │  kb_ingest.py │
│  (Get Ticket)   │      │  (FAISS Index)│
└────────┬────────┘      └───────┬───────┘
         │                       │
         ▼                       ▼
┌─────────────────────────────────────────┐
│          app.py                        │
│  ┌─────────────────────────────────┐   │
│  │ 1. Search FAISS                 │   │
│  │    - Get ticket details         │   │
│  │    - Generate embeddings        │   │
│  │    - Retrieve top-K chunks      │   │
│  └─────────────────────────────────┘   │
│  ┌─────────────────────────────────┐   │
│  │ 2. Generate AI Response         │   │
│  │    - Format prompt               │   │
│  │    - Call Gemini API             │   │
│  │    - Structured output          │   │
│  └─────────────────────────────────┘   │
│  ┌─────────────────────────────────┐   │
│  │ 3. Collect Feedback             │   │
│  │    - Rating (1-5)              │   │
│  │    - User feedback              │   │
│  └─────────────────────────────────┘   │
│  ┌─────────────────────────────────┐   │
│  │ 4. Save to Excel                │   │
│  │    - Log all interaction data    │   │
│  └─────────────────────────────────┘   │
└─────────────────────────────────────────┘
         │
         ▼
┌─────────────────┐
│  Gemini AI      │
│  (Generate      │
│   Response)     │
└─────────────────┘
```

---

## Data Flow

### 1. Knowledge Base Ingestion (Setup Phase)
```
PDF → Extract Text → Chunking → Embeddings → FAISS Index
```

### 2. Query Processing (Runtime)
```
Ticket → Query Formation → FAISS Search → KB Snippets
                                         ↓
                                    Gemini AI
                                         ↓
                                    Structured Response
```

### 3. Feedback Collection
```
Response → User Rating (1-5) → Optional Feedback → Excel Log
```

---

## File Structure

```
Xactly_C/
│
├── app.py                    # Main application logic
├── kb_ingest.py             # Knowledge base ingestion
├── tickets_db.py            # Ticket database (dummy)
├── config.py                # Centralized configuration
├── .env                     # API keys (secure)
├── requirements.txt         # Dependencies
├── DESIGN.md               # This document
│
├── Knowledge_Base.pdf       # Source knowledge base
├── feedback_log.xlsx        # User feedback logs
│
└── data/                    # Generated data
    ├── faiss_index.bin      # FAISS vector index
    └── faiss_meta.pkl       # Metadata (chunks)
```

---

## Core Modules

### 1. `app.py` - Main Application
**Responsibilities:**
- Ticket lookup and query formation
- FAISS semantic search for relevant KB chunks
- Integration with Gemini AI for answer generation
- User feedback collection
- Excel logging of all interactions

**Key Functions:**
- `load_embedding_model()` - Load sentence transformer
- `search_faiss()` - Search knowledge base
- `synthesize_answer_with_gemini()` - Generate AI response
- `fallback_answer()` - Generate response without AI
- `save_feedback_to_excel()` - Log feedback to Excel
- `main()` - Main loop for continuous interactions

**Input:** Ticket ID  
**Output:** Structured response + Excel log

---

### 2. `kb_ingest.py` - Knowledge Base Processing
**Responsibilities:**
- Extract text from PDF
- Chunk text into overlapping segments
- Generate embeddings using sentence transformers
- Build and save FAISS index
- Store metadata for retrieval

**Key Functions:**
- `extract_text_from_pdf()` - Extract text from PDF
- `chunk_text()` - Split text into chunks
- `embed_chunks()` - Generate embeddings
- `build_faiss_index()` - Create FAISS index
- `save_metadata()` - Save chunk metadata
- `load_faiss_and_meta()` - Load index and metadata
- `ingest()` - Complete ingestion pipeline

**Input:** PDF file  
**Output:** FAISS index + metadata files

---

### 3. `config.py` - Configuration
**Purpose:**
Centralized configuration for all modules

**Configuration Categories:**
- **Gemini API:** Model, temperature, max tokens, API key
- **Embeddings:** Model name for sentence transformer
- **Chunking:** Size, overlap parameters
- **Search:** Top-K results
- **Paths:** FAISS index, metadata, Excel log
- **Files:** PDF source file

---

### 4. `tickets_db.py` - Ticket Storage
**Purpose:**
Dummy ticket database for demonstration

**Current Tickets:**
- TKT-101: Login issues with employee portal
- TKT-102: VPN disconnection issues
- TKT-103: Outlook mail reception problems

---

## Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Vector Search** | FAISS | Fast similarity search for KB chunks |
| **Embeddings** | sentence-transformers | Generate text embeddings |
| **AI Model** | Google Gemini 2.0 Flash | Generate structured responses |
| **PDF Processing** | PyPDF2 | Extract text from knowledge base PDF |
| **Data Storage** | pandas + openpyxl | Store feedback logs in Excel |
| **Config Management** | python-dotenv | Secure API key management |

---

## Configuration Parameters

### From `config.py`:

**Gemini AI:**
- Model: `gemini-2.0-flash-exp`
- Temperature: `0.1` (focused responses)
- Max Tokens: `800`

**Embeddings:**
- Model: `all-MiniLM-L6-v2`
- Balance between accuracy and speed

**Chunking:**
- Size: `1800` characters (~300-500 tokens)
- Overlap: `200` characters

**Search:**
- Top-K: `5` (retrieve top 5 relevant chunks)

---

## User Workflow

### 1. Setup Phase (One-time)
```bash
# Install dependencies
pip install -r requirements.txt

# Run knowledge base ingestion
python kb_ingest.py
```
**Output:** `data/faiss_index.bin` and `data/faiss_meta.pkl`

### 2. Runtime (Continuous)
```bash
# Start the application
python app.py
```

**Interactions:**
1. User enters ticket ID
2. System retrieves ticket details
3. FAISS searches for relevant KB chunks
4. Gemini generates structured response
5. User rates response (1-5)
6. User provides optional feedback
7. All data logged to Excel
8. Loop continues for next ticket

### 3. Exit
```
Enter 'quit' to exit the application
```

---

## Response Format

The AI generates responses in this structured format:

```
## Summary
[Brief overview of the issue]

## Root Causes
• [Potential cause #1]
• [Potential cause #2]
[Additional causes if applicable]

## Solution Steps
1. [First step from knowledge base]
2. [Second step from knowledge base]
3. [Additional steps]
```

---

## Feedback Collection

### Excel Log Structure (`feedback_log.xlsx`):

| Column | Description |
|--------|-------------|
| Connection Time | Timestamp of interaction |
| Ticket Number | Ticket ID |
| Ticket Short Description | Brief description |
| Gemini Generated Answer | AI-generated response |
| User Rating | 1-5 rating (5=best, 1=bad) |
| User Feedback | Optional user comments |

---

## Error Handling

### Fallback Mechanism:
If Gemini API fails:
- System uses `fallback_answer()` function
- Provides KB snippets with basic structured response
- Error logged but user still gets help

### Try-Except Blocks:
- FAISS search errors → Skip iteration
- Gemini API errors → Use fallback
- File I/O errors → Log and continue

---

## Security

### API Key Management:
- API keys stored in `.env` file
- `.env` is gitignored (not committed)
- Loaded using `python-dotenv`
- Config reads from environment variables

### Data Privacy:
- No sensitive data in logs
- Local file storage only
- No external data transmission except to Gemini API

---

## Scalability Considerations

### Current Limitations:
- In-memory FAISS index (suitable for small-medium KBs)
- Single-threaded processing
- Local Excel file storage

### Future Enhancements:
- Database storage for tickets
- Batch processing for multiple queries
- Cloud storage for indices
- User authentication
- Analytics dashboard
- Multi-user support

---

## Performance Metrics

**Expected Performance:**
- Ticket processing: < 5 seconds
- FAISS search: < 1 second
- Gemini response generation: 2-4 seconds
- Feedback collection: User-dependent

**Resource Usage:**
- Memory: ~200-500 MB (model loading)
- Disk: ~50-100 MB (FAISS index + data)
- Network: API calls to Gemini (minimal)

---

## Testing Strategy

### Manual Testing:
1. Run knowledge base ingestion
2. Test with sample tickets (TKT-101, TKT-102, TKT-103)
3. Verify Excel logging
4. Test error handling (disconnect API)
5. Verify fallback mechanism

### Test Cases:
- Valid ticket ID → Should generate response
- Invalid ticket ID → Should show error message
- API failure → Should use fallback
- Rating input validation → Should enforce 1-5 range
- Feedback collection → Should save to Excel

---

## Maintenance

### Regular Tasks:
1. Update knowledge base PDF as needed
2. Re-run `kb_ingest.py` after KB updates
3. Monitor Excel log for user feedback
4. Review and improve prompts based on ratings
5. Update dependencies periodically

### Configuration Updates:
- Modify `config.py` for tuning parameters
- Update `.env` for API key changes
- Adjust chunk sizes for different document types

---

## Future Enhancements

1. **Advanced Search:**
   - Multi-query search
   - Hybrid search (keyword + semantic)
   - Re-ranking mechanism

2. **Analytics:**
   - User satisfaction trends
   - Common issue patterns
   - Response quality metrics

3. **Integration:**
   - Real ticket system (Jira, ServiceNow)
   - Email integration
   - Slack/Teams bot

4. **UI Improvements:**
   - Web interface
   - REST API endpoints
   - Real-time chat interface

5. **ML Improvements:**
   - Fine-tuned models for specific domain
   - Custom embedding models
   - Better chunking strategies

---

## Conclusion

This IT Support Assistant is a production-ready system that combines:
- **Semantic Search** (FAISS) for fast KB retrieval
- **AI-Powered Responses** (Gemini) for intelligent answers
- **Feedback Loop** for continuous improvement
- **Structured Output** for consistent user experience
- **Secure Configuration** for API management
- **Comprehensive Logging** for analytics

The system is designed to be modular, maintainable, and scalable for real-world IT support scenarios.

