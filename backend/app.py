from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from datetime import datetime, timedelta
import bcrypt
from config import Config

app = Flask(__name__)
CORS(app)

# MongoDB connection with ServerApi
try:
    client = MongoClient(Config.MONGODB_URI, server_api=ServerApi('1'))
    # Test the connection
    client.admin.command('ping')
    print("✅ Pinged your deployment. You successfully connected to MongoDB Atlas!")
    db = client[Config.DATABASE_NAME]
except Exception as e:
    print(f"❌ Failed to connect to MongoDB Atlas: {e}")
    print("Please check your MONGODB_URI in .env file and ensure credentials are correct")
    exit(1)

# Collections
admins = db[Config.ADMIN_COLLECTION]
books = db[Config.BOOKS_COLLECTION]
students = db[Config.STUDENTS_COLLECTION]
issues = db[Config.ISSUES_COLLECTION]

# Helper function to hash password


def hash_password(password):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())


def check_password(password, hashed):
    return bcrypt.checkpw(password.encode('utf-8'), hashed)

# Initialize admin user if doesn't exist


def initialize_admin():
    if admins.count_documents({}) == 0:
        # Create admin with environment variables or manual setup
        admin_email = os.getenv('ADMIN_EMAIL', 'admin@example.com')
        admin_password = os.getenv('ADMIN_PASSWORD', 'changepassword123')
        admin_data = {
            'email': admin_email,
            'password': hash_password(admin_password),
            'created_at': datetime.now()
        }
        admins.insert_one(admin_data)
        print(f"Default admin created: {admin_email} / Check environment variables for password")

# Routes


@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'OK', 'message': 'Library Management System API is running'})

# Authentication Routes


