# Last Seen Functionality - Direct Chats Only

## Overview

This chat application implements **last seen functionality exclusively for direct chats between two users**. Chatroom/group messages do **NOT** trigger last seen tracking, as per the requirement.

## Key Features

### ✅ Direct Chats (WITH Last Seen)
- **Last seen timestamps** are tracked when users send direct messages
- **Automatic updates** when a user sends a message to another user
- **Manual mark as read** functionality available
- **API endpoints** to retrieve last seen information
- **Real-time updates** in the web interface

### ❌ Chatrooms (NO Last Seen)
- **No last seen tracking** for group/chatroom messages
- **No timestamp updates** when users post in chatrooms
- **Explicitly excluded** from last seen functionality
- **Clear indication** in UI that last seen is not available

## Database Schema

### `last_seen_direct_chats` Table
```sql
CREATE TABLE last_seen_direct_chats (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(255) NOT NULL,
    chat_partner VARCHAR(255) NOT NULL,
    last_seen_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY unique_chat_pair (username, chat_partner),
    INDEX idx_username (username),
    INDEX idx_chat_partner (chat_partner)
);
```

**Important Notes:**
- Only stores direct chat interactions
- Uses unique constraint to prevent duplicates
- Indexed for fast lookups
- **No entries for chatroom activity**

## API Endpoints

### Direct Chat Endpoints (WITH Last Seen)

#### 1. Get Direct Chat Messages + Last Seen
```http
GET /direct-chat/{user1}/{user2}
```
**Response:**
```json
{
    "messages": [...],
    "last_seen": "2024-01-15T14:30:00",
    "chat_type": "direct"
}
```

#### 2. Get Last Seen for Specific Direct Chat
```http
GET /last-seen/{username}/{chat_partner}
```
**Response:**
```json
{
    "last_seen": "2024-01-15T14:30:00",
    "username": "Alice",
    "chat_partner": "Bob"
}
```

#### 3. Get All Direct Chat Last Seen for User
```http
GET /last-seen/{username}
```
**Response:**
```json
{
    "username": "Alice",
    "direct_chats_last_seen": [
        {
            "chat_partner": "Bob",
            "last_seen_at": "2024-01-15T14:30:00"
        },
        {
            "chat_partner": "Charlie",
            "last_seen_at": "2024-01-15T13:45:00"
        }
    ]
}
```

#### 4. Mark Direct Chat as Read
```http
POST /mark-read
Content-Type: application/json

{
    "username": "Alice",
    "chat_partner": "Bob"
}
```

#### 5. Send Direct Message (Auto-updates Last Seen)
```http
POST /send
Content-Type: application/json

{
    "sender": "Alice",
    "receiver": "Bob",
    "message": "Hello!"
}
```

### Chatroom Endpoints (NO Last Seen)

#### 6. Get Chatroom Messages (No Last Seen)
```http
GET /chatroom/{chatroom_name}
```
**Response:**
```json
{
    "messages": [...],
    "chat_type": "chatroom",
    "note": "Last seen not available for chatrooms"
}
```

#### 7. Send Chatroom Message (No Last Seen Tracking)
```http
POST /chatroom/{chatroom_name}/message
Content-Type: application/json

{
    "sender": "Alice",
    "message": "Hello everyone!"
}
```

## Implementation Details

### Automatic Last Seen Updates
- **Direct messages**: Last seen is automatically updated when a user sends a direct message
- **Chatroom messages**: No last seen updates occur

### Database Functions
```python
# Updates last seen for direct chats only
def update_last_seen_direct_chat(username, chat_partner)

# Retrieves last seen for direct chats only  
def get_last_seen_direct_chat(username, chat_partner)

# Gets all direct chat last seen for a user
def get_all_direct_chat_last_seen(username)

# Direct message insertion (triggers last seen update)
def insert_message(sender, receiver, message)

# Chatroom message insertion (NO last seen update)
def insert_chatroom_message(chatroom_name, sender, message)
```

### Web Interface Features
- **Visual distinction**: Direct chats and chatrooms are clearly separated in the UI
- **Last seen display**: Shows last seen timestamps only for direct chats
- **Clear messaging**: Indicates when last seen is not available for chatrooms
- **Auto-refresh**: Last seen timestamps update every 30 seconds for direct chats

## Testing

### Run the Test Suite
```bash
# Start the application
python run.py

# In another terminal, run the test
python test_last_seen_direct_chats.py
```

### Expected Test Results
1. ✅ Direct messages between users trigger last seen updates
2. ✅ Chatroom messages do NOT trigger last seen updates
3. ✅ Last seen timestamps are accurate for direct chats
4. ✅ No last seen data exists for chatroom interactions
5. ✅ Mark as read functionality works for direct chats only

## Usage Examples

### Scenario 1: Direct Chat
```bash
# Alice sends message to Bob
curl -X POST http://localhost:5000/send \
  -H "Content-Type: application/json" \
  -d '{"sender": "Alice", "receiver": "Bob", "message": "Hi!"}'

# Check Alice's last seen with Bob
curl http://localhost:5000/last-seen/Alice/Bob
# Returns: {"last_seen": "2024-01-15T14:30:00", ...}
```

### Scenario 2: Chatroom Message
```bash
# Alice sends message to chatroom
curl -X POST http://localhost:5000/chatroom/General%20Discussion/message \
  -H "Content-Type: application/json" \
  -d '{"sender": "Alice", "message": "Hello everyone!"}'

# Check Alice's last seen (unchanged from direct chats)
curl http://localhost:5000/last-seen/Alice
# Returns: Only direct chat last seen data, no chatroom data
```

## Key Differences Summary

| Feature | Direct Chats | Chatrooms |
|---------|-------------|-----------|
| Last Seen Tracking | ✅ Yes | ❌ No |
| Timestamp Updates | ✅ Automatic | ❌ Never |
| API Endpoints | ✅ Available | ❌ Not Available |
| Database Storage | ✅ `last_seen_direct_chats` | ❌ No storage |
| UI Display | ✅ Shows timestamps | ❌ "Not available" |
| Mark as Read | ✅ Supported | ❌ Not supported |

## Compliance with Requirements

✅ **"last seen for only direct chats not for chat room groups"**

This implementation fully meets the requirement by:
- Implementing last seen **only** for direct chats between two users
- **Explicitly excluding** chatroom/group messages from last seen tracking
- Providing clear API responses indicating when last seen is not available
- Using separate database tables and functions for direct vs. chatroom messages
- Clearly documenting the distinction in code and user interface