import { apiClient } from './client';

export const listScenarios = async () => {
    return apiClient('/api/scenarios/');
};

export const getScenario = async (id) => {
    return apiClient(`/api/scenarios/${id}`);
};

export const createScenario = async (scenarioData) => {
    return apiClient('/api/scenarios/', {
        method: 'POST',
        body: JSON.stringify(scenarioData),
    });
};

export const deleteScenario = async (id) => {
    return apiClient(`/api/scenarios/${id}`, {
        method: 'DELETE',
    });
};

export const runSimulation = async (scenarioId) => {
    return apiClient(`/api/simulations/${scenarioId}/run`, {
        method: 'POST',
    });
};

export const getSimulation = async (simulationId) => {
    return apiClient(`/api/simulations/${simulationId}`);
};
