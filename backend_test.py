#!/usr/bin/env python3
"""
Comprehensive Backend API Testing for ZIP Territory Pro
Tests all critical endpoints and business logic
"""

import requests
import sys
import json
import time
from datetime import datetime
from typing import Dict, Any, Optional

class ZipTerritoryAPITester:
    def __init__(self, base_url="https://zipterritory-hub.preview.emergentagent.com"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.token = None
        self.user_data = None
        self.tests_run = 0
        self.tests_passed = 0
        self.test_results = []

    def log_test(self, name: str, success: bool, details: str = "", response_data: Any = None):
        """Log test results"""
        self.tests_run += 1
        if success:
            self.tests_passed += 1
            print(f"✅ {name}: PASSED")
        else:
            print(f"❌ {name}: FAILED - {details}")
        
        self.test_results.append({
            "name": name,
            "success": success,
            "details": details,
            "response_data": response_data
        })

    def make_request(self, method: str, endpoint: str, data: Dict = None, expected_status: int = 200) -> tuple[bool, Dict]:
        """Make HTTP request with error handling"""
        url = f"{self.api_url}/{endpoint}"
        headers = {'Content-Type': 'application/json'}
        
        if self.token:
            headers['Authorization'] = f'Bearer {self.token}'

        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, timeout=30)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=headers, timeout=30)
            elif method == 'PUT':
                response = requests.put(url, json=data, headers=headers, timeout=30)
            elif method == 'DELETE':
                response = requests.delete(url, headers=headers, timeout=30)
            else:
                return False, {"error": f"Unsupported method: {method}"}

            success = response.status_code == expected_status
            
            try:
                response_data = response.json()
            except:
                response_data = {"raw_response": response.text, "status_code": response.status_code}

            return success, response_data

        except requests.exceptions.Timeout:
            return False, {"error": "Request timeout"}
        except requests.exceptions.ConnectionError:
            return False, {"error": "Connection error"}
        except Exception as e:
            return False, {"error": str(e)}

    def test_zip_availability_check(self):
        """Test ZIP code availability checking"""
        print("\n🔍 Testing ZIP Availability System...")
        
        # Test available ZIP codes
        test_zips = ["90210", "10001", "30301"]
        
        for zip_code in test_zips:
            success, response = self.make_request(
                'POST', 
                'zip-availability/check', 
                {"zip_code": zip_code}
            )
            
            if success and 'available' in response:
                self.log_test(
                    f"ZIP Availability Check - {zip_code}",
                    True,
                    f"Available: {response['available']}, Location: {response.get('location_info', {}).get('city', 'Unknown')}"
                )
            else:
                self.log_test(
                    f"ZIP Availability Check - {zip_code}",
                    False,
                    f"Failed to check availability: {response}",
                    response
                )

        # Test invalid ZIP format
        success, response = self.make_request(
            'POST', 
            'zip-availability/check', 
            {"zip_code": "invalid"}, 
            expected_status=400
        )
        self.log_test(
            "ZIP Availability - Invalid Format",
            success,
            "Should reject invalid ZIP format"
        )

    def test_user_registration(self):
        """Test user registration"""
        print("\n👤 Testing User Registration...")
        
        # Generate unique test user
        timestamp = int(time.time())
        test_email = f"test_user_{timestamp}@example.com"
        
        registration_data = {
            "email": test_email,
            "password": "TestPass123!",
            "first_name": "Test",
            "last_name": "User"
        }
        
        success, response = self.make_request(
            'POST',
            'auth/register',
            registration_data
        )
        
        if success and 'access_token' in response:
            self.token = response['access_token']
            self.user_data = response['user']
            self.log_test(
                "User Registration",
                True,
                f"Registered user: {test_email}"
            )
        else:
            self.log_test(
                "User Registration",
                False,
                f"Registration failed: {response}",
                response
            )

        # Test duplicate registration
        success, response = self.make_request(
            'POST',
            'auth/register',
            registration_data,
            expected_status=400
        )
        self.log_test(
            "Duplicate Registration Prevention",
            success,
            "Should prevent duplicate email registration"
        )

    def test_user_login(self):
        """Test user login"""
        print("\n🔐 Testing User Login...")
        
        if not self.user_data:
            self.log_test("User Login", False, "No user data available for login test")
            return

        login_data = {
            "email": self.user_data['email'],
            "password": "TestPass123!"
        }
        
        success, response = self.make_request(
            'POST',
            'auth/login',
            login_data
        )
        
        if success and 'access_token' in response:
            self.token = response['access_token']
            self.log_test(
                "User Login",
                True,
                f"Login successful for: {login_data['email']}"
            )
        else:
            self.log_test(
                "User Login",
                False,
                f"Login failed: {response}",
                response
            )

        # Test invalid login
        invalid_login = {
            "email": self.user_data['email'],
            "password": "WrongPassword"
        }
        
        success, response = self.make_request(
            'POST',
            'auth/login',
            invalid_login,
            expected_status=401
        )
        self.log_test(
            "Invalid Login Prevention",
            success,
            "Should reject invalid credentials"
        )

    def test_protected_routes(self):
        """Test protected route access"""
        print("\n🛡️ Testing Protected Routes...")
        
        # Test accessing protected route without token
        old_token = self.token
        self.token = None
        
        success, response = self.make_request(
            'GET',
            'auth/me',
            expected_status=401
        )
        self.log_test(
            "Protected Route - No Token",
            success,
            "Should reject access without token"
        )
        
        # Restore token and test valid access
        self.token = old_token
        
        success, response = self.make_request(
            'GET',
            'auth/me'
        )
        
        if success and 'email' in response:
            self.log_test(
                "Protected Route - Valid Token",
                True,
                f"Accessed user profile: {response['email']}"
            )
        else:
            self.log_test(
                "Protected Route - Valid Token",
                False,
                f"Failed to access protected route: {response}",
                response
            )

    def test_territory_assignment(self):
        """Test territory assignment system"""
        print("\n🏠 Testing Territory Assignment...")
        
        if not self.token:
            self.log_test("Territory Assignment", False, "No authentication token available")
            return

        # Test assigning a territory
        test_zip = "90210"
        
        success, response = self.make_request(
            'POST',
            'users/assign-territory',
            {"zip_code": test_zip}
        )
        
        if success:
            self.log_test(
                f"Territory Assignment - {test_zip}",
                True,
                f"Successfully assigned ZIP {test_zip}"
            )
            
            # Test duplicate assignment (should be allowed for same user)
            success, response = self.make_request(
                'POST',
                'users/assign-territory',
                {"zip_code": test_zip}
            )
            self.log_test(
                f"Duplicate Territory Assignment - {test_zip}",
                success,
                "Should allow same user to reassign same territory"
            )
            
        else:
            self.log_test(
                f"Territory Assignment - {test_zip}",
                False,
                f"Failed to assign territory: {response}",
                response
            )

    def test_zip_analysis_system(self):
        """Test ZIP analysis generation"""
        print("\n📊 Testing ZIP Analysis System...")
        
        if not self.token:
            self.log_test("ZIP Analysis", False, "No authentication token available")
            return

        test_zip = "30301"  # Atlanta ZIP
        
        # Start analysis
        success, response = self.make_request(
            'POST',
            'zip-analysis/start',
            {"zip_code": test_zip}
        )
        
        if success:
            self.log_test(
                f"ZIP Analysis Start - {test_zip}",
                True,
                "Analysis started successfully"
            )
            
            # Wait and check status
            print(f"⏳ Waiting for analysis to complete for ZIP {test_zip}...")
            max_wait = 120  # 2 minutes max wait
            wait_time = 0
            
            while wait_time < max_wait:
                time.sleep(5)
                wait_time += 5
                
                success, status_response = self.make_request(
                    'GET',
                    f'zip-analysis/status/{test_zip}'
                )
                
                if success and status_response.get('state') == 'done':
                    self.log_test(
                        f"ZIP Analysis Status - {test_zip}",
                        True,
                        f"Analysis completed in {wait_time} seconds"
                    )
                    
                    # Get final analysis data
                    success, analysis_data = self.make_request(
                        'GET',
                        f'zip-analysis/{test_zip}'
                    )
                    
                    if success and 'buyer_migration' in analysis_data:
                        self.log_test(
                            f"ZIP Analysis Data - {test_zip}",
                            True,
                            f"Retrieved analysis data with {len(analysis_data)} sections"
                        )
                    else:
                        self.log_test(
                            f"ZIP Analysis Data - {test_zip}",
                            False,
                            f"Failed to retrieve analysis data: {analysis_data}",
                            analysis_data
                        )
                    break
                    
                elif success and status_response.get('state') == 'failed':
                    self.log_test(
                        f"ZIP Analysis Status - {test_zip}",
                        False,
                        f"Analysis failed: {status_response.get('error', 'Unknown error')}",
                        status_response
                    )
                    break
                    
                print(f"   Status: {status_response.get('state', 'unknown')} - {status_response.get('overall_percent', 0)}%")
            
            if wait_time >= max_wait:
                self.log_test(
                    f"ZIP Analysis Timeout - {test_zip}",
                    False,
                    "Analysis did not complete within timeout period"
                )
                
        else:
            self.log_test(
                f"ZIP Analysis Start - {test_zip}",
                False,
                f"Failed to start analysis: {response}",
                response
            )

    def test_content_generation_platforms(self):
        """Test content generation for all 9 platforms"""
        print("\n🎨 Testing Content Generation Platforms...")
        
        if not self.token:
            self.log_test("Content Generation", False, "No authentication token available")
            return

        platforms = [
            "instagram", "facebook", "tiktok", "linkedin", 
            "youtube-shorts", "twitter", "snapchat", "blog", "email"
        ]
        
        test_zip = "30301"  # Use the ZIP we analyzed
        
        for platform in platforms:
            success, response = self.make_request(
                'POST',
                f'generate-platform-content/{platform}',
                {"zip_code": test_zip}
            )
            
            if success and 'summary' in response:
                self.log_test(
                    f"Content Generation - {platform.title()}",
                    True,
                    f"Generated content for {platform}"
                )
            else:
                self.log_test(
                    f"Content Generation - {platform.title()}",
                    False,
                    f"Failed to generate {platform} content: {response}",
                    response
                )

    def test_admin_endpoints(self):
        """Test admin-only endpoints (if user is admin)"""
        print("\n👑 Testing Admin Endpoints...")
        
        if not self.token or not self.user_data:
            self.log_test("Admin Endpoints", False, "No authentication available")
            return

        # Check if user is admin
        if self.user_data.get('role') != 'super_admin':
            print("   ℹ️ User is not admin, skipping admin endpoint tests")
            return

        # Test getting all users
        success, response = self.make_request(
            'GET',
            'admin/users'
        )
        
        if success and isinstance(response, list):
            self.log_test(
                "Admin - Get All Users",
                True,
                f"Retrieved {len(response)} users"
            )
        else:
            self.log_test(
                "Admin - Get All Users",
                False,
                f"Failed to get users: {response}",
                response
            )

    def run_all_tests(self):
        """Run comprehensive test suite"""
        print("🚀 Starting ZIP Territory Pro Backend API Tests")
        print(f"📡 Testing against: {self.base_url}")
        print("=" * 60)
        
        start_time = time.time()
        
        # Core functionality tests
        self.test_zip_availability_check()
        self.test_user_registration()
        self.test_user_login()
        self.test_protected_routes()
        self.test_territory_assignment()
        self.test_zip_analysis_system()
        self.test_content_generation_platforms()
        self.test_admin_endpoints()
        
        end_time = time.time()
        duration = end_time - start_time
        
        # Print summary
        print("\n" + "=" * 60)
        print("📊 TEST SUMMARY")
        print("=" * 60)
        print(f"⏱️  Total Duration: {duration:.1f} seconds")
        print(f"🧪 Tests Run: {self.tests_run}")
        print(f"✅ Tests Passed: {self.tests_passed}")
        print(f"❌ Tests Failed: {self.tests_run - self.tests_passed}")
        print(f"📈 Success Rate: {(self.tests_passed/self.tests_run*100):.1f}%")
        
        # Print failed tests
        failed_tests = [t for t in self.test_results if not t['success']]
        if failed_tests:
            print("\n❌ FAILED TESTS:")
            for test in failed_tests:
                print(f"   • {test['name']}: {test['details']}")
        
        print("\n" + "=" * 60)
        
        return self.tests_passed == self.tests_run

def main():
    """Main test execution"""
    tester = ZipTerritoryAPITester()
    
    try:
        success = tester.run_all_tests()
        return 0 if success else 1
    except KeyboardInterrupt:
        print("\n⚠️ Tests interrupted by user")
        return 1
    except Exception as e:
        print(f"\n💥 Test suite crashed: {str(e)}")
        return 1

if __name__ == "__main__":
    sys.exit(main())