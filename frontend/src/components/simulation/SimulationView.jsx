import React from 'react';
import Timeline from './Timeline';
import NetworkGraph from './NetworkGraph';
import LogsView from './LogsView';
import DefenseView from '../defense/DefenseView';
import '../../styles/simulation.css';

const SimulationView = ({ simulation, scenario }) => {
    return (
        <div className="simulation-view">
            <div className="simulation-header">
                <h2>Simulation Results</h2>
                <p className="simulation-status">Status: {simulation.status}</p>
            </div>

            <div className="risk-scores">
                <h3>Risk Assessment</h3>
                <div className="risk-grid">
                    <div className="risk-metric">
                        <span className="metric-label">Threat Severity</span>
                        <span className="metric-value">{simulation.riskScores.threatSeverity}/10</span>
                    </div>
                    <div className="risk-metric">
                        <span className="metric-label">Data Loss Risk</span>
                        <span className="metric-value">{simulation.riskScores.dataLossRiskPercent.toFixed(1)}%</span>
                    </div>
                    <div className="risk-metric">
                        <span className="metric-label">Financial Impact</span>
                        <span className="metric-value">{simulation.riskScores.financialImpact.toUpperCase()}</span>
                    </div>
                    <div className="risk-metric">
                        <span className="metric-label">Downtime Risk</span>
                        <span className="metric-value">{simulation.riskScores.downtimeRisk.toUpperCase()}</span>
                    </div>
                </div>
            </div>

            <Timeline phases={simulation.phases} />

            <NetworkGraph networkGraph={simulation.networkGraph} />

            <LogsView logs={simulation.logs} />

            <DefenseView defensePlan={simulation.defensePlan} />
        </div>
    );
};

export default SimulationView;
