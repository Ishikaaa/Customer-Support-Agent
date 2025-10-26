# IT Support Assistant

AI-powered IT support assistant that helps resolve customer tickets by searching through a knowledge base and generating intelligent, structured responses using Google Gemini AI.

## 📁 Project Structure

```
Xactly_C/
├── main.py                    # Main application pipeline
├── build_faiss.py             # Build FAISS index from PDF
├── tickets_db.py              # Ticket database
├── requirements.txt           # Dependencies
├── .env                       # API keys (secure)
│
├── config/
│   ├── config_file.py        # Configuration settings
│   └── __init__.py
│
├── utils/
│   ├── preprocessing.py      # Text extraction, chunking, cleaning
│   └── __init__.py
│
└── data/                      # Generated data (ignored in git)
    ├── faiss_index.bin
    └── faiss_meta.pkl
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Setup Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

### 3. Build FAISS Index

Process the knowledge base PDF and create the search index:

```bash
python build_faiss.py
```

This will:
- Extract text from `Knowledge_Base.pdf`
- Chunk the text into overlapping segments
- Generate embeddings using sentence transformers
- Build and save the FAISS index

**Output:** `data/faiss_index.bin` and `data/faiss_meta.pkl`

### 4. Run the Application

```bash
python main.py
```

Enter ticket IDs to get AI-powered responses!

## 📋 Usage

1. Start the application: `python main.py`
2. Enter a ticket ID (e.g., `TKT-101`)
3. System searches knowledge base for relevant content
4. Gemini generates structured response
5. Rate the response (1-5)
6. Provide optional feedback
7. Continue with next ticket or type `quit` to exit

## 🎯 Available Tickets

- **TKT-101**: Login issues with employee portal
- **TKT-102**: VPN disconnection problems
- **TKT-103**: Outlook mail reception issues

## 📊 Feedback Logs

All interactions are logged to `feedback_log.xlsx`:
- Connection Time
- Ticket Number
- Short Description
- Generated Answer
- User Rating (1-5)
- User Feedback

## ⚙️ Configuration

Edit `config/config_file.py` to customize:

- **Gemini Settings**: Model, temperature, max tokens
- **Embedding Model**: sentence-transformer model
- **Chunking**: Size and overlap parameters
- **Search**: Top-K results
- **Paths**: File locations

## 🔧 Dependencies

- `faiss-cpu` - Vector search
- `sentence-transformers` - Text embeddings
- `google-generativeai` - Gemini AI
- `PyPDF2` - PDF processing
- `pandas` - Data handling
- `openpyxl` - Excel operations
- `python-dotenv` - Environment variables

## 📖 Documentation

- **[DOCUMENTATION.md](DOCUMENTATION.md)** - Complete API reference, configuration, and troubleshooting guide
- **[DESIGN.md](DESIGN.md)** - System architecture and design details

For detailed documentation, setup instructions, and API reference, see **[DOCUMENTATION.md](DOCUMENTATION.md)**.

## 🔒 Security

- API keys stored in `.env` file (not committed to git)
- `.gitignore` configured to exclude sensitive files
- Local data storage only

## 🧪 Testing

Test with sample tickets:
```bash
python main.py
# Enter: TKT-101, TKT-102, or TKT-103
```

## 📝 Maintenance

### Update Knowledge Base
1. Replace `Knowledge_Base.pdf`
2. Run `python build_faiss.py`
3. Existing index will be updated

### Review Feedback
- Open `feedback_log.xlsx` to see user ratings and feedback
- Use insights to improve knowledge base and prompts

## 🚧 Future Enhancements

- Web interface
- Real-time chat
- Analytics dashboard
- Integration with real ticket systems
- Multi-language support

## 📞 Support

For issues or questions, refer to the code comments or `DESIGN.md` for detailed architecture documentation.

