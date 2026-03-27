import { apiClient } from './client';

export const login = async (email, password) => {
    return apiClient('/api/auth/login', {
        method: 'POST',
        body: JSON.stringify({ email, password }),
    });
};

export const register = async (email, password, fullName, organization) => {
    return apiClient('/api/auth/register', {
        method: 'POST',
        body: JSON.stringify({
            email,
            password,
            fullName,
            organization,
            role: 'student'
        }),
    });
};
