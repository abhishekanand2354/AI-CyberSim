# Contributing to AI Cyber Attack Simulation Platform

First off, thanks for considering contributing to AI Cyber Sim! It's people like you that make this platform such a great tool for cybersecurity education.

## Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the issue list as you might find out that you don't need to create one. When you are creating a bug report, please include as many details as possible:

* **Use a clear and descriptive title**
* **Describe the exact steps which reproduce the problem**
* **Provide specific examples to demonstrate the steps**
* **Describe the behavior you observed after following the steps**
* **Explain which behavior you expected to see instead and why**
* **Include screenshots and animated GIFs if possible**
* **Include your environment details** (OS, Python version, Node version, etc.)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, please include:

* **Use a clear and descriptive title**
* **Provide a step-by-step description of the suggested enhancement**
* **Provide specific examples to demonstrate the steps**
* **Describe the current behavior and expected behavior**
* **Explain why this enhancement would be useful**

### Pull Requests

* Fill in the required template
* Follow the Python and JavaScript style guides
* Include appropriate test cases
* End all files with a newline
* Add tests and update documentation as needed

## Development Setup

### Prerequisites
- Python 3.8+
- Node.js 16+
- MongoDB 4.4+
- Git

### Setup Development Environment

```bash
# 1. Fork and clone the repository
git clone https://github.com/YOUR-USERNAME/AI-CyberSim.git
cd AI-CyberSim

# 2. Create a feature branch
git checkout -b feature/your-feature-name

# 3. Run setup script
./setup.sh

# 4. Create .env file for testing
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env

# 5. Start development servers
./start.sh
```

## Styleguides

### Python Style Guide

* Follow PEP 8
* Use 4 spaces for indentation
* Keep lines to a maximum of 100 characters
* Use meaningful variable names
* Add docstrings to functions and classes

Example:
```python
def calculate_risk_score(scenario: dict) -> float:
    """
    Calculate risk score for a given scenario.
    
    Args:
        scenario: Dictionary containing scenario data
        
    Returns:
        float: Risk score between 0 and 100
    """
    # Implementation
    return score
```

### JavaScript/React Style Guide

* Use ESLint configuration
* Use 4 spaces for indentation
* Use camelCase for variable names
* Use PascalCase for component names
* Add JSDoc comments for functions

Example:
```javascript
/**
 * Fetch scenario details from API
 * @param {string} scenarioId - The scenario ID
 * @returns {Promise<Object>} Scenario data
 */
const fetchScenarioDetails = async (scenarioId) => {
  // Implementation
};
```

### Git Commit Messages

* Use the present tense ("Add feature" not "Added feature")
* Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
* Limit the first line to 72 characters or less
* Reference issues and pull requests liberally after the first line

Example:
```
Add WebSocket support for real-time updates

- Implement WebSocket connection manager
- Add authentication for WebSocket connections
- Update frontend to handle real-time events

Fixes #123
```

## Testing

### Backend Tests

```bash
cd backend
source venv/bin/activate
pytest tests/ -v
```

### Frontend Tests

```bash
cd frontend
npm test
```

### Coverage

```bash
cd backend
pytest --cov=app tests/
```

All tests must pass before submitting a pull request.

## Documentation

* Update README.md if you change functionality
* Add docstrings to new functions
* Update API documentation for new endpoints
* Include examples in documentation

## Process for Significant Changes

1. Create an issue describing the change
2. Discuss the approach with maintainers
3. Fork and create a feature branch
4. Make incremental commits
5. Add tests and documentation
6. Submit a pull request
7. Respond to code review feedback

## Additional Notes

### Issue and Pull Request Labels

* `bug` - Something isn't working
* `enhancement` - New feature or request
* `documentation` - Improvements or additions to documentation
* `good first issue` - Good for newcomers
* `help wanted` - Extra attention is needed
* `question` - Further information is requested

## Questions?

Feel free to create an issue with the label `question` or reach out to the maintainers.

---

Thank you for contributing! 🎉

