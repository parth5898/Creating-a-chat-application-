# Chat Application Status Script
Write-Host "Chat Application Status" -ForegroundColor Cyan

# Navigate to project directory
Set-Location "C:\chat_app\chat_app"

# Check container status
Write-Host "`nContainer Status:" -ForegroundColor Yellow
docker-compose ps

# Check health endpoint
Write-Host "`nHealth Check:" -ForegroundColor Yellow
try {
    $health = Invoke-RestMethod -Uri "http://localhost:5000/health" -Method GET -TimeoutSec 10
    Write-Host "Application is healthy!" -ForegroundColor Green
    Write-Host "   Kafka Producer: $($health.kafka_producer)" -ForegroundColor Green
    Write-Host "   Kafka Consumer: $($health.kafka_consumer)" -ForegroundColor Green
    Write-Host "   Available Topics: $($health.available_topics -join ', ')" -ForegroundColor Green
} catch {
    Write-Host "Health check failed: $($_.Exception.Message)" -ForegroundColor Red
}

# Check recent messages
Write-Host "`nRecent Messages:" -ForegroundColor Yellow
try {
    $messages = Invoke-RestMethod -Uri "http://localhost:5000/messages" -Method GET -TimeoutSec 10
    if ($messages.Count -gt 0) {
        $messages | Select-Object -Last 3 | ForEach-Object {
            Write-Host "   $($_.sender) -> $($_.receiver): $($_.message)" -ForegroundColor White
        }
    } else {
        Write-Host "   No messages yet" -ForegroundColor Gray
    }
} catch {
    Write-Host "Could not fetch messages: $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host "`nWeb Interface: http://localhost:5000" -ForegroundColor Cyan 