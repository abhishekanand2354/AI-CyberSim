import React, { useState, useEffect } from 'react';
import { listScenarios, deleteScenario } from '../api/scenarios';
import ScenarioForm from '../components/scenarios/ScenarioForm';
import ScenarioList from '../components/scenarios/ScenarioList';

const ScenariosPage = () => {
    const [scenarios, setScenarios] = useState([]);
    const [loading, setLoading] = useState(true);
    const [showForm, setShowForm] = useState(false);

    const fetchScenarios = async () => {
        setLoading(true);
        try {
            const data = await listScenarios();
            setScenarios(data);
        } catch (error) {
            console.error('Failed to fetch scenarios:', error);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchScenarios();
    }, []);

    const handleDelete = async (id) => {
        if (window.confirm('Are you sure you want to delete this scenario?')) {
            try {
                await deleteScenario(id);
                fetchScenarios();
            } catch (error) {
                console.error('Failed to delete scenario:', error);
            }
        }
    };

    const handleScenarioCreated = () => {
        setShowForm(false);
        fetchScenarios();
    };

    return (
        <div className="page scenarios-page">
            <div className="page-header">
                <h1>Attack Scenarios</h1>
                <button
                    className="btn btn-primary"
                    onClick={() => setShowForm(!showForm)}
                >
                    {showForm ? 'Cancel' : '+ Create Scenario'}
                </button>
            </div>

            {showForm && <ScenarioForm onSuccess={handleScenarioCreated} />}

            {loading ? (
                <div className="loading">Loading scenarios...</div>
            ) : (
                <ScenarioList scenarios={scenarios} onDelete={handleDelete} />
            )}
        </div>
    );
};

export default ScenariosPage;
