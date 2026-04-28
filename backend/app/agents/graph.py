from typing import Dict, Any
from langgraph.graph import StateGraph, END
from app.agents.intent_agent import intent_agent
from app.agents.rag_agent import rag_agent
from app.agents.content_agent import content_agent
from app.agents.guardrail_agent import guardrail_agent
from app.agents.file_agent import file_agent
from app.agents.scheduler_agent import scheduler_agent
from app.agents.communication_agent import communication_agent
from app.mcp.tools.observability import observability_tool
from app.utils.logger import logger

def create_workflow() -> StateGraph:
    """
    Create LangGraph workflow for multi-agent system
    
    Flow:
    Intent -> RAG -> Content -> Guardrail -> File -> Scheduler -> Communication
    """
    
    # Define state schema
    workflow = StateGraph(dict)
    
    # Add nodes
    workflow.add_node("intent", intent_agent)
    workflow.add_node("rag", rag_agent)
    workflow.add_node("content", content_agent)
    workflow.add_node("guardrail", guardrail_agent)
    workflow.add_node("file", file_agent)
    workflow.add_node("scheduler", scheduler_agent)
    workflow.add_node("communication", communication_agent)
    
    # Define edges
    workflow.set_entry_point("intent")
    
    workflow.add_edge("intent", "rag")
    workflow.add_edge("rag", "content")
    workflow.add_edge("content", "guardrail")
    
    # Conditional edge after guardrail
    def should_continue_after_guardrail(state: Dict[str, Any]) -> str:
        if state.get("status") == "content_validated":
            return "file"
        return "end"
    
    workflow.add_conditional_edges(
        "guardrail",
        should_continue_after_guardrail,
        {
            "file": "file",
            "end": END
        }
    )
    
    workflow.add_edge("file", "scheduler")
    
    # Conditional edge after scheduler
    def should_send_email(state: Dict[str, Any]) -> str:
        if state.get("status") == "ready_to_send":
            return "communication"
        return "end"
    
    workflow.add_conditional_edges(
        "scheduler",
        should_send_email,
        {
            "communication": "communication",
            "end": END
        }
    )
    
    workflow.add_edge("communication", END)
    
    return workflow.compile()

async def run_workflow(input_state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Execute the workflow with given input
    
    Args:
        input_state: Initial state with user input
    
    Returns:
        Final state after workflow execution
    """
    task_id = input_state.get("task_id", "")
    
    try:
        # Log start
        observability_tool(task_id, "workflow_start", "running", input_state)
        
        # Create and run workflow
        workflow = create_workflow()
        final_state = workflow.invoke(input_state)
        
        # Log completion
        status = final_state.get("status", "unknown")
        observability_tool(task_id, "workflow_complete", status, final_state)
        
        logger.info(f"Workflow completed with status: {status}")
        
        return final_state
        
    except Exception as e:
        logger.error(f"Workflow error: {e}")
        observability_tool(task_id, "workflow_error", "failed", {"error": str(e)})
        
        return {
            **input_state,
            "status": "failed",
            "error": str(e)
        }
