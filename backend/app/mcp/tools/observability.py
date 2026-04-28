from typing import Dict, List, Any
from datetime import datetime
from app.utils.logger import logger
from app.utils.helpers import format_timestamp

# In-memory task tracking (use Redis/DB in production)
task_logs: Dict[str, Dict] = {}

def observability_tool(
    task_id: str,
    action: str,
    status: str,
    details: Dict[str, Any] = None
) -> None:
    """
    MCP Tool: Log task progress and status
    
    Args:
        task_id: Task identifier
        action: Action being performed
        status: Current status
        details: Additional details
    """
    if task_id not in task_logs:
        task_logs[task_id] = {
            "task_id": task_id,
            "created_at": format_timestamp(),
            "steps": [],
            "current_status": "initialized"
        }
    
    step = {
        "action": action,
        "status": status,
        "timestamp": format_timestamp(),
        "details": details or {}
    }
    
    task_logs[task_id]["steps"].append(step)
    task_logs[task_id]["current_status"] = status
    
    if status in ["completed", "failed"]:
        task_logs[task_id]["completed_at"] = format_timestamp()
    
    logger.info(f"Task {task_id} - {action}: {status}")

def get_task_status(task_id: str) -> Dict:
    """Get task status and logs"""
    return task_logs.get(task_id, {
        "task_id": task_id,
        "status": "not_found",
        "steps": []
    })

def get_all_tasks() -> List[Dict]:
    """Get all task logs"""
    return list(task_logs.values())
