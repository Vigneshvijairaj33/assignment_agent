from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class GenerateTaskRequest(BaseModel):
    topic: str
    email: EmailStr
    schedule_time: Optional[datetime] = None
    use_rag: bool = False
    file_format: str = "pdf"  # pdf or docx
    
    class Config:
        json_schema_extra = {
            "example": {
                "topic": "Python Data Structures Assignment",
                "email": "student@example.com",
                "schedule_time": "2024-12-25T10:00:00",
                "use_rag": True,
                "file_format": "pdf"
            }
        }

class UploadDocumentRequest(BaseModel):
    filename: str
    
class StatusRequest(BaseModel):
    task_id: str
