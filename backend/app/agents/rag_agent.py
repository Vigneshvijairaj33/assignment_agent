from typing import Dict, Any
from app.mcp.tools.retrieve_rag import retrieve_rag_tool
from app.utils.logger import logger

def rag_agent(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    RAG Agent: Retrieve relevant context from vector store
    """
    logger.info("RAG Agent: Retrieving context")
    
    use_rag = state.get("use_rag", False)
    topic = state.get("topic", "")
    
    if not use_rag:
        logger.info("RAG not requested, skipping")
        state["rag_context"] = ""
        state["status"] = "rag_skipped"
        return state
    
    try:
        # Retrieve context
        context = retrieve_rag_tool(topic, top_k=3)
        
        state["rag_context"] = context
        state["status"] = "rag_retrieved"
        
        if context:
            logger.info(f"RAG context retrieved: {len(context)} characters")
        else:
            logger.warning("No RAG context found")
        
    except Exception as e:
        logger.error(f"RAG Agent error: {e}")
        state["rag_context"] = ""
        state["status"] = "rag_failed"
    
    return state
