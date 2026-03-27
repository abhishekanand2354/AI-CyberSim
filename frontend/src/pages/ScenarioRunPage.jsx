import React, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { getScenario, runSimulation, getSimulation } from '../api/scenarios';
import SimulationView from '../components/simulation/SimulationView';

const ScenarioRunPage = () => {
    const { id } = useParams();
    const [scenario, setScenario] = useState(null);
    const [simulation, setSimulation] = useState(null);
    const [loading, setLoading] = useState(true);
    const [running, setRunning] = useState(false);

    useEffect(() => {
        const fetchScenario = async () => {
            try {
                const data = await getScenario(id);
                setScenario(data);
            } catch (error) {
                console.error('Failed to fetch scenario:', error);
            } finally {
                setLoading(false);
            }
        };
        fetchScenario();
    }, [id]);

    const handleRunSimulation = async () => {
        setRunning(true);
        try {
            const result = await runSimulation(id);

            // Fetch full simulation details
            const simData = await getSimulation(result.id);
            setSimulation(simData);
        } catch (error) {
            console.error('Failed to run simulation:', error);
            alert('Failed to run simulation: ' + error.message);
        } finally {
            setRunning(false);
        }
    };

    if (loading) {
        return <div className="loading">Loading scenario...</div>;
    }

    return (
        <div className="page scenario-run-page">
            <h1>{scenario?.name}</h1>
            <p>{scenario?.description}</p>

            {!simulation ? (
                <div className="run-controls">
                    <button
                        className="btn btn-primary btn-large"
                        onClick={handleRunSimulation}
                        disabled={running}
                    >
                        {running ? '🔄 Running Simulation...' : '▶️ Run Simulation'}
                    </button>
                </div>
            ) : (
                <SimulationView simulation={simulation} scenario={scenario} />
            )}
        </div>
    );
};

export default ScenarioRunPage;
