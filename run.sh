#!/bin/bash

echo "Starting MCP Smart Productivity Agent..."

# Create necessary directories
mkdir -p data/uploads data/generated logs db/chroma_db

# Start backend
echo "Starting FastAPI backend..."
cd backend
python -m uvicorn app.main:app --reload --port 8000 &
BACKEND_PID=$!

# Wait for backend to start
sleep 3

# Start frontend
echo "Starting Streamlit frontend..."
cd ../frontend
streamlit run streamlit_app/app.py &
FRONTEND_PID=$!

echo "Backend running on http://localhost:8000"
echo "Frontend running on http://localhost:8501"
echo "Press Ctrl+C to stop both services"

# Wait for both processes
wait $BACKEND_PID $FRONTEND_PID
