import React from 'react';

const NetworkGraph = ({ networkGraph }) => {
    const compromisedNodes = networkGraph.nodes.filter(n => n.isCompromised);

    return (
        <div className="network-graph">
            <h3>Network Topology</h3>
            <div className="graph-stats">
                <p>Total Nodes: {networkGraph.nodes.length}</p>
                <p>Compromised Nodes: {compromisedNodes.length}</p>
                <p>Connections: {networkGraph.edges.length}</p>
            </div>

            <div className="nodes-grid">
                {networkGraph.nodes.map(node => (
                    <div
                        key={node.id}
                        className={`node-card ${node.isCompromised ? 'compromised' : ''} ${node.criticality}`}
                    >
                        <div className="node-label">{node.label}</div>
                        <div className="node-type">{node.type}</div>
                        <div className="node-criticality">{node.criticality} criticality</div>
                        {node.isCompromised && <div className="node-status">⚠️ COMPROMISED</div>}
                    </div>
                ))}
            </div>
        </div>
    );
};

export default NetworkGraph;
