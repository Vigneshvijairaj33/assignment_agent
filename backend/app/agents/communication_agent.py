from typing import Dict, Any
from app.mcp.tools.send_email import send_email_tool
from app.utils.logger import logger

def communication_agent(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Communication Agent: Send email with attachment
    """
    logger.info("Communication Agent: Sending email")
    
    # Only send if status is ready_to_send
    if state.get("status") != "ready_to_send":
        logger.info(f"Status is {state.get('status')}, skipping send")
        return state
    
    email = state.get("email", "")
    topic = state.get("topic", "")
    task_id = state.get("task_id", "")
    file_path = state.get("file_path", "")
    
    try:
        # Send email
        success = send_email_tool(
            to_email=email,
            topic=topic,
            task_id=task_id,
            attachment_path=file_path
        )
        
        if success:
            state["status"] = "completed"
            state["email_sent"] = True
            logger.info(f"Email sent successfully to {email}")
        else:
            state["error"] = "Email sending failed"
            state["status"] = "failed"
            state["email_sent"] = False
        
    except Exception as e:
        logger.error(f"Communication Agent error: {e}")
        state["error"] = f"Email error: {str(e)}"
        state["status"] = "failed"
        state["email_sent"] = False
    
    return state
