import React, { useState, useEffect } from 'react';
import { getIssues, issueBook, returnBook, getBooks, getStudents } from '../services/api';

const Issues = () => {
  const [issues, setIssues] = useState([]);
  const [books, setBooks] = useState([]);
  const [students, setStudents] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  const [showModal, setShowModal] = useState(false);
  const [formData, setFormData] = useState({
    book_id: '',
    student_id: ''
  });

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      const [issuesRes, booksRes, studentsRes] = await Promise.all([
        getIssues(),
        getBooks(),
        getStudents()
      ]);
      
      setIssues(issuesRes.data);
      setBooks(booksRes.data);
      setStudents(studentsRes.data);
    } catch (error) {
      setError('Failed to fetch data');
      console.error('Issues fetch error:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setSuccess('');

    try {
      await issueBook(formData);
      setSuccess('Book issued successfully');
      setShowModal(false);
      resetForm();
      fetchData();
    } catch (error) {
      setError(error.response?.data?.error || 'Failed to issue book');
    }
  };

  const handleReturn = async (issueId) => {
    if (window.confirm('Are you sure you want to return this book?')) {
      try {
        await returnBook(issueId);
        setSuccess('Book returned successfully');
        fetchData();
      } catch (error) {
        setError(error.response?.data?.error || 'Return failed');
      }
    }
  };

  const resetForm = () => {
    setFormData({
      book_id: '',
      student_id: ''
    });
  };

  const openIssueModal = () => {
    resetForm();
    setShowModal(true);
  };

  const closeModal = () => {
    setShowModal(false);
    resetForm();
  };

  const getStatusInfo = (issue) => {
    if (issue.return_date) {
      return { status: 'Returned', className: 'status-returned' };
    }
    
    const dueDate = new Date(issue.due_date);
    const today = new Date();
    
    if (today > dueDate) {
      return { status: 'Overdue', className: 'status-overdue' };
    }
    
    return { status: 'Issued', className: 'status-issued' };
  };

  const PlusIcon = () => (
    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
      <line x1="12" y1="5" x2="12" y2="19"/>
      <line x1="5" y1="12" x2="19" y2="12"/>
    </svg>
  );

  const CheckIcon = () => (
    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
      <polyline points="20,6 9,17 4,12"/>
    </svg>
  );

  const getStatusBadge = (issue) => {
    if (issue.return_date) {
      return <span className="status-badge available">Returned</span>;
    }
    
    const dueDate = new Date(issue.due_date);
    const today = new Date();
    
    if (today > dueDate) {
      return <span className="status-badge unavailable">Overdue</span>;
    }
    
    return <span className="status-badge low-stock">Issued</span>;
  };

  // Get available books (books with available quantity > 0)
  const availableBooks = books.filter(book => book.available_quantity > 0);

  return (
    <div className="dashboard">
      <div className="content-section">
        <div className="section-header">
          <h3 className="section-title">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
              <polyline points="14,2 14,8 20,8"/>
              <line x1="16" y1="13" x2="8" y2="13"/>
              <line x1="16" y1="17" x2="8" y2="17"/>
              <polyline points="10,9 9,9 8,9"/>
            </svg>
            Borrow Records
          </h3>
          <div className="section-actions">
            <button onClick={openIssueModal} className="btn btn-primary">
              <PlusIcon />
              Issue Book
            </button>
          </div>
        </div>

        {error && <div className="alert alert-danger">{error}</div>}
        {success && <div className="alert alert-success">{success}</div>}

        {loading ? (
          <div className="loading-container">
            <div className="loading-spinner"></div>
          </div>
        ) : (
          <table className="modern-table">
            <thead>
              <tr>
                <th>Book Details</th>
                <th>Student Info</th>
                <th>Issue Date</th>
                <th>Due Date</th>
                <th>Return Date</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {issues.length === 0 ? (
                <tr>
                  <td colSpan="7">
                    <div className="empty-state">
                      <div className="empty-state-icon">
                        <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1">
                          <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
                          <polyline points="14,2 14,8 20,8"/>
                          <line x1="16" y1="13" x2="8" y2="13"/>
                          <line x1="16" y1="17" x2="8" y2="17"/>
                          <polyline points="10,9 9,9 8,9"/>
                        </svg>
                      </div>
                      <h3>No borrow records found</h3>
                      <p>Start issuing books to students to see borrow records here.</p>
                      <button onClick={openIssueModal} className="btn btn-primary">
                        <PlusIcon />
                        Issue First Book
                      </button>
                    </div>
                  </td>
                </tr>
              ) : (
                issues.map((issue) => (
                  <tr key={issue._id}>
                    <td>
                      {issue.book ? (
                        <div>
                          <div style={{ fontWeight: 600, color: '#1f2937', marginBottom: '0.25rem' }}>
                            {issue.book.title}
                          </div>
                          <div style={{ fontSize: '0.875rem', color: '#6b7280' }}>
                            by {issue.book.author}
                          </div>
                        </div>
                      ) : (
                        <span style={{ color: '#ef4444' }}>Book not found</span>
                      )}
                    </td>
                    <td>
                      {issue.student ? (
                        <div>
                          <div style={{ fontWeight: 600, color: '#1f2937', marginBottom: '0.25rem' }}>
                            {issue.student.name}
                          </div>
                          <div style={{ fontSize: '0.875rem', color: '#6b7280', fontFamily: 'monospace' }}>
                            {issue.student.roll_number}
                          </div>
                        </div>
                      ) : (
                        <span style={{ color: '#ef4444' }}>Student not found</span>
                      )}
                    </td>
                    <td>{new Date(issue.issue_date).toLocaleDateString()}</td>
                    <td>
                      <span style={{ 
                        color: new Date(issue.due_date) < new Date() && !issue.return_date ? '#ef4444' : '#374151'
                      }}>
                        {new Date(issue.due_date).toLocaleDateString()}
                      </span>
                    </td>
                    <td>
                      {issue.return_date ? (
                        <span style={{ color: '#059669' }}>
                          {new Date(issue.return_date).toLocaleDateString()}
                        </span>
                      ) : (
                        <span style={{ color: '#6b7280' }}>-</span>
                      )}
                    </td>
                    <td>{getStatusBadge(issue)}</td>
                    <td>
                      <div className="action-buttons">
                        {!issue.return_date && (
                          <button
                            onClick={() => handleReturn(issue._id)}
                            className="btn btn-success btn-icon"
                            title="Return book"
                          >
                            <CheckIcon />
                          </button>
                        )}
                      </div>
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        )}
      </div>

      {showModal && (
        <div className="modal-overlay" onClick={closeModal}>
          <div className="modal" onClick={(e) => e.stopPropagation()}>
            <div className="modal-header">
              <h3>Issue Book to Student</h3>
              <button onClick={closeModal} className="close-btn">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                  <line x1="18" y1="6" x2="6" y2="18"/>
                  <line x1="6" y1="6" x2="18" y2="18"/>
                </svg>
              </button>
            </div>
            
            <form onSubmit={handleSubmit}>
              <div className="form-group">
                <label>Select Book</label>
                <select
                  value={formData.book_id}
                  onChange={(e) => setFormData({...formData, book_id: e.target.value})}
                  required
                >
                  <option value="">Choose a book...</option>
                  {availableBooks.map((book) => (
                    <option key={book._id} value={book._id}>
                      {book.title} by {book.author} (Available: {book.available_quantity})
                    </option>
                  ))}
                </select>
                {availableBooks.length === 0 && (
                  <small style={{ color: '#ef4444', fontSize: '0.875rem', marginTop: '0.25rem', display: 'block' }}>
                    No books available for issuing
                  </small>
                )}
              </div>
              
              <div className="form-group">
                <label>Select Student</label>
                <select
                  value={formData.student_id}
                  onChange={(e) => setFormData({...formData, student_id: e.target.value})}
                  required
                >
                  <option value="">Choose a student...</option>
                  {students.map((student) => (
                    <option key={student._id} value={student._id}>
                      {student.name} ({student.roll_number})
                    </option>
                  ))}
                </select>
              </div>

              <div className="alert alert-info">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" style={{ marginRight: '0.5rem', flexShrink: 0 }}>
                  <circle cx="12" cy="12" r="10"/>
                  <path d="M12 16v-4"/>
                  <path d="M12 8h.01"/>
                </svg>
                <div>
                  <strong>Note:</strong> Books are issued for 14 days by default.
                </div>
              </div>
              
              <div className="modal-actions">
                <button type="button" onClick={closeModal} className="btn btn-secondary">
                  Cancel
                </button>
                <button 
                  type="submit" 
                  className="btn btn-primary"
                  disabled={availableBooks.length === 0 || students.length === 0}
                >
                  <PlusIcon />
                  Issue Book
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
};

export default Issues;