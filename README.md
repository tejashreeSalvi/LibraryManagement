# Library Management System

A full-stack web application for managing a library's books, students, and book issues/returns.

## Features

### Authentication
- Admin login with email and password
- Simple session-based authentication

### Book Management
- Add new books with title, author, ISBN, quantity, and category
- View all books with search functionality
- Edit book details
- Delete books (only if no active issues)
- Track available quantity vs total quantity

### Student Management
- Add new students with name, email, and roll number
- View all registered students
- Delete students (only if no active book issues)

### Issue/Return System
- Issue books to students
- Automatic due date calculation (14 days)
- Return books with automatic quantity update
- Track overdue books
- Prevent issuing when quantity is 0

### Dashboard
- Overview of total books, students, and issued books
- Quick statistics and system status

## Technology Stack

### Backend
- **Flask** - Python web framework
- **MongoDB** - Database using PyMongo
- **Flask-CORS** - Cross-origin resource sharing
- **bcrypt** - Password hashing
- **python-dotenv** - Environment variable management

### Frontend
- **React** - JavaScript UI framework
- **Vite** - Build tool and development server
- **React Router** - Client-side routing
- **Axios** - HTTP client for API calls
- **CSS** - Custom styling

## Prerequisites

1. **Python 3.8+** installed on your system
2. **Node.js 16+** and npm
3. **MongoDB Atlas account** (free tier) or local MongoDB installation

## Setup Instructions

### 1. MongoDB Atlas Setup (Free Tier)

1. Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas) and create a free account
2. Create a new cluster (M0 Sandbox - Free tier)
3. Create a database user:
   - Go to Database Access
   - Add new database user with username and password
   - Grant read and write access
4. Configure network access:
   - Go to Network Access
   - Add IP address (use 0.0.0.0/0 for development - not recommended for production)
5. Get connection string:
   - Go to Clusters → Connect → Connect your application
   - Copy the connection string
   - Replace `<password>` with your database user password

### 2. Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create environment file:
```bash
cp .env.example .env
```

5. Edit the `.env` file and add your MongoDB connection string:
```
MONGODB_URI=mongodb+srv://username:password@cluster-url/library_management?retryWrites=true&w=majority
SECRET_KEY=your-secret-key-here
```

6. Run the Flask application:
```bash
python app.py
```

The backend will start on `http://localhost:5000`

### 3. Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will start on `http://localhost:5173`

## Default Admin Credentials

When you first run the application, a default admin account is created. Configure credentials using environment variables:

- **Email:** Set via `ADMIN_EMAIL` environment variable (default: admin@example.com)
- **Password:** Set via `ADMIN_PASSWORD` environment variable (default: changepassword123)

**Important:** Change these default credentials in a production environment!

## Environment Variables

Add these to your `.env` file in the backend directory:

```env
ADMIN_EMAIL=your-admin-email@domain.com
ADMIN_PASSWORD=your-secure-password
MONGODB_URI=your-mongodb-connection-string
```

## API Endpoints

### Authentication
- `POST /api/admin/login` - Admin login

### Books
- `GET /api/books` - Get all books (with optional search)
- `POST /api/books` - Add new book
- `PUT /api/books/:id` - Update book
- `DELETE /api/books/:id` - Delete book

### Students
- `GET /api/students` - Get all students
- `POST /api/students` - Add new student
- `DELETE /api/students/:id` - Delete student

### Issues
- `GET /api/issues` - Get all book issues
- `POST /api/issues` - Issue book to student
- `PUT /api/issues/:id/return` - Return book

### Dashboard
- `GET /api/dashboard` - Get dashboard statistics

### Health Check
- `GET /api/health` - API health check

## Project Structure

