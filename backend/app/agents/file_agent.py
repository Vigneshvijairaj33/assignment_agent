from typing import Dict, Any
from app.mcp.tools.create_file import create_file_tool
from app.utils.logger import logger

def file_agent(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    File Agent: Convert content to PDF/DOCX
    """
    logger.info("File Agent: Creating file")
    
    content = state.get("content", "")
    file_format = state.get("file_format", "pdf")
    task_id = state.get("task_id", "")
    
    if not content:
        state["error"] = "No content to convert"
        state["status"] = "failed"
        return state
    
    try:
        # Create file
        file_path = create_file_tool(content, file_format, task_id)
        
        state["file_path"] = file_path
        state["status"] = "file_created"
        
        logger.info(f"File created: {file_path}")
        
    except Exception as e:
        logger.error(f"File Agent error: {e}")
        state["error"] = f"File creation failed: {str(e)}"
        state["status"] = "failed"
    
    return state
