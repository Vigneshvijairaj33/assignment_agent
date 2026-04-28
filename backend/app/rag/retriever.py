from typing import List, Dict
from app.rag.vectorstore import vectorstore
from app.config import settings
from app.utils.logger import logger

def retrieve_context(query: str, top_k: int = None) -> str:
    """Retrieve relevant context from vector store"""
    top_k = top_k or settings.top_k_results
    
    try:
        # Check if vector store has documents
        if vectorstore.count() == 0:
            logger.warning("Vector store is empty")
            return ""
        
        # Query vector store
        results = vectorstore.query(query, n_results=top_k)
        
        if not results or not results['documents']:
            logger.warning("No results found")
            return ""
        
        # Format context
        documents = results['documents'][0]
        metadatas = results['metadatas'][0]
        
        context_parts = []
        for doc, meta in zip(documents, metadatas):
            source = meta.get('source', 'Unknown')
            context_parts.append(f"[Source: {source}]\n{doc}\n")
        
        context = "\n---\n".join(context_parts)
        logger.info(f"Retrieved {len(documents)} relevant chunks")
        
        return context
        
    except Exception as e:
        logger.error(f"Error retrieving context: {e}")
        return ""

def get_rag_stats() -> Dict:
    """Get RAG system statistics"""
    return {
        "total_documents": vectorstore.count(),
        "collection_name": vectorstore.collection_name
    }
