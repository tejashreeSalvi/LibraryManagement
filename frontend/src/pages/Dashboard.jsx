import React, { useState, useEffect } from 'react';
import { getDashboard } from '../services/api';

const Dashboard = () => {
  const [dashboardData, setDashboardData] = useState({
    total_books: 0,
    total_book_copies: 0,
    total_students: 0,
    total_issued_books: 0,
    available_books: 0
  });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [activeTab, setActiveTab] = useState('Books Inventory');

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const response = await getDashboard();
      setDashboardData(response.data);
    } catch (error) {
      setError('Failed to fetch dashboard data');
      console.error('Dashboard error:', error);
    } finally {
      setLoading(false);
    }
  };

  const StatCard = ({ title, value, description, type, icon }) => (
    <div className={`stat-card ${type}`}>
      <div className="stat-header">
        <span className="stat-title">{title}</span>
        {icon && <div className="stat-icon">{icon}</div>}
      </div>
      <div className="stat-value">{value}</div>
      <div className="stat-description">{description}</div>
    </div>
  );

  const BookIcon = () => (
    <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
      <path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/>
      <path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>
    </svg>
  );

  const CheckIcon = () => (
    <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
      <polyline points="20,6 9,17 4,12"/>
    </svg>
  );

  const UserIcon = () => (
    <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
      <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/>
      <circle cx="12" cy="7" r="4"/>
    </svg>
  );

  const ClockIcon = () => (
    <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
      <circle cx="12" cy="12" r="10"/>
      <polyline points="12,6 12,12 16,14"/>
    </svg>
  );

  if (loading) {
    return (
      <div className="loading-container">
        <div className="loading-spinner"></div>
      </div>
    );
  }

  // Calculate overdue books (mock data - you can integrate with real API)
  const overdueBooks = 1;
  
  return (
    <div className="dashboard">
      <div className="dashboard-header">
        <h1 className="dashboard-title">Librarian Dashboard</h1>
        <p className="dashboard-subtitle">Manage library books and borrowing records</p>
      </div>
      
      {error && <div className="alert alert-danger">{error}</div>}
      
      <div className="dashboard-stats">
        <StatCard
          title="Total Books"
          value={dashboardData.total_book_copies}
          description={`${dashboardData.total_books} unique titles`}
          type="total-books"
          icon={<BookIcon />}
        />
        
        <StatCard
          title="Available"
          value={dashboardData.available_books}
          description="Ready to borrow"
          type="available"
          icon={<CheckIcon />}
        />
        
        <StatCard
          title="Borrowed"
          value={dashboardData.total_issued_books}
          description="Currently out"
          type="borrowed"
          icon={<UserIcon />}
        />
        
        <StatCard
          title="Overdue"
          value={overdueBooks}
          description="Needs attention"
          type="overdue"
          icon={<ClockIcon />}
        />
      </div>

      <div className="dashboard-navigation">
        <div className="nav-tabs">
          {['Books Inventory', 'Borrow Records', 'Analytics'].map((tab) => (
            <button
              key={tab}
              className={`nav-tab ${activeTab === tab ? 'active' : ''}`}
              onClick={() => setActiveTab(tab)}
            >
              {tab}
            </button>
          ))}
        </div>
      </div>

      <div className="dashboard-info">
        <h3>Quick Stats</h3>
        <p>Welcome to the Library Management System dashboard. Here you can view an overview of your library's current status.</p>
        <ul>
          <li><strong>Total Books:</strong> Number of unique book titles in the system</li>
          <li><strong>Total Book Copies:</strong> Total number of book copies available</li>
          <li><strong>Total Students:</strong> Number of registered students</li>
          <li><strong>Books Issued:</strong> Number of books currently issued to students</li>
          <li><strong>Available Books:</strong> Number of books available for issuing</li>
        </ul>
      </div>
    </div>
  );
};

export default Dashboard;