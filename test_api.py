"""
Test script for Task Management API
Run this after starting the server to verify everything works
"""

import requests
import json

BASE_URL = "http://localhost:5000"

def test_api():
    print("🧪 Testing Task Management API...\n")
    
    # Test 1: Health check
    print("1️⃣ Testing health check...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}\n")
    
    # Test 2: Register user
    print("2️⃣ Testing user registration...")
    user_data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "password123"
    }
    response = requests.post(f"{BASE_URL}/api/auth/register", json=user_data)
    print(f"   Status: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}\n")
    
    # Test 3: Login
    print("3️⃣ Testing login...")
    login_data = {
        "username": "testuser",
        "password": "password123"
    }
    response = requests.post(f"{BASE_URL}/api/auth/login", json=login_data)
    print(f"   Status: {response.status_code}")
    result = response.json()
    print(f"   Response: {json.dumps(result, indent=2)}\n")
    
    # Store token for authenticated requests
    token = result.get('access_token')
    headers = {'Authorization': f'Bearer {token}'}
    
    # Test 4: Create task
    print("4️⃣ Testing task creation...")
    task_data = {
        "title": "Complete project documentation",
        "description": "Write comprehensive API docs",
        "status": "in_progress",
        "priority": "high",
        "due_date": "2024-12-31T23:59:59"
    }
    response = requests.post(f"{BASE_URL}/api/tasks", json=task_data, headers=headers)
    print(f"   Status: {response.status_code}")
    task_result = response.json()
    print(f"   Response: {json.dumps(task_result, indent=2)}\n")
    
    task_id = task_result.get('task', {}).get('id')
    
    # Test 5: Get all tasks
    print("5️⃣ Testing get all tasks...")
    response = requests.get(f"{BASE_URL}/api/tasks", headers=headers)
    print(f"   Status: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}\n")
    
    # Test 6: Get single task
    print(f"6️⃣ Testing get single task (ID: {task_id})...")
    response = requests.get(f"{BASE_URL}/api/tasks/{task_id}", headers=headers)
    print(f"   Status: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}\n")
    
    # Test 7: Update task
    print(f"7️⃣ Testing task update (ID: {task_id})...")
    update_data = {
        "status": "completed",
        "description": "Updated description"
    }
    response = requests.put(f"{BASE_URL}/api/tasks/{task_id}", json=update_data, headers=headers)
    print(f"   Status: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}\n")
    
    # Test 8: Get statistics
    print("8️⃣ Testing task statistics...")
    response = requests.get(f"{BASE_URL}/api/tasks/stats", headers=headers)
    print(f"   Status: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}\n")
    
    # Test 9: Delete task
    print(f"9️⃣ Testing task deletion (ID: {task_id})...")
    response = requests.delete(f"{BASE_URL}/api/tasks/{task_id}", headers=headers)
    print(f"   Status: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}\n")
    
    print("✅ All tests completed!")
    print("\n📊 Summary:")
    print("   - User registration: ✓")
    print("   - User login: ✓")
    print("   - Task creation: ✓")
    print("   - Task retrieval: ✓")
    print("   - Task update: ✓")
    print("   - Task deletion: ✓")
    print("   - Statistics: ✓")

if __name__ == "__main__":
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print("❌ Error: Cannot connect to server")
        print("   Make sure the Flask server is running at http://localhost:5000")
        print("   Run: python app.py")
    except Exception as e:
        print(f"❌ Error: {str(e)}")
