"""
MCP Server - Exposes tools via FastMCP
This module registers all MCP tools for agent consumption
"""
from fastmcp import FastMCP
from app.mcp.tools.generate_content import generate_content_tool
from app.mcp.tools.retrieve_rag import retrieve_rag_tool
from app.mcp.tools.create_file import create_file_tool
from app.mcp.tools.send_email import send_email_tool
from app.mcp.tools.schedule_task import schedule_task_tool
from app.mcp.tools.guardrails import guardrails_tool
from app.mcp.tools.observability import observability_tool, get_task_status

# Initialize MCP server
mcp = FastMCP("Smart Productivity Agent")

# Register tools
@mcp.tool()
def generate_content(topic: str, context: str = "") -> str:
    """Generate assignment content using LLM"""
    return generate_content_tool(topic, context)

@mcp.tool()
def retrieve_rag(query: str, top_k: int = 3) -> str:
    """Retrieve relevant context from RAG system"""
    return retrieve_rag_tool(query, top_k)

@mcp.tool()
def create_file(content: str, file_format: str, task_id: str) -> str:
    """Create PDF or DOCX file"""
    return create_file_tool(content, file_format, task_id)

@mcp.tool()
def send_email(to_email: str, topic: str, task_id: str, attachment_path: str) -> bool:
    """Send email with attachment"""
    return send_email_tool(to_email, topic, task_id, attachment_path)

@mcp.tool()
def log_task(task_id: str, action: str, status: str, details: dict = None) -> None:
    """Log task progress"""
    observability_tool(task_id, action, status, details)

@mcp.tool()
def validate_content(content: str) -> dict:
    """Validate content with guardrails"""
    return guardrails_tool(content)
