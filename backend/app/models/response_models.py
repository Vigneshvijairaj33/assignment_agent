from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime

class TaskResponse(BaseModel):
    task_id: str
    status: str
    message: str
    timestamp: str

class StatusResponse(BaseModel):
    task_id: str
    status: str
    steps: List[Dict[str, Any]]
    created_at: str
    completed_at: Optional[str] = None

class UploadResponse(BaseModel):
    filename: str
    status: str
    message: str
    chunks_created: int
