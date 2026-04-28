from typing import Dict, Any
from app.mcp.tools.generate_content import generate_content_tool
from app.utils.logger import logger

def content_agent(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Content Agent: Generate assignment content using LLM
    """
    logger.info("Content Agent: Generating content")
    
    topic = state.get("topic", "")
    rag_context = state.get("rag_context", "")
    
    try:
        # Generate content
        content = generate_content_tool(topic, rag_context)
        
        state["content"] = content
        state["status"] = "content_generated"
        
        logger.info(f"Content generated: {len(content)} characters")
        
    except Exception as e:
        logger.error(f"Content Agent error: {e}")
        state["error"] = f"Content generation failed: {str(e)}"
        state["status"] = "failed"
    
    return state
