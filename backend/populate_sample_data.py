"""
Sample data script to populate the library management system with initial data
Run this after setting up the database to add sample books and students
"""

import requests
import json

BASE_URL = 'http://localhost:5000/api'

# Sample books data
SAMPLE_BOOKS = [
    {
        'title': 'The Great Gatsby',
        'author': 'F. Scott Fitzgerald',
        'isbn': '978-0743273565',
        'quantity': 5,
        'category': 'Fiction'
    },
    {
        'title': 'Clean Code: A Handbook of Agile Software Craftsmanship',
        'author': 'Robert C. Martin',
        'isbn': '978-0132350884',
        'quantity': 3,
        'category': 'Technology'
    },
    {
        'title': 'Sapiens: A Brief History of Humankind',
        'author': 'Yuval Noah Harari',
        'isbn': '978-0062316110',
        'quantity': 4,
        'category': 'Non-Fiction'
    },
    {
        'title': 'Introduction to Algorithms',
        'author': 'Thomas H. Cormen',
        'isbn': '978-0262033848',
        'quantity': 2,
        'category': 'Technology'
    },
    {
        'title': 'To Kill a Mockingbird',
        'author': 'Harper Lee',
        'isbn': '978-0060935467',
        'quantity': 6,
        'category': 'Fiction'
    },
    {
        'title': 'A Brief History of Time',
        'author': 'Stephen Hawking',
        'isbn': '978-0553380163',
        'quantity': 3,
        'category': 'Science'
    },
    {
        'title': 'The Pragmatic Programmer',
        'author': 'Andrew Hunt',
        'isbn': '978-0201616224',
        'quantity': 4,
        'category': 'Technology'
    },
    {
        'title': '1984',
        'author': 'George Orwell',
        'isbn': '978-0452284234',
        'quantity': 5,
        'category': 'Fiction'
    }
]

# Sample students data
SAMPLE_STUDENTS = [
    {
        'name': 'John Smith',
        'email': 'john.smith@university.edu',
        'roll_number': 'CS001'
    },
    {
        'name': 'Jane Doe',
        'email': 'jane.doe@university.edu',
        'roll_number': 'CS002'
    },
    {
        'name': 'Mike Johnson',
        'email': 'mike.johnson@university.edu',
        'roll_number': 'CS003'
    },
    {
        'name': 'Sarah Wilson',
        'email': 'sarah.wilson@university.edu',
        'roll_number': 'CS004'
    },
    {
        'name': 'David Brown',
        'email': 'david.brown@university.edu',
        'roll_number': 'CS005'
    },
    {
        'name': 'Emily Davis',
        'email': 'emily.davis@university.edu',
        'roll_number': 'CS006'
    },
    {
        'name': 'Alex Martinez',
        'email': 'alex.martinez@university.edu',
        'roll_number': 'CS007'
    },
    {
        'name': 'Lisa Anderson',
        'email': 'lisa.anderson@university.edu',
        'roll_number': 'CS008'
    }
]


def add_books():
    """Add sample books to the database"""
    print("Adding sample books...")
    success_count = 0

    for book in SAMPLE_BOOKS:
        try:
            response = requests.post(f'{BASE_URL}/books', json=book)
            if response.status_code == 201:
                success_count += 1
                print(f"✓ Added book: {book['title']}")
            else:
                print(
                    f"✗ Failed to add book: {book['title']} - {response.json().get('error', 'Unknown error')}")
        except Exception as e:
            print(f"✗ Error adding book {book['title']}: {e}")

    print(f"\nBooks added successfully: {success_count}/{len(SAMPLE_BOOKS)}")


def add_students():
    """Add sample students to the database"""
    print("\nAdding sample students...")
    success_count = 0

    for student in SAMPLE_STUDENTS:
        try:
            response = requests.post(f'{BASE_URL}/students', json=student)
            if response.status_code == 201:
                success_count += 1
                print(f"✓ Added student: {student['name']}")
            else:
                print(
                    f"✗ Failed to add student: {student['name']} - {response.json().get('error', 'Unknown error')}")
        except Exception as e:
            print(f"✗ Error adding student {student['name']}: {e}")

    print(
        f"\nStudents added successfully: {success_count}/{len(SAMPLE_STUDENTS)}")


def check_api_health():
    """Check if the API is running"""
    try:
        response = requests.get(f'{BASE_URL}/health', timeout=5)
        return response.status_code == 200
    except:
        return False


def main():
    """Main function to populate sample data"""
    print("Library Management System - Sample Data Population")
    print("=" * 55)

    # Check if API is running
    if not check_api_health():
        print("Error: API server is not running!")
        print("Please start the Flask server first: python app.py")
        return

    print("API server is running")

    # Add sample data
    add_books()
    add_students()

    print("\n" + "=" * 55)
    print("Sample data population completed!")
    print("\nYou can now:")
    print("1. Start the React frontend: cd frontend && npm run dev")
    print("2. Login with: admin@library.com / admin123")
    print("3. Explore the books and students sections")
    print("4. Try issuing books to students")


if __name__ == "__main__":
    main()
