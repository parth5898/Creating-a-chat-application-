# Chat Application Stop Script
Write-Host "Stopping Chat Application..." -ForegroundColor Yellow

# Navigate to project directory
Set-Location "C:\chat_app\chat_app"

# Stop all containers
docker-compose down

Write-Host "Chat Application stopped!" -ForegroundColor Green
Write-Host "To start again: .\start.ps1" -ForegroundColor Cyan 