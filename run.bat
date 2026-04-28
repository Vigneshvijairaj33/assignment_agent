@echo off
echo Starting MCP Smart Productivity Agent...

REM Create necessary directories
if not exist "data\uploads" mkdir data\uploads
if not exist "data\generated" mkdir data\generated
if not exist "logs" mkdir logs
if not exist "db\chroma_db" mkdir db\chroma_db

echo.
echo Starting FastAPI backend...
start cmd /k "cd backend && python -m uvicorn app.main:app --reload --port 8000"

timeout /t 3 /nobreak > nul

echo.
echo Starting Streamlit frontend...
start cmd /k "cd frontend && streamlit run streamlit_app/app.py"

echo.
echo Backend running on http://localhost:8000
echo Frontend running on http://localhost:8501
echo.
echo Press any key to exit...
pause > nul
