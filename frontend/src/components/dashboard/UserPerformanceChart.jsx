import React from 'react';
import { Bar } from 'react-chartjs-2';
import {
    Chart as ChartJS,
    CategoryScale,
    LinearScale,
    BarElement,
    Title,
    Tooltip,
    Legend
} from 'chart.js';

ChartJS.register(
    CategoryScale,
    LinearScale,
    BarElement,
    Title,
    Tooltip,
    Legend
);

const UserPerformanceChart = ({ data }) => {
    const chartData = {
        labels: data.map((item, index) => `User ${index + 1}`),
        datasets: [
            {
                label: 'Total Simulations',
                data: data.map(item => item.totalSimulations),
                backgroundColor: '#36A2EB'
            },
            {
                label: 'Average Score %',
                data: data.map(item => item.averageScorePercent),
                backgroundColor: '#4BC0C0'
            }
        ]
    };

    const options = {
        responsive: true,
        plugins: {
            legend: {
                position: 'top'
            }
        }
    };

    return <Bar data={chartData} options={options} />;
};

export default UserPerformanceChart;
