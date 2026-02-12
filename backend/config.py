import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    MONGODB_URI = os.getenv(
        'MONGODB_URI', 'mongodb+srv://<db_username>:<db_password>@mongodbcluster.o6zje.mongodb.net/library_management?retryWrites=true&w=majority&appName=mongodbCluster')
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-here-change-in-production')

    # Database settings
    DATABASE_NAME = 'library_management'

    # Collections
    ADMIN_COLLECTION = 'admins'
    BOOKS_COLLECTION = 'books'
    STUDENTS_COLLECTION = 'students'
    ISSUES_COLLECTION = 'issues'
