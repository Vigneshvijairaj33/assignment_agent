from app.rag.retriever import retrieve_context
from app.utils.logger import logger

def retrieve_rag_tool(query: str, top_k: int = 3) -> str:
    """
    MCP Tool: Retrieve relevant context from RAG system
    
    Args:
        query: Search query
        top_k: Number of results to retrieve
    
    Returns:
        Retrieved context string
    """
    try:
        context = retrieve_context(query, top_k)
        
        if context:
            logger.info(f"RAG context retrieved for query: {query[:50]}...")
        else:
            logger.warning("No RAG context found")
        
        return context
        
    except Exception as e:
        logger.error(f"Error in retrieve_rag_tool: {e}")
        return ""
