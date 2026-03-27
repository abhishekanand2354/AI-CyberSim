import React, { useState } from 'react';

const LogsView = ({ logs }) => {
    const [filter, setFilter] = useState('all');

    const filteredLogs = filter === 'all'
        ? logs
        : logs.filter(log => log.phase === filter);

    return (
        <div className="logs-view">
            <div className="logs-header">
                <h3>Simulation Logs</h3>
                <select value={filter} onChange={(e) => setFilter(e.target.value)}>
                    <option value="all">All Phases</option>
                    <option value="reconnaissance">Reconnaissance</option>
                    <option value="scanning">Scanning</option>
                    <option value="exploitation">Exploitation</option>
                    <option value="privilege_escalation">Privilege Escalation</option>
                    <option value="lateral_movement">Lateral Movement</option>
                    <option value="data_exfiltration">Data Exfiltration</option>
                </select>
            </div>

            <div className="logs-container">
                {filteredLogs.map((log, index) => (
                    <div key={index} className={`log-entry severity-${log.severity}`}>
                        <span className="log-time">[{log.timestampOffset.toFixed(2)}s]</span>
                        <span className="log-phase">[{log.phase}]</span>
                        <span className="log-source">[{log.source}]</span>
                        <span className="log-message">{log.message}</span>
                    </div>
                ))}
            </div>
        </div>
    );
};

export default LogsView;
