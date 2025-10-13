/**
 * Login page
 */

import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import AuthForm from '../components/AuthForm';
import authService from '../services/auth.service';

const Login: React.FC = () => {
    const navigate = useNavigate();
    const [mode, setMode] = useState<'login' | 'register'>('login');

    const handleSubmit = async (email: string, password: string) => {
        if (mode === 'login') {
            await authService.login({ email, password });
        } else {
            await authService.register({ email, password });
        }
        navigate('/dashboard');
    };

    const toggleMode = () => {
        setMode(mode === 'login' ? 'register' : 'login');
    };

    return (
        <AuthForm
            mode={mode}
            onSubmit={handleSubmit}
            onToggleMode={toggleMode}
        />
    );
};

export default Login;

