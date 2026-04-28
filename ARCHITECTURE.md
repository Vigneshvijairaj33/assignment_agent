# Architecture Documentation

## System Overview

The MCP Smart Productivity Agent is a multi-agent system that generates educational assignments using LLMs, enhances them with RAG, applies safety guardrails, and delivers them via email.

## Architecture Layers

### 1. Presentation Layer (Frontend)
- **Technology**: Streamlit
- **Responsibilities**:
  - User input collection
  - Document upload interface
  - Task status tracking
  - Real-time feedback

### 2. API Layer (Backend)
- **Technology**: FastAPI
- **Endpoints**:
  - `POST /api/generate-task` - Initiate workflow
  - `POST /api/upload` - Upload RAG documents
  - `GET /api/status/{task_id}` - Check task status
  - `GET /api/health` - System health check

### 3. Agent Orchestration Layer
- **Technology**: LangGraph
- **Workflow**:
  ```
  Intent → RAG → Content → Guardrail → File → Scheduler → Communication
  ```

#### Agent Responsibilities:

1. **Intent Agent**: Parse and validate user input
2. **RAG Agent**: Retrieve relevant context from vector store
3. **Content Agent**: Generate assignment using Groq LLM
4. **Guardrail Agent**: Validate content safety and quality
5. **File Agent**: Convert content to PDF/DOCX
6. **Scheduler Agent**: Schedule or prepare for immediate send
7. **Communication Agent**: Send email with attachment

### 4. MCP Tool Layer
- **Technology**: FastMCP
- **Tools**:
  - `generate_content_tool` - LLM content generation
  - `retrieve_rag_tool` - RAG context retrieval
  - `create_file_tool` - PDF/DOCX generation
  - `send_email_tool` - Email delivery
  - `schedule_task_tool` - Task scheduling
  - `guardrails_tool` - Content validation
  - `observability_tool` - Logging and monitoring

### 5. Service Layer
- **Email Service**: SMTP integration for email delivery
- **File Service**: PDF/DOCX generation using reportlab/python-docx
- **RAG Service**: Document processing and retrieval

### 6. Data Layer
- **ChromaDB**: Vector store for RAG embeddings
- **File System**: Document storage and generated files
- **In-Memory**: Task status tracking (use Redis in production)

## Data Flow

```
User Input (Streamlit)
    ↓
FastAPI Endpoint
    ↓
LangGraph Workflow Initialization
    ↓
Intent Agent (validate)
    ↓
RAG Agent (retrieve context if enabled)
    ↓
Content Agent (generate with Groq LLM)
    ↓
Guardrail Agent (validate safety)
    ↓
File Agent (create PDF/DOCX)
    ↓
Scheduler Agent (schedule or prepare)
    ↓
Communication Agent (send email)
    ↓
Response to User
```

## Key Design Decisions

### 1. Separation of Concerns
- Agents handle decision-making
- MCP tools handle actions
- Services handle external integrations

### 2. Modular Architecture
- Each component is independently testable
- Easy to swap implementations
- Clear boundaries between layers

### 3. Tool-Based Approach (MCP)
- Standardized tool interface
- Reusable across agents
- Easy to extend with new tools

### 4. State Management
- LangGraph manages workflow state
- Immutable state transitions
- Clear state schema

### 5. Error Handling
- Graceful degradation
- Detailed error logging
- Status tracking at each step

## Scalability Considerations

### Current Implementation (MVP)
- In-memory task tracking
- Single-instance deployment
- Local file storage

### Production Recommendations
- Redis for task tracking
- Message queue (Celery/RabbitMQ) for async tasks
- S3/Cloud storage for files
- PostgreSQL for persistent data
- Load balancer for multiple instances
- Monitoring (Prometheus/Grafana)

## Security Considerations

1. **API Keys**: Stored in environment variables
2. **Email**: App passwords, not plain passwords
3. **Input Validation**: Pydantic models
4. **Content Safety**: Guardrail agent
5. **File Upload**: Type validation, size limits

## Technology Choices

| Component | Technology | Reason |
|-----------|-----------|--------|
| Backend | FastAPI | Async, fast, auto-docs |
| Frontend | Streamlit | Rapid prototyping, Python-native |
| LLM | Groq | Fast inference, good quality |
| Agents | LangGraph | State management, workflow control |
| MCP | FastMCP | Standardized tool interface |
| RAG | ChromaDB | Simple, embedded vector DB |
| Scheduler | APScheduler | Python-native, easy to use |

## Extension Points

1. **New Agents**: Add to workflow graph
2. **New Tools**: Register in MCP server
3. **New LLMs**: Swap Groq client
4. **New File Formats**: Add to file service
5. **New Guardrails**: Extend guardrails tool
