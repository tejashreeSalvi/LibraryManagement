import axios from 'axios';

const API_BASE_URL = 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
});

// Authentication
export const adminLogin = (credentials) => api.post('/admin/login', credentials);

// Books
export const getBooks = (search = '') => api.get(`/books${search ? `?search=${search}` : ''}`);
export const addBook = (bookData) => api.post('/books', bookData);
export const updateBook = (bookId, bookData) => api.put(`/books/${bookId}`, bookData);
export const deleteBook = (bookId) => api.delete(`/books/${bookId}`);

// Students
export const getStudents = () => api.get('/students');
export const addStudent = (studentData) => api.post('/students', studentData);
export const deleteStudent = (studentId) => api.delete(`/students/${studentId}`);

// Issues
export const getIssues = () => api.get('/issues');
export const issueBook = (issueData) => api.post('/issues', issueData);
export const returnBook = (issueId) => api.put(`/issues/${issueId}/return`);

// Dashboard
export const getDashboard = () => api.get('/dashboard');

// Health check
export const healthCheck = () => api.get('/health');

export default api;