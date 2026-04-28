import re
from typing import Dict, List
from app.utils.logger import logger

# Simple toxic words list (expand as needed)
TOXIC_WORDS = [
    "hate", "violence", "harmful", "dangerous", "illegal"
]

def guardrails_tool(content: str) -> Dict:
    """
    MCP Tool: Validate content safety and quality
    
    Args:
        content: Content to validate
    
    Returns:
        Validation result with status and issues
    """
    issues = []
    
    # Check length
    word_count = len(content.split())
    if word_count < 50:
        issues.append("Content too short (minimum 50 words)")
    elif word_count > 5000:
        issues.append("Content too long (maximum 5000 words)")
    
    # Check for basic structure
    if not content.strip():
        issues.append("Content is empty")
    
    lines = content.split('\n')
    if len(lines) < 3:
        issues.append("Content lacks proper structure")
    
    # Simple toxicity check
    content_lower = content.lower()
    found_toxic = [word for word in TOXIC_WORDS if word in content_lower]
    if found_toxic:
        issues.append(f"Potentially inappropriate content detected: {', '.join(found_toxic)}")
    
    # Check for placeholder text
    placeholders = ["lorem ipsum", "todo", "xxx", "placeholder"]
    found_placeholders = [p for p in placeholders if p in content_lower]
    if found_placeholders:
        issues.append(f"Placeholder text found: {', '.join(found_placeholders)}")
    
    # Determine status
    is_valid = len(issues) == 0
    
    result = {
        "valid": is_valid,
        "issues": issues,
        "word_count": word_count,
        "line_count": len(lines)
    }
    
    if is_valid:
        logger.info("Content passed guardrails validation")
    else:
        logger.warning(f"Content validation issues: {issues}")
    
    return result
