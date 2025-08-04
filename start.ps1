# Chat Application Startup Script
Write-Host "Starting Chat Application..." -ForegroundColor Green

# Navigate to project directory
Set-Location "C:\chat_app\chat_app"

# Stop any existing containers
Write-Host "Stopping existing containers..." -ForegroundColor Yellow
docker-compose down

# Start services
Write-Host "Starting Docker containers..." -ForegroundColor Yellow
docker-compose up -d

# Wait for services to start
Write-Host "Waiting for services to start (60 seconds)..." -ForegroundColor Yellow
Start-Sleep -Seconds 60

# Check if containers are running
Write-Host "Checking container status..." -ForegroundColor Yellow
$containers = docker-compose ps --format json | ConvertFrom-Json
$running = $containers | Where-Object { $_.State -eq "running" }
Write-Host "Running containers: $($running.Count)" -ForegroundColor Green

# Create database table if needed
Write-Host "Setting up database..." -ForegroundColor Yellow
try {
    docker-compose exec flask python test_db.py
    Write-Host "Database setup completed!" -ForegroundColor Green
} catch {
    Write-Host "Database setup failed: $($_.Exception.Message)" -ForegroundColor Red
}

# Test Kafka connectivity
Write-Host "Testing Kafka connectivity..." -ForegroundColor Yellow
try {
    docker-compose exec flask python test_kafka.py
    Write-Host "Kafka test completed!" -ForegroundColor Green
} catch {
    Write-Host "Kafka test failed: $($_.Exception.Message)" -ForegroundColor Red
}

# Test health endpoint
Write-Host "Testing health endpoint..." -ForegroundColor Yellow
try {
    $health = Invoke-RestMethod -Uri "http://localhost:5000/health" -Method GET -TimeoutSec 30
    Write-Host "Health check passed!" -ForegroundColor Green
} catch {
    Write-Host "Health check failed: $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host "Application is ready!" -ForegroundColor Green
Write-Host "Web Interface: http://localhost:5000" -ForegroundColor Cyan
Write-Host "Check logs: docker-compose logs -f" -ForegroundColor Cyan
Write-Host "Stop app: docker-compose down" -ForegroundColor Cyan 