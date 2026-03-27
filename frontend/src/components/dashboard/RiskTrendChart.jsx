import React from 'react';
import { Line } from 'react-chartjs-2';
import {
    Chart as ChartJS,
    CategoryScale,
    LinearScale,
    PointElement,
    LineElement,
    Title,
    Tooltip,
    Legend
} from 'chart.js';

ChartJS.register(
    CategoryScale,
    LinearScale,
    PointElement,
    LineElement,
    Title,
    Tooltip,
    Legend
);

const RiskTrendChart = ({ data }) => {
    const chartData = {
        labels: data.map(item => item.date),
        datasets: [{
            label: 'Average Threat Severity',
            data: data.map(item => item.averageThreatSeverity),
            borderColor: '#FF6384',
            backgroundColor: 'rgba(255, 99, 132, 0.2)',
            tension: 0.4
        }]
    };

    const options = {
        responsive: true,
        plugins: {
            legend: {
                position: 'top'
            }
        },
        scales: {
            y: {
                beginAtZero: true,
                max: 10
            }
        }
    };

    return <Line data={chartData} options={options} />;
};

export default RiskTrendChart;
