import React from 'react';

const Timeline = ({ phases }) => {
    return (
        <div className="timeline">
            <h3>Attack Timeline</h3>
            <div className="timeline-items">
                {phases.map((phase, index) => (
                    <div key={index} className="timeline-item">
                        <div className="timeline-marker">{index + 1}</div>
                        <div className="timeline-content">
                            <h4>{phase.name.replace('_', ' ').toUpperCase()}</h4>
                            <p>{phase.description}</p>
                            <small>
                                Start: {phase.startTimeOffset.toFixed(2)}s |
                                End: {phase.endTimeOffset.toFixed(2)}s |
                                Duration: {(phase.endTimeOffset - phase.startTimeOffset).toFixed(2)}s
                            </small>
                        </div>
                    </div>
                ))}
            </div>
        </div>
    );
};

export default Timeline;
