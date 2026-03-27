# Quick Start Guide

## 🚀 Fastest Way to Run

### Prerequisites
1. **MongoDB** - [Download](https://www.mongodb.com/try/download/community)
   ```bash
   brew install mongodb-community
   brew services start mongodb-community
   ```

2. **Python 3.8+** - [Download](https://www.python.org/downloads/)

3. **Node.js 16+** - [Download](https://nodejs.org/)

### One-Command Setup (First Time)
```bash
./setup.sh
```

This will:
- Create Python virtual environment
- Install all backend dependencies
- Install all frontend dependencies  
- Create necessary directories

### Start the Application
```bash
./start.sh
```

This will:
- Start the backend on http://localhost:8000
- Start the frontend on http://localhost:5173
- Automatically open the frontend in your browser

## 📍 What's Running

| Service | URL | Purpose |
|---------|-----|---------|
| Frontend | http://localhost:5173 | React web application |
| Backend API | http://localhost:8000 | FastAPI REST API |
| API Docs | http://localhost:8000/docs | Interactive Swagger documentation |
| Database | localhost:27017 | MongoDB |

## ⚡ Manual Startup (If Preferred)

### Terminal 1 - Backend
```bash
cd backend
source venv/bin/activate
./run_uvicorn.sh
```

### Terminal 2 - Frontend
```bash
cd frontend
npm run dev
```

## 🔧 If Something Goes Wrong

### MongoDB Connection Issues
```bash
# Check if MongoDB is running
mongosh

# Or start it
brew services start mongodb-community
```

### Python Dependencies Issues
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt --force-reinstall
```

### Node Dependencies Issues
```bash
cd frontend
npm install
npm run dev
```

### Port Already in Use
```bash
# Find process using port 8000
lsof -i :8000

# Find process using port 5173
lsof -i :5173

# Kill by PID
kill -9 <PID>
```

## 📝 Default Test User

After first run, a test user is available:
- **Email:** test@example.com
- **Password:** password123

Or register a new account on the Register page.

## 🧪 Running Tests

### Backend Tests
```bash
cd backend
source venv/bin/activate
pytest tests/
```

## 📚 Documentation

- API Documentation: http://localhost:8000/docs
- Frontend Code: `frontend/src/`
- Backend Code: `backend/app/`

## 💡 Development Tips

- Backend auto-reloads on code changes (enabled in run_uvicorn.sh)
- Frontend auto-reloads via Vite HMR
- Check browser console and terminal for error messages
- API responses are logged in the backend terminal

## 🛑 Stopping the Application

Press `Ctrl+C` in the terminal running `./start.sh` to stop both services.

---

**Having Issues?** Check the main [README.md](./README.md) for more detailed information.
