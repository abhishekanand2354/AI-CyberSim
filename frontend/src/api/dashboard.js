import { apiClient } from './client';

export const getAttackDistribution = async () => {
    return apiClient('/api/dashboard/attack-distribution');
};

export const getRiskTrends = async () => {
    return apiClient('/api/dashboard/risk-trends');
};

export const getUserPerformance = async () => {
    return apiClient('/api/dashboard/user-performance');
};
