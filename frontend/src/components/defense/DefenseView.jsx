import React from 'react';

const DefenseView = ({ defensePlan }) => {
    return (
        <div className="defense-view">
            <h3>Defense Recommendations</h3>

            <div className="defense-section">
                <h4>🛡️ Firewall Rules</h4>
                <ul>
                    {defensePlan.firewallRules.map((rule, index) => (
                        <li key={index}>{rule}</li>
                    ))}
                </ul>
            </div>

            <div className="defense-section">
                <h4>🚨 IDS/IPS Alerts</h4>
                <ul>
                    {defensePlan.idsAlerts.map((alert, index) => (
                        <li key={index}>{alert}</li>
                    ))}
                </ul>
            </div>

            <div className="defense-section">
                <h4>🔧 Patch Actions</h4>
                <ul>
                    {defensePlan.patchActions.map((action, index) => (
                        <li key={index}>{action}</li>
                    ))}
                </ul>
            </div>

            <div className="defense-section">
                <h4>📋 SOC Response Steps</h4>
                <ol>
                    {defensePlan.socResponseSteps.map((step, index) => (
                        <li key={index}>{step}</li>
                    ))}
                </ol>
            </div>
        </div>
    );
};

export default DefenseView;
