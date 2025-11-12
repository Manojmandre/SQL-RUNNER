# SQL Runner - Start both Frontend and Backend servers
# This script starts the Flask backend and React frontend concurrently

Write-Host "🚀 Starting SQL Runner (Frontend + Backend)..." -ForegroundColor Cyan
Write-Host ""

# Start Backend (Flask)
Write-Host "Starting Backend (Flask on port 5000)..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\backend'; python app.py"

# Wait a moment for backend to start
Start-Sleep -Seconds 2

# Start Frontend (React)
Write-Host "Starting Frontend (React on port 3000)..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\frontend'; npm start"

Write-Host ""
Write-Host "✅ Both servers are starting..." -ForegroundColor Green
Write-Host "📱 Frontend: http://localhost:3000" -ForegroundColor Cyan
Write-Host "🔌 Backend:  http://localhost:5000" -ForegroundColor Cyan
Write-Host ""
Write-Host "Close the spawned terminal windows to stop the servers." -ForegroundColor Gray
