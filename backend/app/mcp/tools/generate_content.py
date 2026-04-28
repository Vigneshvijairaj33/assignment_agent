from groq import Groq
from app.config import settings
from app.utils.logger import logger

client = Groq(api_key=settings.groq_api_key)

def generate_content_tool(topic: str, context: str = "") -> str:
    """
    MCP Tool: Generate assignment content using Groq LLM
    
    Args:
        topic: Assignment topic
        context: Optional RAG context
    
    Returns:
        Generated assignment content
    """
    try:
        # Build prompt
        system_prompt = """You are an expert educational content creator. 
Generate a comprehensive, well-structured assignment based on the given topic.
Include: title, introduction, main sections, questions/tasks, and conclusion.
Make it educational, clear, and engaging."""
        
        user_prompt = f"Create an assignment on: {topic}"
        
        if context:
            user_prompt += f"\n\nUse this reference material:\n{context}"
        
        # Call Groq API
        response = client.chat.completions.create(
            model=settings.groq_model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=2000
        )
        
        content = response.choices[0].message.content
        logger.info(f"Content generated for topic: {topic}")
        
        return content
        
    except Exception as e:
        logger.error(f"Error generating content: {e}")
        raise
