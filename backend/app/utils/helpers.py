import uuid
from datetime import datetime
from typing import Dict, Any

def generate_task_id() -> str:
    """Generate unique task ID"""
    return f"task_{uuid.uuid4().hex[:8]}"

def format_timestamp(dt: datetime = None) -> str:
    """Format datetime to string"""
    if dt is None:
        dt = datetime.now()
    return dt.strftime("%Y-%m-%d %H:%M:%S")

def sanitize_filename(filename: str) -> str:
    """Sanitize filename for safe storage"""
    return "".join(c for c in filename if c.isalnum() or c in "._- ")

def create_task_status(task_id: str, status: str, message: str = "") -> Dict[str, Any]:
    """Create standardized task status response"""
    return {
        "task_id": task_id,
        "status": status,
        "message": message,
        "timestamp": format_timestamp()
    }
