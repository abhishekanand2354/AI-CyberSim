import React, { useState } from 'react';
import { createScenario } from '../../api/scenarios';
import '../../styles/forms.css';

const ScenarioForm = ({ onSuccess }) => {
    const [formData, setFormData] = useState({
        name: '',
        description: '',
        attackType: 'phishing',
        networkSize: 'small',
        targetSystem: 'windows',
        difficulty: 'beginner',
        mode: 'training'
    });
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState('');

    const handleChange = (e) => {
        const { name, value } = e.target;
        setFormData(prev => ({ ...prev, [name]: value }));
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        setError('');

        try {
            await createScenario(formData);
            onSuccess();
        } catch (err) {
            setError(err.message || 'Failed to create scenario');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="scenario-form">
            <h3>Create New Scenario</h3>

            {error && <div className="error-message">{error}</div>}

            <form onSubmit={handleSubmit}>
                <div className="form-row">
                    <div className="form-group">
                        <label>Name *</label>
                        <input
                            type="text"
                            name="name"
                            value={formData.name}
                            onChange={handleChange}
                            required
                        />
                    </div>

                    <div className="form-group">
                        <label>Attack Type *</label>
                        <select name="attackType" value={formData.attackType} onChange={handleChange}>
                            <option value="phishing">Phishing</option>
                            <option value="ransomware">Ransomware</option>
                            <option value="ddos">DDoS</option>
                            <option value="sql_injection">SQL Injection</option>
                            <option value="insider_threat">Insider Threat</option>
                            <option value="mitm">Man-in-the-Middle</option>
                        </select>
                    </div>
                </div>

                <div className="form-row">
                    <div className="form-group">
                        <label>Network Size *</label>
                        <select name="networkSize" value={formData.networkSize} onChange={handleChange}>
                            <option value="small">Small (5-10 nodes)</option>
                            <option value="medium">Medium (10-30 nodes)</option>
                            <option value="large">Large (30-100 nodes)</option>
                        </select>
                    </div>

                    <div className="form-group">
                        <label>Target System *</label>
                        <select name="targetSystem" value={formData.targetSystem} onChange={handleChange}>
                            <option value="windows">Windows</option>
                            <option value="linux">Linux</option>
                            <option value="web_server">Web Server</option>
                            <option value="cloud">Cloud</option>
                        </select>
                    </div>
                </div>

                <div className="form-row">
                    <div className="form-group">
                        <label>Difficulty *</label>
                        <select name="difficulty" value={formData.difficulty} onChange={handleChange}>
                            <option value="beginner">Beginner</option>
                            <option value="intermediate">Intermediate</option>
                            <option value="advanced">Advanced</option>
                        </select>
                    </div>

                    <div className="form-group">
                        <label>Mode *</label>
                        <select name="mode" value={formData.mode} onChange={handleChange}>
                            <option value="training">Training</option>
                            <option value="evaluation">Evaluation</option>
                        </select>
                    </div>
                </div>

                <div className="form-group">
                    <label>Description</label>
                    <textarea
                        name="description"
                        value={formData.description}
                        onChange={handleChange}
                        rows="3"
                    />
                </div>

                <button type="submit" disabled={loading} className="btn btn-primary">
                    {loading ? 'Creating...' : 'Create Scenario'}
                </button>
            </form>
        </div>
    );
};

export default ScenarioForm;
