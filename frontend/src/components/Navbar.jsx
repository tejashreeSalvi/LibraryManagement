import React from 'react';
import { NavLink, useNavigate } from 'react-router-dom';

const Navbar = ({ onLogout }) => {
  const navigate = useNavigate();

  const handleLogout = () => {
    onLogout();
    navigate('/login');
  };

  return (
    <nav className="navbar">
      <div className="navbar-brand">
        <h1 className="navbar-title">Librarian Dashboard</h1>
        <p className="navbar-subtitle">Manage library books and borrowing records</p>
      </div>
      
      <ul className="nav-links">
        <li>
          <NavLink to="/dashboard" className={({ isActive }) => isActive ? 'active' : ''}>
            Dashboard
          </NavLink>
        </li>
        <li>
          <NavLink to="/books" className={({ isActive }) => isActive ? 'active' : ''}>
            Books Inventory
          </NavLink>
        </li>
        <li>
          <NavLink to="/students" className={({ isActive }) => isActive ? 'active' : ''}>
            Students
          </NavLink>
        </li>
        <li>
          <NavLink to="/issues" className={({ isActive }) => isActive ? 'active' : ''}>
            Borrow Records
          </NavLink>
        </li>
      </ul>
      
      <div className="navbar-right">
        <span className="admin-badge">Admin</span>
        <button onClick={handleLogout} className="logout-btn">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
            <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/>
            <polyline points="16,17 21,12 16,7"/>
            <line x1="21" y1="12" x2="9" y2="12"/>
          </svg>
          Logout
        </button>
      </div>
    </nav>
  );
};

export default Navbar;