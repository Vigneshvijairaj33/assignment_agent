# 🤖 MCP Smart Productivity Agent

An AI-powered multi-agent system that generates educational assignments using LLMs, enhances them with RAG (Retrieval-Augmented Generation), applies safety guardrails, converts to PDF/DOCX, and automatically schedules and sends via email.

---

## 📋 Table of Contents

- [Features](#-features)
- [Quick Start](#-quick-start)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Running the Application](#-running-the-application)
- [Usage Guide](#-usage-guide)
- [Architecture](#-architecture)
- [API Documentation](#-api-documentation)
- [Troubleshooting](#-troubleshooting)
- [Project Structure](#-project-structure)
- [Technology Stack](#-technology-stack)

---

## ✨ Features

### Core Capabilities
- **AI Content Generation**: Uses Groq LLM (Llama 3.3 70B) for high-quality assignment creation
- **RAG Enhancement**: Upload reference documents (PDF/TXT) to enhance content with relevant context
- **Multi-Agent Workflow**: 7 specialized agents orchestrated by LangGraph
- **Content Safety**: Automated guardrails for quality and safety validation
- **File Generation**: Export to PDF or DOCX with professional formatting
- **Email Automation**: SMTP integration with Gmail for automatic delivery
- **Task Scheduling**: Schedule assignments for future delivery
- **Status Tracking**: Real-time monitoring of task execution
- **REST API**: FastAPI backend with auto-generated documentation
- **Interactive UI**: Clean Streamlit interface for easy interaction

### Multi-Agent System
1. **Intent Agent** - Parses and validates user input
2. **RAG Agent** - Retrieves relevant context from uploaded documents
3. **Content Agent** - Generates assignment using LLM
4. **Guardrail Agent** - Validates content safety and quality
5. **File Agent** - Converts content to PDF/DOCX
6. **Scheduler Agent** - Schedules or prepares for immediate send
7. **Communication Agent** - Sends email with attachment

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9 or higher
- Groq API Key (FREE from https://console.groq.com/keys)
- Gmail account with App Password

### 3-Step Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure .env file (see Configuration section)
# Edit .env with your API keys

# 3. Run the application
run.bat          # Windows
bash run.sh      # Linux/Mac
```

### First Test
1. Open http://localhost:8501
2. Enter topic: "Introduction to Python Programming"
3. Enter your email
4. Click "Generate & Send"
5. Check your email inbox! 📧

---

## 📦 Installation

### Step 1: Clone or Download Project

```bash
cd your-project-directory
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv myenv
myenv\Scripts\activate

# Linux/Mac
python3 -m venv myenv
source myenv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- FastAPI & Uvicorn (Backend)
- Streamlit (Frontend)
- LangChain & LangGraph (Agent Framework)
- Groq (LLM API)
- ChromaDB (Vector Database)
- ReportLab & python-docx (File Generation)
- APScheduler (Task Scheduling)
- And more...

---

## ⚙️ Configuration

### 1. Get Groq API Key

1. Visit https://console.groq.com/keys
2. Sign up or log in (FREE)
3. Click "Create API Key"
4. Copy the key (starts with `gsk_...`)

### 2. Get Gmail App Password

**Important**: Use App Password, NOT your regular Gmail password!

1. Enable 2-Factor Authentication on your Google account
2. Visit https://myaccount.google.com/apppasswords
3. Select "Mail" and "Other (Custom name)"
4. Click "Generate"
5. Copy the 16-character password (ignore spaces)

### 3. Configure .env File

Edit the `.env` file in the project root:

```env
# LLM Configuration
GROQ_API_KEY=gsk_your_actual_groq_key_here
GROQ_MODEL=llama-3.3-70b-versatile

# Email Configuration
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_EMAIL=your_email@gmail.com
SMTP_PASSWORD=your_16_char_app_password_here

# Application Configuration (defaults - usually no need to change)
UPLOAD_DIR=data/uploads
GENERATED_DIR=data/generated
LOG_DIR=logs
CHROMA_DB_DIR=db/chroma_db

# RAG Configuration
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
TOP_K_RESULTS=3
```

### 4. Verify Setup

```bash
python verify_setup.py
```

All checks should pass ✅

---

## 🎮 Running the Application

### Option 1: Automatic (Recommended)

**Windows:**
```bash
run.bat
```

**Linux/Mac:**
```bash
bash run.sh
```

This automatically starts both backend and frontend in separate windows.

### Option 2: Manual (Two Terminals)

**Terminal 1 - Backend:**
```bash
cd backend
python -m uvicorn app.main:app --reload --port 8000
```

Wait for: `INFO: Application startup complete.`

**Terminal 2 - Frontend:**
```bash
cd frontend
streamlit run streamlit_app/app.py
```

Wait for: `You can now view your Streamlit app in your browser.`

### Access Points

- **Frontend UI**: http://localhost:8501
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/api/health

### Stop Application

Press `Ctrl+C` in both terminal windows.

---

## 📖 Usage Guide

### Basic Workflow

1. **Start Application**
   ```bash
   run.bat  # or bash run.sh
   ```

2. **Open Browser**
   - Navigate to http://localhost:8501

3. **Generate Assignment**
   - Enter topic (e.g., "Python Data Structures")
   - Enter recipient email
   - Choose file format (PDF or DOCX)
   - Select send time (immediate or scheduled)
   - Click "Generate & Send"

4. **Track Status**
   - Copy the Task ID shown
   - Paste in "Task Status" section
   - View execution steps

5. **Check Email**
   - Open your email inbox
   - Find the assignment email
   - Download the PDF/DOCX attachment

### Using RAG Enhancement

1. **Upload Reference Documents**
   - Click "Upload Documents" in sidebar
   - Choose PDF or TXT file
   - Click "Upload to RAG"
   - Wait for confirmation

2. **Generate with RAG**
   - Check "Use RAG Enhancement" option
   - Enter topic related to uploaded documents
   - Generate assignment
   - Content will include context from your documents

### Scheduling Assignments

1. Select "Schedule for Later"
2. Choose date and time
3. Submit
4. Assignment will be sent automatically at scheduled time

---

## 🏗️ Architecture

### System Overview

```
User Input (Streamlit UI)
    ↓
FastAPI Backend
    ↓
LangGraph Multi-Agent Workflow
    ↓
Intent → RAG → Content → Guardrail → File → Scheduler → Communication
    ↓
Email Sent with PDF/DOCX Attachment
```

### Component Layers

1. **Presentation Layer** (Streamlit)
   - User interface
   - Document upload
   - Task status tracking

2. **API Layer** (FastAPI)
   - RESTful endpoints
   - Request validation
   - Response formatting

3. **Agent Orchestration** (LangGraph)
   - Multi-agent workflow
   - State management
   - Conditional routing

4. **MCP Tool Layer** (FastMCP)
   - Standardized tool interface
   - Reusable actions
   - 7 specialized tools

5. **Service Layer**
   - Email service (SMTP)
   - File service (PDF/DOCX)
   - RAG service (ChromaDB)

6. **Data Layer**
   - Vector store (ChromaDB)
   - File storage
   - Task tracking

### Data Flow

```
1. User submits request via Streamlit
2. FastAPI receives and validates request
3. LangGraph initializes workflow with state
4. Intent Agent validates input
5. RAG Agent retrieves context (if enabled)
6. Content Agent generates assignment with Groq LLM
7. Guardrail Agent validates safety and quality
8. File Agent creates PDF/DOCX
9. Scheduler Agent schedules or prepares send
10. Communication Agent sends email
11. Response returned to user
```

---

## 📡 API Documentation

### Endpoints

#### POST /api/generate-task
Generate and schedule assignment

**Request:**
```json
{
  "topic": "Python Programming Basics",
  "email": "student@example.com",
  "schedule_time": "2024-12-25T10:00:00",
  "use_rag": true,
  "file_format": "pdf"
}
```

**Response:**
```json
{
  "task_id": "task_abc123",
  "status": "completed",
  "message": "Task completed and email sent",
  "timestamp": "2024-03-15 14:30:30"
}
```

#### POST /api/upload
Upload document for RAG

**Request:** Multipart form data with file

**Response:**
```json
{
  "filename": "document.pdf",
  "status": "success",
  "message": "Document processed and added to RAG system",
  "chunks_created": 15
}
```

#### GET /api/status/{task_id}
Get task status

**Response:**
```json
{
  "task_id": "task_abc123",
  "status": "completed",
  "steps": [
    {
      "action": "content_generation",
      "status": "success",
      "timestamp": "2024-03-15 14:30:25"
    }
  ],
  "created_at": "2024-03-15 14:30:22",
  "completed_at": "2024-03-15 14:30:30"
}
```

#### GET /api/health
System health check

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-03-15 14:30:22",
  "rag_documents": 5
}
```

### Interactive API Docs

Visit http://localhost:8000/docs for interactive Swagger UI documentation.

---

## 🔧 Troubleshooting

### Common Issues

#### 1. Import Errors
**Error:** `ModuleNotFoundError: No module named 'backend'`

**Solution:**
```bash
# Make sure you're in the correct directory
cd backend
python -m uvicorn app.main:app --reload --port 8000
```

#### 2. Email Not Sending
**Error:** `SMTPAuthenticationError`

**Solutions:**
- Use App Password, not regular Gmail password
- Enable 2-Factor Authentication first
- Generate App Password from https://myaccount.google.com/apppasswords
- Test credentials: `python test_email.py`

#### 3. Groq API Errors
**Error:** `model_decommissioned` or `AuthenticationError`

**Solutions:**
- Update model in `.env`: `GROQ_MODEL=llama-3.3-70b-versatile`
- Verify API key is correct
- Check API rate limits at https://console.groq.com

#### 4. Port Already in Use
**Error:** `Address already in use: 8000`

**Windows:**
```bash
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

**Linux/Mac:**
```bash
lsof -ti:8000 | xargs kill -9
```

#### 5. ChromaDB Errors
**Error:** `sqlite3.OperationalError`

**Solution:**
```bash
# Delete and recreate
rm -rf db/chroma_db/*
# Restart application
```

#### 6. No Attachment in Email
**Check logs for:**
- File creation confirmation
- Attachment path
- File exists verification

**Solution:** Files are now created with absolute paths and verified before sending.

### Test Commands

```bash
# Test email credentials
python test_email.py

# Verify complete setup
python verify_setup.py

# Test API programmatically
python example_usage.py

# Check backend health
curl http://localhost:8000/api/health
```

### Log Files

Check `logs/YYYYMMDD.log` for detailed execution logs.

---

## 📁 Project Structure

```
mcp-smart-productivity-agent/
├── backend/
│   └── app/
│       ├── agents/              # LangGraph agents
│       │   ├── intent_agent.py
│       │   ├── rag_agent.py
│       │   ├── content_agent.py
│       │   ├── guardrail_agent.py
│       │   ├── file_agent.py
│       │   ├── scheduler_agent.py
│       │   ├── communication_agent.py
│       │   └── graph.py         # Workflow definition
│       ├── mcp/                 # MCP tools
│       │   ├── server.py
│       │   └── tools/
│       │       ├── generate_content.py
│       │       ├── retrieve_rag.py
│       │       ├── create_file.py
│       │       ├── send_email.py
│       │       ├── schedule_task.py
│       │       ├── guardrails.py
│       │       └── observability.py
│       ├── rag/                 # RAG system
│       │   ├── vectorstore.py
│       │   ├── ingest.py
│       │   └── retriever.py
│       ├── services/            # External services
│       │   ├── email_service.py
│       │   └── file_service.py
│       ├── api/                 # API routes
│       │   └── routes.py
│       ├── models/              # Pydantic models
│       │   ├── request_models.py
│       │   └── response_models.py
│       ├── utils/               # Utilities
│       │   ├── logger.py
│       │   └── helpers.py
│       ├── config.py            # Configuration
│       └── main.py              # FastAPI app
├── frontend/
│   └── streamlit_app/
│       └── app.py               # Streamlit UI
├── data/
│   ├── uploads/                 # Uploaded documents
│   └── generated/               # Generated files
├── logs/                        # Application logs
├── db/
│   └── chroma_db/              # Vector database
├── tests/                       # Test files
│   └── test_api.py
├── .env                         # Configuration (YOUR CREDENTIALS)
├── requirements.txt             # Python dependencies
├── run.bat                      # Windows launcher
├── run.sh                       # Linux/Mac launcher
├── test_email.py               # Email testing script
├── verify_setup.py             # Setup verification
├── example_usage.py            # API usage examples
├── ARCHITECTURE.md             # Detailed architecture
├── TROUBLESHOOTING.md          # Detailed troubleshooting
└── README.md                    # This file
```

---

## 🛠️ Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| Backend | FastAPI | Async REST API |
| Frontend | Streamlit | Interactive UI |
| LLM | Groq API (Llama 3.3 70B) | Content generation |
| Agents | LangGraph | Workflow orchestration |
| MCP | FastMCP | Tool interface |
| RAG | ChromaDB | Vector storage |
| File Gen | ReportLab, python-docx | PDF/DOCX creation |
| Email | SMTP (Gmail) | Email delivery |
| Scheduler | APScheduler | Task scheduling |

---

## 📊 Key Features in Detail

### Content Generation
- Uses Groq's Llama 3.3 70B model
- Fast inference (3-5 seconds)
- High-quality educational content
- Customizable prompts

### RAG System
- Upload PDF and TXT documents
- Automatic text chunking (1000 chars, 200 overlap)
- Semantic search with ChromaDB
- Top-K retrieval (default: 3)
- Context-aware generation

### Safety Guardrails
- Length validation (50-5000 words)
- Structure checking
- Toxicity detection
- Placeholder detection
- Quality assurance

### File Generation
- Professional PDF formatting
- Editable DOCX format
- Automatic naming
- Absolute path handling

### Email Automation
- SMTP integration
- Attachment support
- Scheduling capability
- Delivery confirmation

---

## 🚀 Advanced Usage

### Running on Different Ports

```bash
# Backend on port 8001
cd backend
python -m uvicorn app.main:app --port 8001

# Frontend on port 8502
cd frontend
streamlit run streamlit_app/app.py --server.port 8502
```

### Production Deployment

For production use, consider:
- Use environment-specific .env files
- Enable HTTPS with SSL certificates
- Add authentication and authorization
- Use Redis for task tracking
- Use S3 for file storage
- Add monitoring (Prometheus/Grafana)
- Implement rate limiting
- Use managed database (PostgreSQL)

See ARCHITECTURE.md for detailed deployment guidelines.

---

## 🧪 Testing

### Run Tests
```bash
pytest tests/
```

### Test Email
```bash
python test_email.py
```

### Test API
```bash
python example_usage.py
```

### Manual API Testing
Visit http://localhost:8000/docs for interactive testing.

---

## 📝 Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| GROQ_API_KEY | Yes | - | Groq API key |
| GROQ_MODEL | No | llama-3.3-70b-versatile | LLM model |
| SMTP_HOST | Yes | - | SMTP server |
| SMTP_PORT | Yes | - | SMTP port |
| SMTP_EMAIL | Yes | - | Sender email |
| SMTP_PASSWORD | Yes | - | App password |
| UPLOAD_DIR | No | data/uploads | Upload directory |
| GENERATED_DIR | No | data/generated | Generated files directory |
| LOG_DIR | No | logs | Log directory |
| CHROMA_DB_DIR | No | db/chroma_db | ChromaDB directory |
| CHUNK_SIZE | No | 1000 | RAG chunk size |
| CHUNK_OVERLAP | No | 200 | RAG chunk overlap |
| TOP_K_RESULTS | No | 3 | RAG top-K results |

---

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Additional LLM providers (OpenAI, Anthropic)
- Enhanced guardrails (AI-powered moderation)
- More file formats (HTML, Markdown)
- UI improvements
- Performance optimization
- Additional languages support

---

## 📄 License

This project is provided as-is for educational and commercial use.

---

## 🆘 Support

For issues and questions:
1. Check logs in `logs/` directory
2. Read TROUBLESHOOTING.md
3. Run `python verify_setup.py`
4. Test components individually
5. Check ARCHITECTURE.md for system details

---

## 🎓 Learning Resources

- **LangGraph**: https://langchain-ai.github.io/langgraph/
- **FastAPI**: https://fastapi.tiangolo.com/
- **Streamlit**: https://docs.streamlit.io/
- **Groq**: https://console.groq.com/docs
- **ChromaDB**: https://docs.trychroma.com/

---

## ✅ Quick Reference

```bash
# Install
pip install -r requirements.txt

# Configure
# Edit .env file

# Verify
python verify_setup.py

# Run
run.bat          # Windows
bash run.sh      # Linux/Mac

# Test
python test_email.py
python example_usage.py

# Access
http://localhost:8501    # UI
http://localhost:8000    # API
http://localhost:8000/docs  # API Docs
```

---

## 🎉 Success!

Once everything is running:
1. ✅ Backend on port 8000
2. ✅ Frontend on port 8501
3. ✅ Generate assignments
4. ✅ Receive emails with attachments
5. ✅ Track task status

**Happy automating!** 🚀

---

**Built with ❤️ using FastAPI, LangGraph, Groq, and ChromaDB**
