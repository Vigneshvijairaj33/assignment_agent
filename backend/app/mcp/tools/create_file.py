from app.services.file_service import generate_file
from app.utils.logger import logger

def create_file_tool(content: str, file_format: str, task_id: str) -> str:
    """
    MCP Tool: Create PDF or DOCX file from content
    
    Args:
        content: Assignment content
        file_format: 'pdf' or 'docx'
        task_id: Task identifier
    
    Returns:
        Path to created file
    """
    try:
        file_path = generate_file(content, file_format, task_id)
        logger.info(f"File created: {file_path}")
        return file_path
        
    except Exception as e:
        logger.error(f"Error in create_file_tool: {e}")
        raise
