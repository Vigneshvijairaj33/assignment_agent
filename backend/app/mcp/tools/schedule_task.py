from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
from typing import Callable
from app.utils.logger import logger

# Global scheduler instance
scheduler = BackgroundScheduler()
scheduler.start()

def schedule_task_tool(
    task_func: Callable,
    run_time: datetime,
    task_id: str,
    **kwargs
) -> bool:
    """
    MCP Tool: Schedule a task for future execution
    
    Args:
        task_func: Function to execute
        run_time: When to execute
        task_id: Task identifier
        **kwargs: Arguments for task_func
    
    Returns:
        Success status
    """
    try:
        job = scheduler.add_job(
            task_func,
            'date',
            run_date=run_time,
            args=[],
            kwargs=kwargs,
            id=task_id
        )
        
        logger.info(f"Task {task_id} scheduled for {run_time}")
        return True
        
    except Exception as e:
        logger.error(f"Error scheduling task: {e}")
        return False

def execute_immediately(task_func: Callable, **kwargs) -> bool:
    """Execute task immediately without scheduling"""
    try:
        task_func(**kwargs)
        logger.info("Task executed immediately")
        return True
    except Exception as e:
        logger.error(f"Error executing task: {e}")
        return False
