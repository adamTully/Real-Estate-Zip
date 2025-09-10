#!/usr/bin/env python3
"""
Quick Backend API Test for ZIP Territory Pro
"""

import requests
import sys
import json
import time

def test_backend_health():
    """Quick health check of backend APIs"""
    base_url = "https://zipterritory-hub.preview.emergentagent.com/api"
    
    print("🚀 Quick Backend Health Check")
    print("=" * 50)
    
    tests = []
    
    # Test 1: ZIP Availability Check
    try:
        response = requests.post(
            f"{base_url}/zip-availability/check",
            json={"zip_code": "90210"},
            timeout=10
        )
        if response.status_code == 200:
            data = response.json()
            tests.append(("ZIP Availability API", True, f"Status: {response.status_code}, Available: {data.get('available')}"))
        else:
            tests.append(("ZIP Availability API", False, f"Status: {response.status_code}"))
    except Exception as e:
        tests.append(("ZIP Availability API", False, f"Error: {str(e)}"))
    
    # Test 2: User Registration
    try:
        timestamp = int(time.time())
        response = requests.post(
            f"{base_url}/auth/register",
            json={
                "email": f"test_{timestamp}@example.com",
                "password": "TestPass123!",
                "first_name": "Test",
                "last_name": "User"
            },
            timeout=10
        )
        if response.status_code == 200:
            data = response.json()
            token = data.get('access_token')
            tests.append(("User Registration API", True, f"Status: {response.status_code}, Token: {'Yes' if token else 'No'}"))
            
            # Test 3: Protected Route with Token
            if token:
                try:
                    response = requests.get(
                        f"{base_url}/auth/me",
                        headers={"Authorization": f"Bearer {token}"},
                        timeout=10
                    )
                    if response.status_code == 200:
                        tests.append(("Protected Route API", True, f"Status: {response.status_code}"))
                    else:
                        tests.append(("Protected Route API", False, f"Status: {response.status_code}"))
                except Exception as e:
                    tests.append(("Protected Route API", False, f"Error: {str(e)}"))
        else:
            tests.append(("User Registration API", False, f"Status: {response.status_code}"))
    except Exception as e:
        tests.append(("User Registration API", False, f"Error: {str(e)}"))
    
    # Test 4: Invalid ZIP Format
    try:
        response = requests.post(
            f"{base_url}/zip-availability/check",
            json={"zip_code": "invalid"},
            timeout=10
        )
        if response.status_code == 400:
            tests.append(("Invalid ZIP Validation", True, f"Status: {response.status_code} (correctly rejected)"))
        else:
            tests.append(("Invalid ZIP Validation", False, f"Status: {response.status_code} (should be 400)"))
    except Exception as e:
        tests.append(("Invalid ZIP Validation", False, f"Error: {str(e)}"))
    
    # Print results
    passed = 0
    total = len(tests)
    
    for test_name, success, details in tests:
        if success:
            print(f"✅ {test_name}: {details}")
            passed += 1
        else:
            print(f"❌ {test_name}: {details}")
    
    print("=" * 50)
    print(f"📊 Results: {passed}/{total} tests passed ({passed/total*100:.1f}%)")
    
    return passed == total

if __name__ == "__main__":
    success = test_backend_health()
    sys.exit(0 if success else 1)