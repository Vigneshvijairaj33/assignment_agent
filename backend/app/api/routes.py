from fastapi import APIRouter, UploadFile, File, HTTPException
from datetime import datetime
from pathlib import Path
from app.models.request_models import GenerateTaskRequest
from app.models.response_models import TaskResponse, StatusResponse, UploadResponse
from app.agents.graph import run_workflow
from app.rag.ingest import process_document
from app.rag.vectorstore import vectorstore
from app.mcp.tools.observability import get_task_status, get_all_tasks
from app.utils.helpers import generate_task_id, format_timestamp
from app.config import settings
from app.utils.logger import logger

router = APIRouter()

@router.post("/generate-task", response_model=TaskResponse)
async def generate_task(request: GenerateTaskRequest):
    """
    Generate and schedule assignment task
    """
    try:
        task_id = generate_task_id()
        
        # Prepare initial state
        initial_state = {
            "task_id": task_id,
            "topic": request.topic,
            "email": request.email,
            "schedule_time": request.schedule_time,
            "use_rag": request.use_rag,
            "file_format": request.file_format,
            "status": "initialized"
        }
        
        # Run workflow
        final_state = await run_workflow(initial_state)
        
        status = final_state.get("status", "unknown")
        error = final_state.get("error", "")
        
        if status == "failed":
            message = f"Task failed: {error}"
        elif status == "scheduled":
            scheduled_time = final_state.get("scheduled_time", "")
            message = f"Task scheduled for {scheduled_time}"
        elif status == "completed":
            message = "Task completed and email sent"
        else:
            message = f"Task status: {status}"
        
        return TaskResponse(
            task_id=task_id,
            status=status,
            message=message,
            timestamp=format_timestamp()
        )
        
    except Exception as e:
        logger.error(f"Error in generate_task: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):
    """
    Upload document for RAG ingestion
    """
    try:
        # Validate file type
        allowed_extensions = ['.pdf', '.txt']
        file_ext = Path(file.filename).suffix.lower()
        
        if file_ext not in allowed_extensions:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported file type. Allowed: {allowed_extensions}"
            )
        
        # Save file
        upload_path = Path(settings.upload_dir) / file.filename
        with open(upload_path, 'wb') as f:
            content = await file.read()
            f.write(content)
        
        logger.info(f"File uploaded: {file.filename}")
        
        # Process and ingest
        doc_data = process_document(str(upload_path))
        
        vectorstore.add_documents(
            texts=doc_data["texts"],
            metadatas=doc_data["metadatas"],
            ids=doc_data["ids"]
        )
        
        return UploadResponse(
            filename=file.filename,
            status="success",
            message="Document processed and added to RAG system",
            chunks_created=len(doc_data["texts"])
        )
        
    except Exception as e:
        logger.error(f"Error in upload_document: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status/{task_id}", response_model=StatusResponse)
async def get_status(task_id: str):
    """
    Get task status and logs
    """
    try:
        task_data = get_task_status(task_id)
        
        if not task_data or task_data.get("status") == "not_found":
            raise HTTPException(status_code=404, detail="Task not found")
        
        return StatusResponse(
            task_id=task_data["task_id"],
            status=task_data.get("current_status", "unknown"),
            steps=task_data.get("steps", []),
            created_at=task_data.get("created_at", ""),
            completed_at=task_data.get("completed_at")
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in get_status: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/tasks")
async def get_all_task_statuses():
    """
    Get all task statuses
    """
    try:
        tasks = get_all_tasks()
        return {"tasks": tasks, "count": len(tasks)}
    except Exception as e:
        logger.error(f"Error in get_all_task_statuses: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {
        "status": "healthy",
        "timestamp": format_timestamp(),
        "rag_documents": vectorstore.count()
    }
