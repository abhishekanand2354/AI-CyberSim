# AI Cyber Attack Simulation Platform

An **interactive, AI-powered educational platform** for cybersecurity training. Students experience realistic cyber attack scenarios, learn defense strategies, and track their performance through an intuitive dashboard.

## 🎯 Overview

This platform combines **modern full-stack development** with **AI/LLM integration** to create immersive cybersecurity training scenarios. Perfect for:
- Educational institutions
- Corporate security training
- Individual skill development
- Cybersecurity competitions

## ✨ Key Features

### 🔐 Authentication & User Management
- Secure registration and login (JWT-based)
- Role-based access control (Student, Instructor, Admin)
- User profile management
- Progress tracking

### 🎮 Scenario Management
- AI-generated attack scenarios
- Difficulty levels (Beginner, Intermediate, Advanced)
- Real-world based attack patterns
- Customizable scenarios

### ⚔️ Simulation Engine
- Real-time attack simulation
- Network topology visualization
- Step-by-step attack progression
- Interactive defense responses
- Detailed attack logs and timeline

### 📊 Analytics & Dashboard
- Performance metrics
- Risk trend analysis
- Attack type distribution
- User performance comparison
- Learning progress tracking

### 📈 Risk Assessment
- Vulnerability analysis
- Risk scoring
- Security recommendations
- Impact analysis

### 📄 Report Generation
- PDF reports with findings
- Performance summaries
- Detailed attack analysis
- Downloadable certificates

### 🤖 AI Integration
- Scenario generation using LLMs
- Smart defense suggestions
- Adaptive difficulty
- Personalized feedback

## 🏗️ Architecture

### Tech Stack

**Backend:**
- **Framework:** FastAPI (Python 3.8+)
- **Database:** MongoDB
- **Authentication:** JWT (python-jose)
- **ORM:** Motor (async MongoDB driver)
- **API Documentation:** Swagger/OpenAPI
- **Testing:** Pytest

**Frontend:**
- **Framework:** React 18
- **Build Tool:** Vite
- **Routing:** React Router v6
- **Charts:** Chart.js
- **Styling:** CSS3
- **HTTP Client:** Fetch API

**Infrastructure:**
- **Containerization:** Docker & Docker Compose
- **Server:** Uvicorn (async ASGI)
- **Development:** Hot Module Replacement (HMR)

### Project Structure

```
ai-cyber-sim/
├── backend/                          # FastAPI REST API
│   ├── app/
│   │   ├── auth/                    # Authentication & authorization
│   │   │   ├── routes.py
│   │   │   ├── schemas.py
│   │   │   ├── service.py
│   │   │   └── dependencies.py
│   │   ├── users/                   # User management
│   │   ├── scenarios/               # Scenario CRUD & management
│   │   ├── simulation/              # Attack simulation engine
│   │   ├── risk/                    # Risk analysis engine
│   │   ├── dashboard/               # Analytics & metrics
│   │   ├── reports/                 # PDF report generation
│   │   ├── ai/                      # LLM integration
│   │   ├── db/                      # MongoDB connection & indexes
│   │   └── utils/                   # Common utilities
│   ├── tests/                       # Pytest test suite
│   ├── requirements.txt
│   ├── .env.example
│   └── run_uvicorn.sh
│
├── frontend/                         # React + Vite SPA
│   ├── src/
│   │   ├── components/
│   │   │   ├── auth/               # Login & Register forms
│   │   │   ├── scenarios/          # Scenario management UI
│   │   │   ├── simulation/         # Simulation visualization
│   │   │   ├── dashboard/          # Analytics & charts
│   │   │   ├── reports/            # Report views
│   │   │   └── layout/             # Navigation & routing
│   │   ├── pages/                  # Page-level components
│   │   ├── api/                    # API client & hooks
│   │   ├── context/                # React Context (Auth)
│   │   ├── hooks/                  # Custom React hooks
│   │   └── styles/                 # Global & component styles
│   ├── public/
│   ├── package.json
│   ├── vite.config.js
│   └── index.html
│
├── docs/                            # API specifications
├── scripts/                         # Utility scripts
├── docker-compose.yml               # Multi-container setup
├── setup.sh                         # Automated setup
├── start.sh                         # Development startup
├── README.md                        # This file
├── QUICKSTART.md                    # Quick start guide
└── START_HERE.md                    # Getting started

```

## 🚀 Quick Start

### Prerequisites
- **Python 3.8+**
- **Node.js 16+** & npm
- **MongoDB 4.4+**
- **Git**

### Installation (30 seconds)

```bash
# 1. Clone the repository
git clone https://github.com/abhishekanand2354/AI-CyberSim.git
cd AI-CyberSim

# 2. Run automated setup
./setup.sh

# 3. Start the application
./start.sh
```

That's it! The application will automatically:
- ✅ Install all dependencies
- ✅ Configure MongoDB connection
- ✅ Start backend on http://localhost:8000
- ✅ Start frontend on http://localhost:5173

### Manual Setup

**Backend:**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
./run_uvicorn.sh
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

## 📖 Usage

### Access Points

| Service | URL | Purpose |
|---------|-----|---------|
| Frontend | http://localhost:5173 | Web application |
| Backend API | http://localhost:8000 | REST API |
| API Documentation | http://localhost:8000/docs | Swagger UI |
| Database | localhost:27017 | MongoDB |

### Getting Started

1. **Register** a new account or use default credentials:
   - Email: `test@example.com`
   - Password: `password123`

2. **Browse Scenarios** - View available cyber attack scenarios

3. **Run Simulation** - Start a scenario and experience the attack

