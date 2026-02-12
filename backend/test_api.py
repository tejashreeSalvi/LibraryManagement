"""
Simple test script to verify API endpoints
Run this after starting the Flask server to test basic functionality
"""

import requests
import json

BASE_URL = 'http://localhost:5000/api'

def test_health():
    """Test health endpoint"""
    print("Testing health endpoint...")
    try:
        response = requests.get(f'{BASE_URL}/health')
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_admin_login():
    """Test admin login"""
    print("\nTesting admin login...")
    try:
        data = {
            'email': 'admin@example.com',
            'password': 'admin123'
        }
        response = requests.post(f'{BASE_URL}/admin/login', json=data)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_add_sample_book():
    """Test adding a sample book"""
    print("\nTesting add book...")
    try:
        data = {
            'title': 'Test Book',
            'author': 'Test Author',
            'isbn': '978-0000000000',
            'quantity': 5,
            'category': 'Fiction'
        }
        response = requests.post(f'{BASE_URL}/books', json=data)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 201
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_get_books():
    """Test getting all books"""
    print("\nTesting get books...")
    try:
        response = requests.get(f'{BASE_URL}/books')
        print(f"Status: {response.status_code}")
        books = response.json()
        print(f"Number of books: {len(books)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_add_sample_student():
    """Test adding a sample student"""
    print("\nTesting add student...")
    try:
        data = {
            'name': 'Test Student',
            'email': 'test@student.com',
            'roll_number': 'TEST001'
        }
        response = requests.post(f'{BASE_URL}/students', json=data)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 201
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_dashboard():
    """Test dashboard endpoint"""
    print("\nTesting dashboard...")
    try:
        response = requests.get(f'{BASE_URL}/dashboard')
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def run_tests():
    """Run all tests"""
    print("Library Management System API Tests")
    print("=" * 40)
    
    tests = [
        test_health,
        test_admin_login,
        test_add_sample_book,
        test_get_books,
        test_add_sample_student,
        test_dashboard
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 40)
    print(f"Tests passed: {passed}/{total}")
    
    if passed == total:
        print("All tests passed! 🎉")
    else:
        print("Some tests failed. Check the Flask server is running on localhost:5000")

if __name__ == "__main__":
    run_tests()