# Chat Application with Kafka and MySQL

A real-time chat application built with Flask, Apache Kafka, and MySQL.

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose installed
- PowerShell (for Windows)

### One-Command Startup
```powershell
.\start.ps1
```

### Manual Startup
```powershell
cd C:\chat_app\chat_app
docker-compose up -d
Start-Sleep -Seconds 60
docker-compose exec flask python test_db.py
docker-compose exec flask python test_kafka.py
```

## 📋 Available Scripts

| Script | Description |
|--------|-------------|
| `start.ps1` | Start the entire application with health checks |
| `stop.ps1` | Stop all containers |
| `status.ps1` | Check application status and health |
| `start-one-line.ps1` | One-line startup command |

## 🛠️ Commands

### Start Application
```powershell
.\start.ps1
```

### Stop Application
```powershell
.\stop.ps1
```

### Check Status
```powershell
.\status.ps1
```

### View Logs
```powershell
# All services
docker-compose logs

# Specific service
docker-compose logs flask
docker-compose logs kafka
docker-compose logs consumer
docker-compose logs mysql

# Follow logs in real-time
docker-compose logs -f
```

### Test Components
```powershell
# Test Kafka
docker-compose exec flask python test_kafka.py

# Test Database
docker-compose exec flask python test_db.py

# Test Health
Invoke-RestMethod -Uri "http://localhost:5000/health" -Method GET
```

## 🌐 Web Interface

### Main Chat Application
Open your browser and navigate to: `http://localhost:5000`

### Admin Dashboard
Monitor online users, message activity, and system statistics at: `http://localhost:5000/admin`

## 📡 API Endpoints

### Send Message
```powershell
$body = @{sender='user1'; receiver='user2'; message='Hello!'} | ConvertTo-Json
Invoke-RestMethod -Uri "http://localhost:5000/send" -Method POST -Body $body -ContentType "application/json"
```

### Get Messages
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/messages" -Method GET
```

### Get Online Users
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/online-users" -Method GET
```

### Get Message Activity
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/message-activity" -Method GET
```

### Get System Statistics
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/system-stats" -Method GET
```

### Get User Statistics
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/user-stats/username" -Method GET
```

### Health Check
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/health" -Method GET
```

## 🏗️ Architecture

- **Flask**: Web application and API
- **Apache Kafka**: Message queue for real-time messaging
- **MySQL**: Database for message storage
- **Zookeeper**: Kafka coordination service
- **Consumer**: Background service to process messages

## 🔧 Troubleshooting

### If containers won't start:
```powershell
docker-compose down
docker-compose up -d --build
```

### If database errors occur:
```powershell
docker-compose exec flask python test_db.py
```

### If Kafka connection fails:
```powershell
docker-compose exec flask python test_kafka.py
```

### Check container status:
```powershell
docker-compose ps
```

## 📊 Monitoring

- **Web Interface**: http://localhost:5000
- **Health Check**: http://localhost:5000/health
- **Container Logs**: `docker-compose logs -f`
- **Status Check**: `.\status.ps1`

## 🎯 Features

- ✅ Real-time messaging via Kafka
- ✅ Message persistence in MySQL
- ✅ Web interface for sending messages
- ✅ REST API for integration
- ✅ Health monitoring
- ✅ Automatic database setup
- ✅ One-command startup/shutdown
- ✅ **Online user tracking** - See who is currently logged in
- ✅ **Message activity monitoring** - Track who is messaging whom
- ✅ **Admin dashboard** - Real-time monitoring interface
- ✅ **User statistics** - Message counts and activity metrics
- ✅ **System statistics** - Overall usage and performance metrics

## 🚀 Ready to Use!

Your chat application is now fully configured and ready to use. Just run `.\start.ps1` to get started! 

## Real-Time Chat & Calls (Microsoft Teams Style)

This app now supports:
- Real-time 1:1 chat (instant messaging)
- Audio and video calls between users (WebRTC)
- Modern Microsoft Teams-style UI

### Requirements
All dependencies are listed in `requirements.txt` and installed automatically by Docker:
- flask
- flask-socketio
- eventlet
- kafka-python
- mysql-connector-python
- requests

### How to Run (Automation)

1. **Start everything (build, install, run, test):**
   ```sh
   python restart_and_test.py
   ```
   This will:
   - Build and start Docker containers
   - Install all dependencies
   - Run the app with real-time chat and call support
   - Test Kafka and health endpoints
   - Show recent logs

2. **Access the app:**
   - Open your browser at [http://localhost:5000](http://localhost:5000)
   - Enter your username when prompted
   - Click a user in the sidebar to chat or start a call

**No manual installation or extra steps are needed!**

--- 