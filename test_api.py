"""Simple test script for the Job Tracker API."""
import requests
import json

BASE_URL = "http://localhost:5000"

def test_endpoints():
    """Test all API endpoints."""
    print("Testing Job Tracker API...\n")
    
    # Test 1: Root endpoint
    print("1. Testing GET /")
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {json.dumps(response.json(), indent=2)}\n")
    except Exception as e:
        print(f"   ERROR: {e}\n")
    
    # Test 2: List applications (should be empty initially)
    print("2. Testing GET /applications")
    try:
        response = requests.get(f"{BASE_URL}/applications")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {json.dumps(response.json(), indent=2)}\n")
    except Exception as e:
        print(f"   ERROR: {e}\n")
    
    # Test 3: Add an application
    print("3. Testing POST /applications")
    try:
        data = {
            "company": "Google",
            "role": "Software Engineer",
            "platform": "LinkedIn",
            "status": "applied"
        }
        response = requests.post(f"{BASE_URL}/applications", json=data)
        print(f"   Status: {response.status_code}")
        print(f"   Response: {json.dumps(response.json(), indent=2)}\n")
        app_id = response.json().get('id')
    except Exception as e:
        print(f"   ERROR: {e}\n")
        app_id = None
    
    # Test 4: Update application (if we got an ID)
    if app_id:
        print(f"4. Testing PUT /applications/{app_id}")
        try:
            data = {"status": "interview"}
            response = requests.put(f"{BASE_URL}/applications/{app_id}", json=data)
            print(f"   Status: {response.status_code}")
            print(f"   Response: {json.dumps(response.json(), indent=2)}\n")
        except Exception as e:
            print(f"   ERROR: {e}\n")
        
        # Test 5: Delete application
        print(f"5. Testing DELETE /applications/{app_id}")
        try:
            response = requests.delete(f"{BASE_URL}/applications/{app_id}")
            print(f"   Status: {response.status_code}")
            print(f"   Response: {json.dumps(response.json(), indent=2)}\n")
        except Exception as e:
            print(f"   ERROR: {e}\n")
    
    print("Testing complete!")

if __name__ == "__main__":
    test_endpoints()

