# Flynn's Device Management Search Development Startup Script (PowerShell)
# Run both backend and frontend with proper setup

$ErrorActionPreference = "Stop"

# Colors
function Write-Success { Write-Host $args -ForegroundColor Green }
function Write-Info { Write-Host $args -ForegroundColor Cyan }
function Write-Warn { Write-Host $args -ForegroundColor Yellow }
function Write-Error { Write-Host $args -ForegroundColor Red }

Write-Info "========================================"
Write-Info "Flynn's Device Management Search - Development Startup"
Write-Info "========================================"
Write-Host ""

# Get script directory
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ScriptDir

# Backend setup
Write-Warn "Setting up Backend..."
Set-Location backend

# Check if venv exists
if (-Not (Test-Path "venv")) {
    Write-Warn "Creating virtual environment..."
    python -m venv venv
}

# Activate venv
& ".\venv\Scripts\Activate.ps1"

# Install/update dependencies
Write-Warn "Installing backend dependencies..."
pip install -q -r requirements.txt 2>&1 | Out-Null

# Create .env if it doesn't exist
if (-Not (Test-Path ".env")) {
    Write-Warn "Creating .env file..."
    Copy-Item .env.example .env
    Write-Success "✓ .env created (MOCK_MODE=true)"
}

Set-Location ..

# Frontend setup
Write-Warn "Setting up Frontend..."
Set-Location frontend

# Check if node_modules exists
if (-Not (Test-Path "node_modules")) {
    Write-Warn "Installing frontend dependencies..."
    npm install 2>&1 | Out-Null
    Write-Success "✓ Frontend dependencies installed"
}

Set-Location ..

Write-Host ""
Write-Success "✓ Setup complete!"
Write-Host ""
Write-Info "Starting services..."
Write-Host ""

# Start backend in background
Write-Warn "Starting Backend on http://localhost:8000"
Set-Location backend
& ".\venv\Scripts\Activate.ps1"
$BackendProcess = Start-Process -NoNewWindow -PassThru `
    -FilePath "python" `
    -ArgumentList "-m", "uvicorn", "app.main:app", "--reload", "--host", "0.0.0.0", "--port", "8000"
Set-Location ..

# Give backend time to start
Start-Sleep -Seconds 2

# Check if backend is running
if ($null -eq $BackendProcess -or $BackendProcess.HasExited) {
    Write-Error "✗ Backend failed to start"
    exit 1
}

Write-Success "✓ Backend started (PID: $($BackendProcess.Id))"

# Start frontend
Write-Warn "Starting Frontend on http://localhost:3000"
Set-Location frontend
$FrontendProcess = Start-Process -NoNewWindow -PassThru `
    -FilePath "npm" `
    -ArgumentList "run", "dev"
Set-Location ..

# Give frontend time to start
Start-Sleep -Seconds 3

Write-Success "✓ Frontend started (PID: $($FrontendProcess.Id))"

Write-Host ""
Write-Success "========================================"
Write-Success "All services running!"
Write-Success "========================================"
Write-Host ""
Write-Info "Frontend:  http://localhost:3000"
Write-Info "Backend:   http://localhost:8000"
Write-Info "API Docs:  http://localhost:8000/docs"
Write-Host ""
Write-Warn "Press Ctrl+C to stop all services"
Write-Host ""

# Wait for user input to exit
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

# Cleanup
Write-Warn "Shutting down services..."
Stop-Process -Id $BackendProcess.Id -Force 2>&1 | Out-Null
Stop-Process -Id $FrontendProcess.Id -Force 2>&1 | Out-Null
Write-Success "Services stopped"
