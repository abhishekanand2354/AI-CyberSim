import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { useAuth } from './hooks/useAuth';
import Navbar from './components/layout/Navbar';
import ProtectedRoute from './components/layout/ProtectedRoute';
import LoginPage from './pages/LoginPage';
import RegisterPage from './pages/RegisterPage';
import ScenariosPage from './pages/ScenariosPage';
import ScenarioRunPage from './pages/ScenarioRunPage';
import DashboardPage from './pages/DashboardPage';
import NotFoundPage from './pages/NotFoundPage';
import './styles/layout.css';

function App() {
    const { user } = useAuth();

    return (
        <Router>
            <div className="app">
                {user && <Navbar />}

                <main className="main-content">
                    <Routes>
                        {/* Public routes */}
                        <Route path="/login" element={user ? <Navigate to="/scenarios" /> : <LoginPage />} />
                        <Route path="/register" element={user ? <Navigate to="/scenarios" /> : <RegisterPage />} />

                        {/* Protected routes */}
                        <Route path="/scenarios" element={<ProtectedRoute><ScenariosPage /></ProtectedRoute>} />
                        <Route path="/scenarios/:id/run" element={<ProtectedRoute><ScenarioRunPage /></ProtectedRoute>} />
                        <Route path="/dashboard" element={<ProtectedRoute><DashboardPage /></ProtectedRoute>} />

                        {/* Default routes */}
                        <Route path="/" element={<Navigate to={user ? "/scenarios" : "/login"} />} />
                        <Route path="*" element={<NotFoundPage />} />
                    </Routes>
                </main>
            </div>
        </Router>
    );
}

export default App;
