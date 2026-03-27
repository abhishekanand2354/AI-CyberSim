import React from 'react';

const ScenarioDetail = ({ scenario }) => {
    return (
        <div className="scenario-detail">
            <h2>{scenario.name}</h2>
            <p>{scenario.description}</p>

            <div className="detail-section">
                <h3>Configuration</h3>
                <ul>
                    <li><strong>Attack Type:</strong> {scenario.attackType}</li>
                    <li><strong>Network Size:</strong> {scenario.networkSize}</li>
                    <li><strong>Target System:</strong> {scenario.targetSystem}</li>
                    <li><strong>Difficulty:</strong> {scenario.difficulty}</li>
                    <li><strong>Mode:</strong> {scenario.mode}</li>
                </ul>
            </div>

            {scenario.aiScenario && (
                <div className="detail-section">
                    <h3>AI Generated Scenario</h3>
                    <p>{scenario.aiScenario.story}</p>
                    <p><strong>Entry Point:</strong> {scenario.aiScenario.entryPoint}</p>
                </div>
            )}
        </div>
    );
};

export default ScenarioDetail;