```
library-management-system/
├── backend/
│   ├── app.py              # Main Flask application
│   ├── config.py           # Configuration settings
│   ├── requirements.txt    # Python dependencies
│   └── .env.example       # Environment variables example
├── frontend/
│   ├── src/
│   │   ├── components/     # React components
│   │   │   └── Navbar.jsx
│   │   ├── pages/         # Page components
│   │   │   ├── Login.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   ├── Books.jsx
│   │   │   ├── Students.jsx
│   │   │   └── Issues.jsx
│   │   ├── services/      # API service functions
│   │   │   └── api.js
│   │   ├── App.jsx        # Main App component
│   │   ├── App.css        # Styles
│   │   └── main.jsx       # Entry point
│   ├── package.json       # Node.js dependencies
│   └── vite.config.js     # Vite configuration
└── README.md
```

## Usage Guide

### 1. Login
- Use the default admin credentials to log in
- The system will redirect to the dashboard after successful login

### 2. Managing Books
- Navigate to "Books" from the navbar
- Click "Add Book" to add new books
- Use the search box to find books by title
- Edit or delete books using action buttons
- Note: Books with active issues cannot be deleted

### 3. Managing Students
- Navigate to "Students" from the navbar
- Click "Add Student" to register new students
- Students with active book issues cannot be deleted

### 4. Book Issues
- Navigate to "Issues" from the navbar
- Click "Issue Book" to issue a book to a student
- Select available books and students from dropdowns
- Click "Return" to mark books as returned
- The system tracks due dates and overdue books

### 5. Dashboard
- The dashboard shows overview statistics
- Monitor total books, students, and active issues

## Sample Data

Here are some sample records you can add to test the system:

### Sample Books:
1. **Title:** "The Great Gatsby", **Author:** "F. Scott Fitzgerald", **ISBN:** "978-0743273565", **Category:** "Fiction", **Quantity:** 5
2. **Title:** "Clean Code", **Author:** "Robert C. Martin", **ISBN:** "978-0132350884", **Category:** "Technology", **Quantity:** 3
3. **Title:** "Sapiens", **Author:** "Yuval Noah Harari", **ISBN:** "978-0062316110", **Category:** "Non-Fiction", **Quantity:** 4

### Sample Students:
1. **Name:** "John Smith", **Email:** "john.smith@university.edu", **Roll Number:** "CS001"
2. **Name:** "Jane Doe", **Email:** "jane.doe@university.edu", **Roll Number:** "CS002"
3. **Name:** "Mike Johnson", **Email:** "mike.j@university.edu", **Roll Number:** "CS003"

## Troubleshooting

### Common Issues:

1. **MongoDB Connection Error:**
   - Check your connection string in `.env`
   - Ensure your IP is whitelisted in MongoDB Atlas
   - Verify database user credentials

2. **CORS Error:**
   - Backend and frontend should run on different ports
   - Flask-CORS is configured to allow all origins in development

3. **Module Not Found:**
   - Ensure you've activated the virtual environment
   - Install all requirements: `pip install -r requirements.txt`

4. **Port Already in Use:**
   - Backend: Change port in `app.py` (default: 5000)
   - Frontend: Vite will automatically use next available port

## Security Considerations

This is a development/learning project. For production use, consider:

1. **Authentication:** Implement JWT tokens with refresh tokens
2. **Password Security:** Enforce strong password policies
3. **Input Validation:** Add comprehensive server-side validation
4. **Database Security:** Use connection with authentication
5. **HTTPS:** Use SSL certificates for production
6. **Environment Variables:** Never commit `.env` files to version control

## Future Enhancements

Possible improvements for the system:

1. **Advanced Search:** Search by author, category, ISBN
2. **Email Notifications:** Send overdue book reminders
3. **Book Reservations:** Allow students to reserve books
4. **Reports:** Generate usage reports and statistics
5. **Fine Management:** Calculate and track late return fines
6. **Book Reviews:** Allow students to rate and review books
7. **Barcode Integration:** Add barcode scanning for books
8. **Mobile App:** Create mobile application for students

## License

This project is created for educational purposes. Feel free to modify and use it for learning and development.

## Support

If you encounter any issues or have questions, please check the troubleshooting section above or create an issue in the project repository.