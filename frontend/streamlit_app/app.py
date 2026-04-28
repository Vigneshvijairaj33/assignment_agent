import streamlit as st
import requests
from datetime import datetime, timedelta
from pathlib import Path

# Configuration
API_BASE_URL = "http://localhost:8000/api"

# Page config
st.set_page_config(
    page_title="MCP Smart Productivity Agent",
    page_icon="🤖",
    layout="wide"
)

# Title
st.title("🤖 MCP Smart Productivity Agent")
st.markdown("Generate AI-powered assignments with RAG enhancement")

# Sidebar
with st.sidebar:
    st.header("📊 System Status")
    
    try:
        health = requests.get(f"{API_BASE_URL}/health").json()
        st.success("✅ System Online")
        st.metric("RAG Documents", health.get("rag_documents", 0))
    except:
        st.error("❌ Backend Offline")
    
    st.divider()
    
    st.header("📚 Upload Documents")
    st.markdown("Upload reference materials for RAG")
    
    uploaded_file = st.file_uploader(
        "Choose PDF or TXT file",
        type=['pdf', 'txt'],
        help="Upload documents to enhance content generation"
    )
    
    if uploaded_file and st.button("Upload to RAG"):
        with st.spinner("Processing document..."):
            try:
                files = {"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
                response = requests.post(f"{API_BASE_URL}/upload", files=files)
                
                if response.status_code == 200:
                    result = response.json()
                    st.success(f"✅ {result['message']}")
                    st.info(f"Created {result['chunks_created']} chunks")
                else:
                    st.error(f"Upload failed: {response.text}")
            except Exception as e:
                st.error(f"Error: {str(e)}")

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    st.header("📝 Generate Assignment")
    
    # Input form
    with st.form("assignment_form"):
        topic = st.text_input(
            "Assignment Topic",
            placeholder="e.g., Python Data Structures and Algorithms",
            help="Enter the topic for the assignment"
        )
        
        email = st.text_input(
            "Recipient Email",
            placeholder="student@example.com",
            help="Email address to send the assignment"
        )
        
        col_a, col_b = st.columns(2)
        
        with col_a:
            use_rag = st.checkbox(
                "Use RAG Enhancement",
                value=True,
                help="Use uploaded documents to enhance content"
            )
        
        with col_b:
            file_format = st.selectbox(
                "File Format",
                options=["pdf", "docx"],
                help="Output file format"
            )
        
        st.subheader("⏰ Schedule")
        
        schedule_option = st.radio(
            "When to send?",
            options=["Send Immediately", "Schedule for Later"],
            horizontal=True
        )
        
        schedule_time = None
        if schedule_option == "Schedule for Later":
            col_date, col_time = st.columns(2)
            
            with col_date:
                schedule_date = st.date_input(
                    "Date",
                    value=datetime.now().date() + timedelta(days=1),
                    min_value=datetime.now().date()
                )
            
            with col_time:
                schedule_time_input = st.time_input(
                    "Time",
                    value=datetime.now().time()
                )
            
            schedule_time = datetime.combine(schedule_date, schedule_time_input)
        
        submitted = st.form_submit_button("🚀 Generate & Send", use_container_width=True)
    
    # Handle submission
    if submitted:
        if not topic:
            st.error("Please enter a topic")
        elif not email:
            st.error("Please enter an email address")
        else:
            with st.spinner("Processing your request..."):
                try:
                    # Prepare request
                    payload = {
                        "topic": topic,
                        "email": email,
                        "use_rag": use_rag,
                        "file_format": file_format,
                        "schedule_time": schedule_time.isoformat() if schedule_time else None
                    }
                    
                    # Send request
                    response = requests.post(
                        f"{API_BASE_URL}/generate-task",
                        json=payload
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        
                        st.success("✅ Task Created Successfully!")
                        
                        # Display results
                        st.info(f"**Task ID:** {result['task_id']}")
                        st.info(f"**Status:** {result['status']}")
                        st.info(f"**Message:** {result['message']}")
                        
                        # Store task ID in session
                        if 'task_ids' not in st.session_state:
                            st.session_state.task_ids = []
                        st.session_state.task_ids.append(result['task_id'])
                        
                    else:
                        st.error(f"Request failed: {response.text}")
                        
                except Exception as e:
                    st.error(f"Error: {str(e)}")

with col2:
    st.header("📋 Task Status")
    
    # Task ID input
    task_id_input = st.text_input(
        "Enter Task ID",
        placeholder="task_xxxxxxxx",
        help="Enter task ID to check status"
    )
    
    if st.button("Check Status", use_container_width=True):
        if task_id_input:
            try:
                response = requests.get(f"{API_BASE_URL}/status/{task_id_input}")
                
                if response.status_code == 200:
                    status_data = response.json()
                    
                    st.success(f"Status: {status_data['status']}")
                    st.text(f"Created: {status_data['created_at']}")
                    
                    if status_data.get('completed_at'):
                        st.text(f"Completed: {status_data['completed_at']}")
                    
                    # Show steps
                    if status_data.get('steps'):
                        st.subheader("Execution Steps")
                        for step in status_data['steps']:
                            with st.expander(f"{step['action']} - {step['status']}"):
                                st.text(f"Time: {step['timestamp']}")
                                if step.get('details'):
                                    st.json(step['details'])
                else:
                    st.error("Task not found")
                    
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    st.divider()
    
    # Recent tasks
    if 'task_ids' in st.session_state and st.session_state.task_ids:
        st.subheader("Recent Tasks")
        for tid in reversed(st.session_state.task_ids[-5:]):
            if st.button(tid, key=f"btn_{tid}", use_container_width=True):
                st.session_state.selected_task = tid
                st.rerun()

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: gray;'>
    <p>MCP Smart Productivity Agent v1.0 | Powered by Groq, LangGraph & ChromaDB</p>
</div>
""", unsafe_allow_html=True)
