from pydantic_settings import BaseSettings
from pathlib import Path
import os

class Settings(BaseSettings):
    # LLM Configuration
    groq_api_key: str
    groq_model: str = "llama-3.3-70b-versatile"
    
    # Email Configuration
    smtp_host: str
    smtp_port: int
    smtp_email: str
    smtp_password: str
    
    # Paths
    upload_dir: str = "data/uploads"
    generated_dir: str = "data/generated"
    log_dir: str = "logs"
    chroma_db_dir: str = "db/chroma_db"
    
    # RAG Configuration
    chunk_size: int = 1000
    chunk_overlap: int = 200
    top_k_results: int = 3
    
    class Config:
        # Look for .env file in parent directory (project root)
        env_file = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), ".env")
        case_sensitive = False

settings = Settings()

# Ensure directories exist (use absolute paths from project root)
project_root = Path(__file__).parent.parent.parent
Path(project_root / settings.upload_dir).mkdir(parents=True, exist_ok=True)
Path(project_root / settings.generated_dir).mkdir(parents=True, exist_ok=True)
Path(project_root / settings.log_dir).mkdir(parents=True, exist_ok=True)
Path(project_root / settings.chroma_db_dir).mkdir(parents=True, exist_ok=True)