@app.route('/api/admin/login', methods=['POST'])
def admin_login():
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')

        if not email or not password:
            return jsonify({'error': 'Email and password are required'}), 400

        admin = admins.find_one({'email': email})
        if not admin or not check_password(password, admin['password']):
            return jsonify({'error': 'Invalid credentials'}), 401

        return jsonify({
            'message': 'Login successful',
            'admin': {'email': admin['email']}
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Book Management Routes


@app.route('/api/books', methods=['GET'])
def get_books():
    try:
        search = request.args.get('search', '')
        if search:
            books_list = list(books.find({
                'title': {'$regex': search, '$options': 'i'}
            }))
        else:
            books_list = list(books.find())

        # Convert ObjectId to string
        for book in books_list:
            book['_id'] = str(book['_id'])

        return jsonify(books_list)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/books', methods=['POST'])
def add_book():
    try:
        data = request.get_json()

        # Validate required fields
        required_fields = ['title', 'author', 'isbn', 'quantity', 'category']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'{field} is required'}), 400

        # Check if ISBN already exists
        existing_book = books.find_one({'isbn': data['isbn']})
        if existing_book:
            return jsonify({'error': 'Book with this ISBN already exists'}), 400

        book_data = {
            'title': data['title'],
            'author': data['author'],
            'isbn': data['isbn'],
            'quantity': int(data['quantity']),
            'available_quantity': int(data['quantity']),
            'category': data['category'],
            'created_at': datetime.now()
        }

        result = books.insert_one(book_data)
        book_data['_id'] = str(result.inserted_id)

        return jsonify({'message': 'Book added successfully', 'book': book_data}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/books/<book_id>', methods=['PUT'])
def update_book(book_id):
    try:
        from bson import ObjectId
        data = request.get_json()

        # Find the book
        book = books.find_one({'_id': ObjectId(book_id)})
        if not book:
            return jsonify({'error': 'Book not found'}), 404

        # Calculate available quantity based on new total quantity
        issued_count = book['quantity'] - book['available_quantity']
        new_available = int(data['quantity']) - issued_count

        if new_available < 0:
            return jsonify({'error': 'Cannot reduce quantity below issued books count'}), 400

        update_data = {
            'title': data['title'],
            'author': data['author'],
            'isbn': data['isbn'],
            'quantity': int(data['quantity']),
            'available_quantity': new_available,
            'category': data['category'],
            'updated_at': datetime.now()
        }

        books.update_one({'_id': ObjectId(book_id)}, {'$set': update_data})

        return jsonify({'message': 'Book updated successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/books/<book_id>', methods=['DELETE'])
def delete_book(book_id):
    try:
        from bson import ObjectId

        # Check if book has active issues
        active_issues = issues.find_one({
            'book_id': book_id,
            'return_date': None
        })

        if active_issues:
            return jsonify({'error': 'Cannot delete book with active issues'}), 400

        result = books.delete_one({'_id': ObjectId(book_id)})
        if result.deleted_count == 0:
            return jsonify({'error': 'Book not found'}), 404

        return jsonify({'message': 'Book deleted successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Student Management Routes


@app.route('/api/students', methods=['GET'])
def get_students():
    try:
        students_list = list(students.find())

        # Convert ObjectId to string
        for student in students_list:
            student['_id'] = str(student['_id'])

        return jsonify(students_list)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/students', methods=['POST'])
def add_student():
    try:
        data = request.get_json()

        # Validate required fields
        required_fields = ['name', 'email', 'roll_number']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'{field} is required'}), 400

        # Check if email or roll number already exists
        existing_student = students.find_one({
            '$or': [
                {'email': data['email']},
                {'roll_number': data['roll_number']}
            ]
        })

        if existing_student:
            return jsonify({'error': 'Student with this email or roll number already exists'}), 400

        student_data = {
            'name': data['name'],
            'email': data['email'],
            'roll_number': data['roll_number'],
            'created_at': datetime.now()
        }

        result = students.insert_one(student_data)
        student_data['_id'] = str(result.inserted_id)

        return jsonify({'message': 'Student added successfully', 'student': student_data}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/students/<student_id>', methods=['DELETE'])
def delete_student(student_id):
    try:
        from bson import ObjectId

        # Check if student has active issues
        active_issues = issues.find_one({
            'student_id': student_id,
            'return_date': None
        })

        if active_issues:
            return jsonify({'error': 'Cannot delete student with active book issues'}), 400

        result = students.delete_one({'_id': ObjectId(student_id)})
        if result.deleted_count == 0:
            return jsonify({'error': 'Student not found'}), 404

        return jsonify({'message': 'Student deleted successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Issue/Return System Routes


@app.route('/api/issues', methods=['GET'])
def get_issues():
    try:
        issues_list = list(issues.find())

        # Populate book and student details
        for issue in issues_list:
            issue['_id'] = str(issue['_id'])

            # Get book details
            from bson import ObjectId
            book = books.find_one({'_id': ObjectId(issue['book_id'])})
            if book:
                issue['book'] = {
                    'title': book['title'],
                    'author': book['author'],
                    'isbn': book['isbn']
                }

            # Get student details
            student = students.find_one({'_id': ObjectId(issue['student_id'])})
            if student:
                issue['student'] = {
                    'name': student['name'],
                    'email': student['email'],
                    'roll_number': student['roll_number']
                }

        return jsonify(issues_list)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/issues', methods=['POST'])
def issue_book():
    try:
        data = request.get_json()
        book_id = data.get('book_id')
        student_id = data.get('student_id')

        if not book_id or not student_id:
            return jsonify({'error': 'Book ID and Student ID are required'}), 400

        from bson import ObjectId

        # Check if book exists and is available
        book = books.find_one({'_id': ObjectId(book_id)})
        if not book:
            return jsonify({'error': 'Book not found'}), 404

        if book['available_quantity'] <= 0:
            return jsonify({'error': 'Book is not available'}), 400

        # Check if student exists
        student = students.find_one({'_id': ObjectId(student_id)})
        if not student:
            return jsonify({'error': 'Student not found'}), 404

        # Create issue record
        issue_data = {
            'book_id': book_id,
            'student_id': student_id,
            'issue_date': datetime.now(),
            'due_date': datetime.now() + timedelta(days=14),  # 14 days loan period
            'return_date': None,
            'created_at': datetime.now()
        }

        result = issues.insert_one(issue_data)

        # Update book available quantity
        books.update_one(
            {'_id': ObjectId(book_id)},
            {'$inc': {'available_quantity': -1}}
        )

        issue_data['_id'] = str(result.inserted_id)

        return jsonify({'message': 'Book issued successfully', 'issue': issue_data}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/issues/<issue_id>/return', methods=['PUT'])
def return_book(issue_id):
    try:
        from bson import ObjectId

        # Find the issue
        issue = issues.find_one({'_id': ObjectId(issue_id)})
        if not issue:
            return jsonify({'error': 'Issue not found'}), 404

        if issue['return_date']:
            return jsonify({'error': 'Book already returned'}), 400

        # Update issue with return date
        issues.update_one(
            {'_id': ObjectId(issue_id)},
            {'$set': {'return_date': datetime.now()}}
        )

        # Update book available quantity
        books.update_one(
            {'_id': ObjectId(issue['book_id'])},
            {'$inc': {'available_quantity': 1}}
        )

        return jsonify({'message': 'Book returned successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Dashboard Routes


@app.route('/api/dashboard', methods=['GET'])
def get_dashboard():
    try:
        # Get counts
        total_books = books.count_documents({})
        total_students = students.count_documents({})
        total_issued_books = issues.count_documents({'return_date': None})

        # Get total book quantity
        pipeline = [
            {'$group': {'_id': None, 'total_quantity': {'$sum': '$quantity'}}}
        ]
        total_book_copies = list(books.aggregate(pipeline))
        total_copies = total_book_copies[0]['total_quantity'] if total_book_copies else 0

        dashboard_data = {
            'total_books': total_books,
            'total_book_copies': total_copies,
            'total_students': total_students,
            'total_issued_books': total_issued_books,
            'available_books': total_copies - total_issued_books
        }

        return jsonify(dashboard_data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    initialize_admin()
    print("Starting Library Management System API...")
    print("Default admin credentials: admin@library.com / admin123")
    app.run(debug=True, host='0.0.0.0', port=5000)
