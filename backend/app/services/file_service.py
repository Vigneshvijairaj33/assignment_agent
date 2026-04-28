from pathlib import Path
from datetime import datetime
from docx import Document
from docx.shared import Pt, Inches
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from app.config import settings
from app.utils.logger import logger
import os

def create_pdf(content: str, filename: str) -> str:
    """Create PDF file from content"""
    try:
        # Get project root and create absolute path
        project_root = Path(__file__).parent.parent.parent
        output_path = project_root / settings.generated_dir / f"{filename}.pdf"
        
        # Ensure directory exists
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        doc = SimpleDocTemplate(
            str(output_path),
            pagesize=letter,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=18
        )
        
        # Styles
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            spaceAfter=30
        )
        
        # Build content
        story = []
        
        # Add title
        lines = content.split('\n')
        if lines:
            title = Paragraph(lines[0], title_style)
            story.append(title)
            story.append(Spacer(1, 0.2*inch))
            
            # Add body
            body_text = '\n'.join(lines[1:])
            for para in body_text.split('\n\n'):
                if para.strip():
                    p = Paragraph(para.replace('\n', '<br/>'), styles['BodyText'])
                    story.append(p)
                    story.append(Spacer(1, 0.1*inch))
        
        doc.build(story)
        logger.info(f"PDF created: {output_path}")
        return str(output_path)
        
    except Exception as e:
        logger.error(f"Error creating PDF: {e}")
        raise

def create_docx(content: str, filename: str) -> str:
    """Create DOCX file from content"""
    try:
        # Get project root and create absolute path
        project_root = Path(__file__).parent.parent.parent
        output_path = project_root / settings.generated_dir / f"{filename}.docx"
        
        # Ensure directory exists
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        doc = Document()
        
        # Add content
        lines = content.split('\n')
        if lines:
            # Title
            title = doc.add_heading(lines[0], 0)
            title.alignment = 1  # Center
            
            # Body
            body_text = '\n'.join(lines[1:])
            for para in body_text.split('\n\n'):
                if para.strip():
                    p = doc.add_paragraph(para)
                    p.style.font.size = Pt(11)
        
        doc.save(str(output_path))
        logger.info(f"DOCX created: {output_path}")
        return str(output_path)
        
    except Exception as e:
        logger.error(f"Error creating DOCX: {e}")
        raise

def generate_file(content: str, file_format: str, task_id: str) -> str:
    """Generate file in specified format"""
    filename = f"assignment_{task_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    if file_format.lower() == 'pdf':
        return create_pdf(content, filename)
    elif file_format.lower() == 'docx':
        return create_docx(content, filename)
    else:
        raise ValueError(f"Unsupported format: {file_format}")
