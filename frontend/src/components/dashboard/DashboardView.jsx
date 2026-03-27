import React, { useState, useEffect } from 'react';
import { getAttackDistribution, getRiskTrends, getUserPerformance } from '../../api/dashboard';
import AttackTypeChart from './AttackTypeChart';
import RiskTrendChart from './RiskTrendChart';
import UserPerformanceChart from './UserPerformanceChart';
import '../../styles/dashboard.css';

const DashboardView = () => {
    const [attackData, setAttackData] = useState(null);
    const [riskData, setRiskData] = useState(null);
    const [performanceData, setPerformanceData] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const fetchData = async () => {
            try {
                const [attack, risk, performance] = await Promise.all([
                    getAttackDistribution(),
                    getRiskTrends(),
                    getUserPerformance()
                ]);

                setAttackData(attack.data);
                setRiskData(risk.data);
                setPerformanceData(performance.data);
            } catch (error) {
                console.error('Failed to fetch dashboard data:', error);
            } finally {
                setLoading(false);
            }
        };

        fetchData();
    }, []);

    if (loading) {
        return <div className="loading">Loading dashboard...</div>;
    }

    return (
        <div className="dashboard-view">
            <div className="dashboard-grid">
                <div className="dashboard-card">
                    <h3>Attack Type Distribution</h3>
                    {attackData && <AttackTypeChart data={attackData} />}
                </div>

                <div className="dashboard-card">
                    <h3>Risk Trend Over Time</h3>
                    {riskData && <RiskTrendChart data={riskData} />}
                </div>

                <div className="dashboard-card full-width">
                    <h3>User Performance</h3>
                    {performanceData && <UserPerformanceChart data={performanceData} />}
                </div>
            </div>
        </div>
    );
};

export default DashboardView;
