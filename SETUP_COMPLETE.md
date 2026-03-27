# Project Status - Runnable ✓

This project has been configured for local development and is now **runnable**.

## What's Been Set Up

### 1. **Environment Configuration** ✓
- `backend/.env` - Backend environment variables configured
- `frontend/.env` - Frontend environment variables configured
- All default values set for local development

### 2. **Startup Scripts** ✓
- `setup.sh` - One-time setup script (installs dependencies)
- `start.sh` - Unified startup script (runs both services)
- `backend/run_uvicorn.sh` - Already configured

### 3. **Documentation** ✓
- `README.md` - Complete project overview and setup guide
- `QUICKSTART.md` - Fast track to running the application

## How to Run

### First Time Setup
```bash
cd "/Users/abhishekanand/Downloads/gen AI project/ai-cyber-sim"
./setup.sh
```

### Start the Application
```bash
cd "/Users/abhishekanand/Downloads/gen AI project/ai-cyber-sim"
./start.sh
```

Then open: **http://localhost:5173**

## System Requirements

- ✓ Python 3.8+ (You have 3.13.9)
- ✓ Node.js 16+
- ✓ MongoDB 4.4+ (Should be running on localhost:27017)

## What Gets Started

1. **Backend API** - http://localhost:8000
   - REST API with FastAPI
   - Swagger docs: http://localhost:8000/docs
   - Auto-reloads on code changes

2. **Frontend** - http://localhost:5173
   - React application with Vite
   - Auto-reloads on code changes

3. **Database** - localhost:27017
   - MongoDB (must be running separately)

## Project Structure

```
ai-cyber-sim/
├── backend/                    # FastAPI backend
│   ├── app/                   # Main application
│   │   ├── auth/              # Authentication
│   │   ├── users/             # User management
│   │   ├── scenarios/         # Cyber scenarios
│   │   ├── simulation/        # Simulation engine
│   │   ├── ai/                # AI/LLM integration
│   │   ├── db/                # Database
│   │   └── ...
│   ├── requirements.txt       # Python dependencies
│   ├── .env                   # Environment config
│   └── run_uvicorn.sh        # Backend startup
│
├── frontend/                   # React frontend
│   ├── src/                   # Source code
│   │   ├── components/        # React components
│   │   ├── pages/            # Page components
│   │   ├── api/              # API client
│   │   └── ...
│   ├── package.json          # Node dependencies
│   ├── .env                  # Environment config
│   └── vite.config.js        # Vite config
│
├── setup.sh                   # Initial setup
├── start.sh                   # Start both services
├── README.md                  # Full documentation
├── QUICKSTART.md             # Quick start guide
└── .gitignore                # Git ignore rules
```

## Troubleshooting

**MongoDB not running?**
```bash
brew services start mongodb-community
```

**Port already in use?**
```bash
# Kill the process using the port
lsof -i :8000  # or :5173
kill -9 <PID>
```

**Dependencies not installing?**
```bash
cd backend
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Next Steps

1. **Install MongoDB** if not already running
2. **Run the setup**: `./setup.sh`
3. **Start the app**: `./start.sh`
4. **Open browser**: http://localhost:5173

---

✅ **The project is ready to run!**
