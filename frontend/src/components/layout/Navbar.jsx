import React from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../../hooks/useAuth';
import '../../styles/layout.css';

const Navbar = () => {
    const { user, logout } = useAuth();

    return (
        <nav className="navbar">
            <div className="navbar-brand">
                <Link to="/">🔒 Cyber Sim</Link>
            </div>

            <ul className="navbar-menu">
                <li><Link to="/scenarios">Scenarios</Link></li>
                {user?.role === 'admin' && (
                    <li><Link to="/dashboard">Dashboard</Link></li>
                )}
            </ul>

            <div className="navbar-user">
                <span className="user-email">{user?.email}</span>
                <span className="user-role">({user?.role})</span>
                <button onClick={logout} className="btn btn-secondary">Logout</button>
            </div>
        </nav>
    );
};

export default Navbar;
