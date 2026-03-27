import React from 'react';
import { Link } from 'react-router-dom';

const ScenarioList = ({ scenarios, onDelete }) => {
    if (scenarios.length === 0) {
        return <div className="empty-state">No scenarios found. Create one to get started!</div>;
    }

    return (
        <div className="scenario-list">
            {scenarios.map(scenario => (
                <div key={scenario.id} className="scenario-card">
                    <div className="scenario-header">
                        <h3>{scenario.name}</h3>
                        <span className={`badge badge-${scenario.attackType}`}>
                            {scenario.attackType.replace('_', ' ')}
                        </span>
                    </div>

                    <p className="scenario-description">{scenario.description || 'No description'}</p>

                    <div className="scenario-meta">
                        <span>Network: {scenario.networkSize}</span>
                        <span>Target: {scenario.targetSystem.replace('_', ' ')}</span>
                        <span>Difficulty: {scenario.difficulty}</span>
                    </div>

                    <div className="scenario-actions">
                        <Link to={`/scenarios/${scenario.id}/run`} className="btn btn-primary">
                            Run Simulation
                        </Link>
                        <Link to={`/scenarios/${scenario.id}`} className="btn btn-secondary">
                            View Details
                        </Link>
                        <button onClick={() => onDelete(scenario.id)} className="btn btn-danger">
                            Delete
                        </button>
                    </div>
                </div>
            ))}
        </div>
    );
};

export default ScenarioList;
