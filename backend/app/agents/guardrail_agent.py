from typing import Dict, Any
from app.mcp.tools.guardrails import guardrails_tool
from app.utils.logger import logger

def guardrail_agent(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Guardrail Agent: Validate content safety and quality
    """
    logger.info("Guardrail Agent: Validating content")
    
    content = state.get("content", "")
    
    if not content:
        state["error"] = "No content to validate"
        state["status"] = "failed"
        return state
    
    try:
        # Validate content
        validation = guardrails_tool(content)
        
        state["validation"] = validation
        
        if validation["valid"]:
            state["status"] = "content_validated"
            logger.info("Content passed validation")
        else:
            state["status"] = "validation_failed"
            state["error"] = f"Validation issues: {', '.join(validation['issues'])}"
            logger.warning(f"Validation failed: {validation['issues']}")
        
    except Exception as e:
        logger.error(f"Guardrail Agent error: {e}")
        state["error"] = f"Validation error: {str(e)}"
        state["status"] = "failed"
    
    return state
