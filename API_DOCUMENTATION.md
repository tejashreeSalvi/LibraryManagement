# Library Management System API Documentation

Base URL: `http://localhost:5000/api`

## Authentication

### Admin Login
**POST** `/admin/login`

Login with admin credentials.

**Request Body:**
```json
{
  "email": "your-admin-email@example.com",
  "password": "your-secure-password"
}
```

**Response (200 OK):**
```json
{
  "message": "Login successful",
  "admin": {
    "email": "admin@library.com"
  }
}
```

**Response (401 Unauthorized):**
```json
{
  "error": "Invalid credentials"
}
```

## Books Management

### Get All Books
**GET** `/books`

Get all books with optional search functionality.

**Query Parameters:**
- `search` (optional): Search books by title

**Examples:**
- `/books` - Get all books
- `/books?search=gatsby` - Search books with title containing "gatsby"

**Response (200 OK):**
```json
[
  {
    "_id": "605c72bf1532b12a48f5b4e1",
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "isbn": "978-0743273565",
    "quantity": 5,
    "available_quantity": 3,
    "category": "Fiction",
    "created_at": "2021-03-25T10:30:00.000Z"
  }
]
```

### Add New Book
**POST** `/books`

Add a new book to the library.

**Request Body:**
```json
{
  "title": "Clean Code",
  "author": "Robert C. Martin",
  "isbn": "978-0132350884",
  "quantity": 3,
  "category": "Technology"
}
```

**Response (201 Created):**
```json
{
  "message": "Book added successfully",
  "book": {
    "_id": "605c72bf1532b12a48f5b4e2",
    "title": "Clean Code",
    "author": "Robert C. Martin",
    "isbn": "978-0132350884",
    "quantity": 3,
    "available_quantity": 3,
    "category": "Technology",
    "created_at": "2021-03-25T10:30:00.000Z"
  }
}
```

**Response (400 Bad Request):**
```json
{
  "error": "Book with this ISBN already exists"
}
```

### Update Book
**PUT** `/books/:book_id`

Update an existing book's information.

**Request Body:**
```json
{
  "title": "Clean Code (Updated)",
  "author": "Robert C. Martin",
  "isbn": "978-0132350884",
  "quantity": 5,
  "category": "Technology"
}
```

**Response (200 OK):**
```json
{
  "message": "Book updated successfully"
}
```

### Delete Book
**DELETE** `/books/:book_id`

Delete a book from the library.

**Response (200 OK):**
```json
{
  "message": "Book deleted successfully"
}
```

**Response (400 Bad Request):**
```json
{
  "error": "Cannot delete book with active issues"
}
```

## Students Management

### Get All Students
**GET** `/students`

Get all registered students.

**Response (200 OK):**
```json
[
  {
    "_id": "605c72bf1532b12a48f5b4e3",
    "name": "John Smith",
    "email": "john.smith@university.edu",
    "roll_number": "CS001",
    "created_at": "2021-03-25T10:30:00.000Z"
  }
]
```

### Add New Student
**POST** `/students`

Register a new student.

**Request Body:**
```json
{
  "name": "Jane Doe",
  "email": "jane.doe@university.edu",
  "roll_number": "CS002"
}
```

**Response (201 Created):**
```json
{
  "message": "Student added successfully",
  "student": {
    "_id": "605c72bf1532b12a48f5b4e4",
    "name": "Jane Doe",
    "email": "jane.doe@university.edu",
    "roll_number": "CS002",
    "created_at": "2021-03-25T10:30:00.000Z"
  }
}
```

**Response (400 Bad Request):**
```json
{
  "error": "Student with this email or roll number already exists"
}
```

### Delete Student
**DELETE** `/students/:student_id`

Delete a student from the system.

**Response (200 OK):**
```json
{
  "message": "Student deleted successfully"
}
```

**Response (400 Bad Request):**
```json
{
  "error": "Cannot delete student with active book issues"
}
```

## Book Issues Management

### Get All Issues
**GET** `/issues`

Get all book issues with book and student details.

**Response (200 OK):**
```json
[
  {
    "_id": "605c72bf1532b12a48f5b4e5",
    "book_id": "605c72bf1532b12a48f5b4e1",
    "student_id": "605c72bf1532b12a48f5b4e3",
    "issue_date": "2021-03-25T10:30:00.000Z",
    "due_date": "2021-04-08T10:30:00.000Z",
    "return_date": null,
    "book": {
      "title": "The Great Gatsby",
      "author": "F. Scott Fitzgerald",
      "isbn": "978-0743273565"
    },
    "student": {
      "name": "John Smith",
      "email": "john.smith@university.edu",
      "roll_number": "CS001"
    }
  }
]
```

### Issue Book
**POST** `/issues`

Issue a book to a student.

**Request Body:**
```json
{
  "book_id": "605c72bf1532b12a48f5b4e1",
  "student_id": "605c72bf1532b12a48f5b4e3"
}
```

**Response (201 Created):**
```json
{
  "message": "Book issued successfully",
  "issue": {
    "_id": "605c72bf1532b12a48f5b4e5",
    "book_id": "605c72bf1532b12a48f5b4e1",
    "student_id": "605c72bf1532b12a48f5b4e3",
    "issue_date": "2021-03-25T10:30:00.000Z",
    "due_date": "2021-04-08T10:30:00.000Z",
    "return_date": null
  }
}
```

**Response (400 Bad Request):**
```json
{
  "error": "Book is not available"
}
```

### Return Book
**PUT** `/issues/:issue_id/return`

Mark a book as returned.

**Response (200 OK):**
```json
{
  "message": "Book returned successfully"
}
```

**Response (400 Bad Request):**
```json
{
  "error": "Book already returned"
}
```

## Dashboard

### Get Dashboard Statistics
**GET** `/dashboard`

Get library overview statistics.

**Response (200 OK):**
```json
{
  "total_books": 8,
  "total_book_copies": 32,
  "total_students": 5,
  "total_issued_books": 3,
  "available_books": 29
}
```

## Health Check

### API Health Check
**GET** `/health`

Check if the API is running properly.

**Response (200 OK):**
```json
{
  "status": "OK",
  "message": "Library Management System API is running"
}
```

## Error Handling

All endpoints follow consistent error response format:

**Error Response Format:**
```json
{
  "error": "Error message describing what went wrong"
}
```

**Common HTTP Status Codes:**
- `200 OK` - Successful operation
- `201 Created` - Resource created successfully
- `400 Bad Request` - Invalid request data or business rule violation
- `401 Unauthorized` - Authentication failed
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

## Rate Limiting

Currently, there are no rate limits implemented. For production use, consider implementing rate limiting to prevent abuse.

## CORS

The API is configured with CORS to allow requests from any origin during development. For production, configure specific allowed origins.

## Testing

Use the provided test scripts:

1. **API Test:** `python backend/test_api.py`
2. **Sample Data:** `python backend/populate_sample_data.py`

Or use tools like Postman, curl, or any HTTP client to test the endpoints.