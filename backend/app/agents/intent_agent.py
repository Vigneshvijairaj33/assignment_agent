from typing import Dict, Any
from app.utils.logger import logger

def intent_agent(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Intent Agent: Parse and validate user input
    
    Extracts: topic, email, schedule_time, use_rag, file_format
    """
    logger.info("Intent Agent: Processing user input")
    
    # Extract from state
    topic = state.get("topic", "")
    email = state.get("email", "")
    schedule_time = state.get("schedule_time")
    use_rag = state.get("use_rag", False)
    file_format = state.get("file_format", "pdf")
    task_id = state.get("task_id", "")
    
    # Validate
    if not topic:
        state["error"] = "Topic is required"
        state["status"] = "failed"
        return state
    
    if not email:
        state["error"] = "Email is required"
        state["status"] = "failed"
        return state
    
    # Update state
    state["intent_parsed"] = True
    state["status"] = "intent_parsed"
    
    logger.info(f"Intent parsed - Topic: {topic}, Email: {email}, RAG: {use_rag}")
    
    return state
