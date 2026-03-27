import React from 'react';

const ReportView = ({ reportUrl }) => {
    return (
        <div className="report-view">
            <h3>PDF Report</h3>
            <p>Download the detailed simulation report:</p>
            <a href={reportUrl} download className="btn btn-primary">
                📄 Download PDF Report
            </a>
        </div>
    );
};

export default ReportView;
