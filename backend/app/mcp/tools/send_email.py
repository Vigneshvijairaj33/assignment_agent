from app.services.email_service import send_email_with_attachment, create_email_body
from app.utils.logger import logger

def send_email_tool(
    to_email: str,
    topic: str,
    task_id: str,
    attachment_path: str
) -> bool:
    """
    MCP Tool: Send email with attachment
    
    Args:
        to_email: Recipient email
        topic: Assignment topic
        task_id: Task identifier
        attachment_path: Path to attachment file
    
    Returns:
        Success status
    """
    try:
        subject = f"Assignment: {topic}"
        body = create_email_body(topic, task_id)
        
        success = send_email_with_attachment(
            to_email=to_email,
            subject=subject,
            body=body,
            attachment_path=attachment_path
        )
        
        if success:
            logger.info(f"Email sent successfully to {to_email}")
        else:
            logger.error(f"Failed to send email to {to_email}")
        
        return success
        
    except Exception as e:
        logger.error(f"Error in send_email_tool: {e}")
        return False
