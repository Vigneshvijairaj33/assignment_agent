#!/usr/bin/env python3
"""
Example Usage Script
Demonstrates how to use the API programmatically
"""
import requests
import json
from datetime import datetime, timedelta
from pathlib import Path

API_BASE_URL = "http://localhost:8000/api"

def check_health():
    """Check if backend is running"""
    try:
        response = requests.get(f"{API_BASE_URL}/health")
        if response.status_code == 200:
            print("✅ Backend is running")
            data = response.json()
            print(f"   RAG Documents: {data.get('rag_documents', 0)}")
            return True
        else:
            print("❌ Backend returned error")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Backend is not running")
        print("   Start it with: cd backend && uvicorn app.main:app --reload")
        return False

def upload_document(file_path):
    """Upload a document for RAG"""
    print(f"\nUploading document: {file_path}")
    
    if not Path(file_path).exists():
        print(f"❌ File not found: {file_path}")
        return False
    
    try:
        with open(file_path, 'rb') as f:
            files = {'file': (Path(file_path).name, f)}
            response = requests.post(f"{API_BASE_URL}/upload", files=files)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Upload successful")
            print(f"   Chunks created: {data['chunks_created']}")
            return True
        else:
            print(f"❌ Upload failed: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def generate_task(topic, email, use_rag=True, schedule_hours=0):
    """Generate an assignment task"""
    print(f"\nGenerating task...")
    print(f"   Topic: {topic}")
    print(f"   Email: {email}")
    print(f"   Use RAG: {use_rag}")
    
    # Prepare request
    payload = {
        "topic": topic,
        "email": email,
        "use_rag": use_rag,
        "file_format": "pdf"
    }
    
    # Add schedule if specified
    if schedule_hours > 0:
        schedule_time = datetime.now() + timedelta(hours=schedule_hours)
        payload["schedule_time"] = schedule_time.isoformat()
        print(f"   Scheduled for: {schedule_time}")
    else:
        print(f"   Send: Immediately")
    
    try:
        response = requests.post(
            f"{API_BASE_URL}/generate-task",
            json=payload
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"\n✅ Task created successfully")
            print(f"   Task ID: {data['task_id']}")
            print(f"   Status: {data['status']}")
            print(f"   Message: {data['message']}")
            return data['task_id']
        else:
            print(f"❌ Task creation failed: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def check_task_status(task_id):
    """Check status of a task"""
    print(f"\nChecking task status: {task_id}")
    
    try:
        response = requests.get(f"{API_BASE_URL}/status/{task_id}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Task found")
            print(f"   Status: {data['status']}")
            print(f"   Created: {data['created_at']}")
            
            if data.get('completed_at'):
                print(f"   Completed: {data['completed_at']}")
            
            if data.get('steps'):
                print(f"\n   Execution Steps:")
                for i, step in enumerate(data['steps'], 1):
                    print(f"   {i}. {step['action']} - {step['status']}")
            
            return True
        else:
            print(f"❌ Task not found")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    """Run example workflow"""
    print("=" * 60)
    print("MCP Smart Productivity Agent - Example Usage")
    print("=" * 60)
    
    # Check if backend is running
    if not check_health():
        return
    
    print("\n" + "=" * 60)
    print("Example 1: Generate task WITHOUT RAG")
    print("=" * 60)
    
    task_id_1 = generate_task(
        topic="Introduction to Machine Learning",
        email="student@example.com",
        use_rag=False
    )
    
    if task_id_1:
        check_task_status(task_id_1)
    
    print("\n" + "=" * 60)
    print("Example 2: Upload document and generate WITH RAG")
    print("=" * 60)
    
    # Upload sample document
    sample_doc = "data/uploads/sample_document.txt"
    if upload_document(sample_doc):
        task_id_2 = generate_task(
            topic="Python Data Structures Assignment",
            email="student@example.com",
            use_rag=True
        )
        
        if task_id_2:
            check_task_status(task_id_2)
    
    print("\n" + "=" * 60)
    print("Example 3: Schedule task for future")
    print("=" * 60)
    
    task_id_3 = generate_task(
        topic="Advanced Python Programming",
        email="student@example.com",
        use_rag=True,
        schedule_hours=2  # Schedule 2 hours from now
    )
    
    if task_id_3:
        check_task_status(task_id_3)
    
    print("\n" + "=" * 60)
    print("Examples completed!")
    print("=" * 60)
    print("\nNote: These are demo examples.")
    print("Update the email addresses to real ones to receive emails.")
    print("\nFor interactive usage, open: http://localhost:8501")

if __name__ == "__main__":
    main()