4. **Defend & Learn** - Respond to attacks and see results

5. **Review Dashboard** - Track your progress and performance

6. **Generate Report** - Export your learning summary as PDF

## 🔧 Configuration

### Environment Variables

**Backend (.env):**
```dotenv
# Application
APP_NAME=AI Cyber Attack Simulation
DEBUG=True

# MongoDB
MONGODB_URI=mongodb://localhost:27017
MONGODB_DB_NAME=cyber_sim_db

# JWT Authentication
JWT_SECRET_KEY=your-secret-key-here
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=60

# LLM Configuration
LLM_PROVIDER=mock              # Options: openai, gemini, mock
OPENAI_API_KEY=your_key_here
GEMINI_API_KEY=your_key_here
LLM_MODEL=gpt-4
```

**Frontend (.env):**
```dotenv
VITE_API_BASE_URL=http://localhost:8000
```

## 🧪 Testing

### Run Tests
```bash
cd backend
source venv/bin/activate
pytest tests/ -v
```

### Test Coverage
```bash
pytest --cov=app tests/
```

## 📚 API Documentation

Complete API documentation is available at:
- **Interactive:** http://localhost:8000/docs (Swagger UI)
- **Alternative:** http://localhost:8000/redoc (ReDoc)
- **Spec:** http://localhost:8000/openapi.json

### Key Endpoints

**Authentication:**
- `POST /api/auth/register` - Create new account
- `POST /api/auth/login` - Login to account
- `POST /api/auth/logout` - Logout
- `GET /api/auth/me` - Get current user

**Scenarios:**
- `GET /api/scenarios` - List all scenarios
- `POST /api/scenarios` - Create new scenario
- `GET /api/scenarios/{id}` - Get scenario details
- `POST /api/scenarios/{id}/run` - Start simulation

**Simulations:**
- `GET /api/simulations` - List user simulations
- `POST /api/simulations/{id}/step` - Progress attack
- `GET /api/simulations/{id}/logs` - Get attack logs

**Dashboard:**
- `GET /api/dashboard/metrics` - User metrics
- `GET /api/dashboard/trends` - Risk trends
- `GET /api/dashboard/performance` - Performance data

**Reports:**
- `POST /api/reports/generate` - Generate PDF report
- `GET /api/reports/{id}` - Download report

## 🐳 Docker Support

Start with Docker Compose:
```bash
docker-compose up -d
```

This starts:
- Backend API (port 8000)
- Frontend (port 5173)
- MongoDB (port 27017)

## 🔐 Security Features

- ✅ JWT token-based authentication
- ✅ Password hashing with bcrypt
- ✅ CORS protection
- ✅ Input validation with Pydantic
- ✅ SQL injection prevention (MongoDB)
- ✅ XSS protection
- ✅ Rate limiting support

## 📊 Database Schema

**Users Collection:**
```javascript
{
  _id: ObjectId,
  email: String (unique),
  fullName: String,
  passwordHash: String,
  organization: String,
  role: String,
  createdAt: Date,
  updatedAt: Date
}
```

**Scenarios Collection:**
```javascript
{
  _id: ObjectId,
  title: String,
  description: String,
  difficulty: String,
  attackType: String,
  steps: Array,
  objectives: Array,
  createdBy: ObjectId,
  createdAt: Date
}
```

**Simulations Collection:**
```javascript
{
  _id: ObjectId,
  userId: ObjectId,
  scenarioId: ObjectId,
  status: String,
  currentStep: Number,
  score: Number,
  startedAt: Date,
  completedAt: Date,
  logs: Array
}
```

## 🎓 Learning Outcomes

Upon completing scenarios, students will learn:

- **Reconnaissance** - Information gathering techniques
- **Scanning** - Network and service scanning
- **Exploitation** - Vulnerability exploitation
- **Post-Exploitation** - Privilege escalation & persistence
- **Defense** - Security hardening
- **Incident Response** - Attack remediation
- **Forensics** - Digital evidence collection

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 Development Guidelines

- Follow PEP 8 for Python code
- Use ESLint for JavaScript/React
- Write unit tests for new features
- Update documentation
- Use meaningful commit messages

## 🐛 Known Issues

- WebSocket connections for real-time updates require authenticated user
- Large PDF reports may take time to generate
- Mobile responsiveness needs optimization

## 🗺️ Roadmap

- [ ] Real-time WebSocket updates
- [ ] Mobile application (React Native)
- [ ] Advanced AI scenario generation
- [ ] Multi-player scenarios
- [ ] Leaderboards & achievements
- [ ] Integration with real lab environments
- [ ] Video tutorial walkthroughs
- [ ] Export to common formats (SCAP, STIX)

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

**Abhishek Anand**
- GitHub: [@abhishekanand2354](https://github.com/abhishekanand2354)
- LinkedIn: [Abhishek Anand](https://linkedin.com/in/abhishek-anand-cybersecurity)
- Email: abhishekanand2354@gmail.com

## 🙏 Acknowledgments

- FastAPI documentation and community
- React ecosystem
- MongoDB documentation
- Open source cybersecurity community
- Educational cybersecurity platforms

## 📞 Support

For issues, questions, or suggestions:

1. **GitHub Issues:** [Report a bug](https://github.com/abhishekanand2354/AI-CyberSim/issues)
2. **Discussions:** [Start a discussion](https://github.com/abhishekanand2354/AI-CyberSim/discussions)
3. **Email:** abhishekanand2354@gmail.com

## ⭐ Star History

If you find this project helpful, please consider giving it a star! ⭐

---

**Happy Learning & Stay Secure! 🔐**

