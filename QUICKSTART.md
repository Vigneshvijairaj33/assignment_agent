# Quick Start Guide

## Prerequisites

- Python 3.9 or higher
- pip package manager

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure environment variables in `.env`:
```env
# Get your Groq API key from: https://console.groq.com/keys
GROQ_API_KEY=your_groq_api_key_here

# Gmail SMTP (use App Password, not regular password)
# Generate App Password: https://myaccount.google.com/apppasswords
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_EMAIL=your_email@gmail.com
SMTP_PASSWORD=your_app_password_here
```

## Running the Application

### Windows:
```bash
run.bat
```

### Linux/Mac:
```bash
bash run.sh
```

### Manual Start:

Terminal 1 - Backend:
```bash
cd backend
uvicorn app.main:app --reload --port 8000
```

Terminal 2 - Frontend:
```bash
cd frontend
streamlit run streamlit_app/app.py
```

## Usage

1. Open browser to http://localhost:8501
2. (Optional) Upload reference documents in sidebar
3. Enter assignment topic
4. Enter recipient email
5. Choose to send immediately or schedule
6. Click "Generate & Send"
7. Track status using Task ID

## API Documentation

FastAPI docs available at: http://localhost:8000/docs

## Troubleshooting

### Import Errors
Make sure you're running from the project root directory.

### Email Not Sending
- Use Gmail App Password, not regular password
- Enable 2FA on Gmail account first
- Generate App Password from Google Account settings

### Groq API Errors
- Verify API key is correct
- Check API rate limits
- Ensure model name is correct in config.py

### ChromaDB Errors
- Delete `db/chroma_db` folder and restart
- Ensure write permissions for db directory

## Testing

Run tests:
```bash
pytest tests/
```

## Project Structure

```
mcp-smart-productivity-agent/
├── backend/app/          # FastAPI backend
│   ├── agents/          # LangGraph multi-agent workflow
│   ├── mcp/             # MCP tools
│   ├── rag/             # RAG pipeline (ChromaDB)
│   ├── services/        # Email & file services
│   ├── api/             # API routes
│   └── main.py          # FastAPI app
├── frontend/            # Streamlit UI
├── data/                # Uploads & generated files
├── logs/                # Application logs
└── db/                  # ChromaDB storage
```
