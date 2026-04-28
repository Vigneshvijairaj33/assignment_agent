from typing import Dict, Any
from datetime import datetime
from app.mcp.tools.schedule_task import schedule_task_tool, execute_immediately
from app.mcp.tools.send_email import send_email_tool
from app.utils.logger import logger

def scheduler_agent(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Scheduler Agent: Schedule or execute email task
    """
    logger.info("Scheduler Agent: Processing schedule")
    
    schedule_time = state.get("schedule_time")
    email = state.get("email", "")
    topic = state.get("topic", "")
    task_id = state.get("task_id", "")
    file_path = state.get("file_path", "")
    
    try:
        if schedule_time and isinstance(schedule_time, datetime):
            # Schedule for future
            if schedule_time > datetime.now():
                success = schedule_task_tool(
                    task_func=send_email_tool,
                    run_time=schedule_time,
                    task_id=task_id,
                    to_email=email,
                    topic=topic,
                    attachment_path=file_path
                )
                
                if success:
                    state["status"] = "scheduled"
                    state["scheduled_time"] = schedule_time.isoformat()
                    logger.info(f"Email scheduled for {schedule_time}")
                else:
                    state["error"] = "Scheduling failed"
                    state["status"] = "failed"
            else:
                # Time in past, execute immediately
                state["schedule_time"] = None
                state["status"] = "ready_to_send"
        else:
            # No schedule, ready to send immediately
            state["status"] = "ready_to_send"
            logger.info("No schedule time, ready for immediate send")
        
    except Exception as e:
        logger.error(f"Scheduler Agent error: {e}")
        state["error"] = f"Scheduling error: {str(e)}"
        state["status"] = "failed"
    
    return state
