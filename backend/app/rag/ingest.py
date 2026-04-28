from pathlib import Path
from typing import List, Dict
import uuid
from pypdf import PdfReader
from app.config import settings
from app.utils.logger import logger

def chunk_text(text: str, chunk_size: int = None, overlap: int = None) -> List[str]:
    """Split text into chunks with overlap"""
    chunk_size = chunk_size or settings.chunk_size
    overlap = overlap or settings.chunk_overlap
    
    chunks = []
    start = 0
    text_length = len(text)
    
    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap
    
    return chunks

def extract_text_from_pdf(file_path: str) -> str:
    """Extract text from PDF file"""
    try:
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        logger.error(f"Error extracting PDF text: {e}")
        raise

def extract_text_from_txt(file_path: str) -> str:
    """Extract text from TXT file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        logger.error(f"Error reading text file: {e}")
        raise

def process_document(file_path: str) -> Dict:
    """Process document and prepare for ingestion"""
    file_path = Path(file_path)
    
    # Extract text based on file type
    if file_path.suffix.lower() == '.pdf':
        text = extract_text_from_pdf(str(file_path))
    elif file_path.suffix.lower() == '.txt':
        text = extract_text_from_txt(str(file_path))
    else:
        raise ValueError(f"Unsupported file type: {file_path.suffix}")
    
    # Chunk text
    chunks = chunk_text(text)
    
    # Prepare metadata
    metadatas = [
        {
            "source": file_path.name,
            "chunk_index": i,
            "total_chunks": len(chunks)
        }
        for i in range(len(chunks))
    ]
    
    # Generate IDs
    ids = [f"{file_path.stem}_{uuid.uuid4().hex[:8]}_{i}" for i in range(len(chunks))]
    
    logger.info(f"Processed {file_path.name}: {len(chunks)} chunks created")
    
    return {
        "texts": chunks,
        "metadatas": metadatas,
        "ids": ids,
        "filename": file_path.name
    }
