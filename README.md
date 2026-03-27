# AI Cyber Attack Simulation

An educational cybersecurity training tool with AI-generated attack scenarios.

## Prerequisites

- **Node.js** 16+ and npm
- **Python** 3.8+
- **MongoDB** 4.4+ (running on localhost:27017)

## Setup

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a Python virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Ensure MongoDB is running:
```bash
# If you have MongoDB installed locally:
mongod
```

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

## Running the Application

### Option 1: Run Both Services (Recommended)

From the project root, you can start both services:

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate
./run_uvicorn.sh
# or: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

The application will be available at:
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

### Option 2: Using Docker (Optional)

Docker setup to be added.

## Project Structure

```
├── backend/              # FastAPI backend
│   ├── app/
│   │   ├── auth/        # Authentication & authorization
│   │   ├── users/       # User management
│   │   ├── scenarios/   # Cyber scenarios
│   │   ├── simulation/  # Simulation engine
│   │   ├── risk/        # Risk analysis
│   │   ├── dashboard/   # Dashboard data
│   │   ├── ai/          # AI/LLM integration
│   │   ├── db/          # Database configuration
│   │   └── utils/       # Utility functions
│   ├── requirements.txt
│   └── run_uvicorn.sh
└── frontend/            # React frontend
    ├── src/
    │   ├── components/  # React components
    │   ├── pages/       # Page components
    │   ├── api/         # API client
    │   ├── context/     # React context
    │   ├── styles/      # CSS files
    │   └── index.js
    ├── package.json
    └── vite.config.js
```

## Development

- Backend changes auto-reload via `--reload` flag
- Frontend changes auto-reload via Vite HMR
- Check API documentation at http://localhost:8000/docs

## Environment Configuration

Configuration is managed through `.env` files:
- Backend: `backend/.env`
- Frontend: `frontend/.env`

Key environment variables are already configured for local development.

## Testing

Run backend tests:
```bash
cd backend
pytest tests/
```

## Troubleshooting

**MongoDB Connection Failed:**
- Ensure MongoDB is running on localhost:27017
- Check MongoDB is accessible: `mongosh`

**Port Already in Use:**
- Backend (8000): `lsof -i :8000` to find process
- Frontend (5173): `lsof -i :5173` to find process

**Module Import Errors:**
- Backend: Ensure virtual environment is activated
- Frontend: Run `npm install` again

## License

Educational use only.
