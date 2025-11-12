#!/bin/bash
# SQL Runner - Start both Frontend and Backend servers
# This script starts the Flask backend and React frontend concurrently

echo "🚀 Starting SQL Runner (Frontend + Backend)..."
echo ""

# Start Backend (Flask) in the background
echo "Starting Backend (Flask on port 5000)..."
cd backend
python app.py &
BACKEND_PID=$!
cd ..

# Wait a moment for backend to start
sleep 2

# Start Frontend (React) in the background
echo "Starting Frontend (React on port 3000)..."
cd frontend
npm start &
FRONTEND_PID=$!
cd ..

echo ""
echo "✅ Both servers are starting..."
echo "📱 Frontend: http://localhost:3000"
echo "🔌 Backend:  http://localhost:5000"
echo ""

# Wait for both processes
wait $BACKEND_PID $FRONTEND_PID
