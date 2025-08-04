#!/usr/bin/env python3
"""
Flask application factory for chat application
Includes last seen functionality for direct chats only (not chatrooms)
"""
from flask import Flask, request, jsonify, render_template_string
from flask_socketio import SocketIO, emit
import json
from datetime import datetime
from app.models.db_model import (
    create_tables_if_not_exist, 
    insert_message, 
    insert_chatroom_message,
    get_direct_chat_messages,
    get_chatroom_messages,
    update_last_seen_direct_chat,
    get_last_seen_direct_chat,
    get_all_direct_chat_last_seen,
    mark_direct_chat_as_read
)

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'your-secret-key-here'
    
    # Initialize SocketIO
    socketio = SocketIO(app, cors_allowed_origins="*")
    
    # Initialize database tables
    create_tables_if_not_exist()
    
    @app.route('/')
    def index():
        """Main chat interface"""
        return render_template_string("""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Chat Application</title>
            <script src="https://cdnjs.cloudflare.com/ajax/libs/socket.io/4.0.0/socket.io.js"></script>
            <style>
                body { font-family: Arial, sans-serif; margin: 20px; }
                .container { max-width: 1200px; margin: 0 auto; }
                .chat-area { display: flex; gap: 20px; }
                .sidebar { width: 300px; border: 1px solid #ccc; padding: 10px; }
                .main-chat { flex: 1; border: 1px solid #ccc; padding: 10px; }
                .messages { height: 400px; overflow-y: auto; border: 1px solid #eee; padding: 10px; margin-bottom: 10px; }
                .message { margin-bottom: 10px; }
                .last-seen { color: #666; font-size: 12px; font-style: italic; }
                .direct-chat { background-color: #f0f8ff; }
                .chatroom { background-color: #f8f8f8; }
                button { padding: 5px 10px; margin: 2px; cursor: pointer; }
                input, textarea { width: 100%; padding: 5px; margin: 5px 0; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Chat Application</h1>
                <p><strong>Last Seen Feature:</strong> Available for direct chats only (not for chatroom groups)</p>
                
                <div class="chat-area">
                    <div class="sidebar">
                        <h3>Direct Chats</h3>
                        <div id="direct-chats">
                            <button onclick="loadDirectChat('Alice')" class="direct-chat">Chat with Alice</button>
                            <button onclick="loadDirectChat('Bob')" class="direct-chat">Chat with Bob</button>
                            <button onclick="loadDirectChat('Charlie')" class="direct-chat">Chat with Charlie</button>
                            <button onclick="loadDirectChat('test')" class="direct-chat">Chat with test</button>
                        </div>
                        
                        <h3>Chatrooms (No Last Seen)</h3>
                        <div id="chatrooms">
                            <button onclick="loadChatroom('General Discussion')" class="chatroom">General Discussion</button>
                            <button onclick="loadChatroom('Data Science Daily DSM')" class="chatroom">Data Science Daily DSM</button>
                            <button onclick="loadChatroom('Tech News')" class="chatroom">Tech News</button>
                            <button onclick="loadChatroom('Random')" class="chatroom">Random</button>
                        </div>
                    </div>
                    
                    <div class="main-chat">
                        <div id="chat-header">
                            <h3 id="chat-title">Select a chat</h3>
                            <div id="last-seen-info" class="last-seen"></div>
                        </div>
                        <div id="messages" class="messages"></div>
                        <div id="message-input-area">
                            <input type="text" id="username" placeholder="Your username" value="user1">
                            <textarea id="message-input" placeholder="Type your message..." rows="3"></textarea>
                            <button onclick="sendMessage()">Send Message</button>
                        </div>
                    </div>
                </div>
            </div>
            
            <script>
                let currentChat = null;
                let currentChatType = null; // 'direct' or 'chatroom'
                let socket = io();
                
                function loadDirectChat(partner) {
                    currentChat = partner;
                    currentChatType = 'direct';
                    document.getElementById('chat-title').textContent = `Direct Chat with ${partner}`;
                    
                    // Load messages
                    fetch(`/direct-chat/${getCurrentUser()}/${partner}`)
                        .then(response => response.json())
                        .then(data => {
                            displayMessages(data.messages);
                            displayLastSeen(data.last_seen);
                        });
                    
                    // Mark as read
                    markDirectChatAsRead(partner);
                }
                
                function loadChatroom(roomName) {
                    currentChat = roomName;
                    currentChatType = 'chatroom';
                    document.getElementById('chat-title').textContent = `Chatroom: ${roomName}`;
                    document.getElementById('last-seen-info').textContent = 'Last seen not available for chatrooms';
                    
                    // Load chatroom messages
                    fetch(`/chatroom/${roomName}`)
                        .then(response => response.json())
                        .then(data => {
                            displayMessages(data.messages);
                        });
                }
                
                function displayMessages(messages) {
                    const messagesDiv = document.getElementById('messages');
                    messagesDiv.innerHTML = '';
                    
                    messages.forEach(msg => {
                        const messageDiv = document.createElement('div');
                        messageDiv.className = 'message';
                        messageDiv.innerHTML = `<strong>${msg.sender}:</strong> ${msg.message} <small>(${new Date(msg.created_at).toLocaleString()})</small>`;
                        messagesDiv.appendChild(messageDiv);
                    });
                    
                    messagesDiv.scrollTop = messagesDiv.scrollHeight;
                }
                
                function displayLastSeen(lastSeen) {
                    const lastSeenDiv = document.getElementById('last-seen-info');
                    if (lastSeen && currentChatType === 'direct') {
                        lastSeenDiv.textContent = `Last seen: ${new Date(lastSeen).toLocaleString()}`;
                    } else if (currentChatType === 'direct') {
                        lastSeenDiv.textContent = 'Last seen: Never';
                    } else {
                        lastSeenDiv.textContent = '';
                    }
                }
                
                function sendMessage() {
                    const username = getCurrentUser();
                    const message = document.getElementById('message-input').value;
                    
                    if (!message.trim() || !currentChat) return;
                    
                    if (currentChatType === 'direct') {
                        // Send direct message
                        fetch('/send', {
                            method: 'POST',
                            headers: {'Content-Type': 'application/json'},
                            body: JSON.stringify({
                                sender: username,
                                receiver: currentChat,
                                message: message
                            })
                        }).then(() => {
                            document.getElementById('message-input').value = '';
                            loadDirectChat(currentChat); // Reload to show new message
                        });
                    } else {
                        // Send chatroom message
                        fetch(`/chatroom/${currentChat}/message`, {
                            method: 'POST',
                            headers: {'Content-Type': 'application/json'},
                            body: JSON.stringify({
                                sender: username,
                                message: message
                            })
                        }).then(() => {
                            document.getElementById('message-input').value = '';
                            loadChatroom(currentChat); // Reload to show new message
                        });
                    }
                }
                
                function markDirectChatAsRead(partner) {
                    if (currentChatType !== 'direct') return;
                    
                    fetch('/mark-read', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({
                            username: getCurrentUser(),
                            chat_partner: partner
                        })
                    });
                }
                
                function getCurrentUser() {
                    return document.getElementById('username').value || 'user1';
                }
                
                // Auto-refresh direct chat last seen every 30 seconds
                setInterval(() => {
                    if (currentChatType === 'direct' && currentChat) {
                        fetch(`/last-seen/${getCurrentUser()}/${currentChat}`)
                            .then(response => response.json())
                            .then(data => {
                                displayLastSeen(data.last_seen);
                            });
                    }
                }, 30000);
            </script>
        </body>
        </html>
        """)
    
    @app.route('/health')
    def health():
        """Health check endpoint"""
        return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})
    
    @app.route('/send', methods=['POST'])
    def send_message():
        """Send a direct message between two users"""
        data = request.get_json()
        sender = data.get('sender')
        receiver = data.get('receiver')
        message = data.get('message')
        
        if not all([sender, receiver, message]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        try:
            insert_message(sender, receiver, message)
            return jsonify({'success': True, 'message': 'Message sent successfully'})
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/direct-chat/<user1>/<user2>')
    def get_direct_chat(user1, user2):
        """Get direct chat messages and last seen info"""
        try:
            messages = get_direct_chat_messages(user1, user2)
            last_seen = get_last_seen_direct_chat(user1, user2)
            
            return jsonify({
                'messages': messages,
                'last_seen': last_seen.isoformat() if last_seen else None,
                'chat_type': 'direct'
            })
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/chatroom/<chatroom_name>')
    def get_chatroom(chatroom_name):
        """Get chatroom messages - NO last seen for chatrooms"""
        try:
            messages = get_chatroom_messages(chatroom_name)
            
            return jsonify({
                'messages': messages,
                'chat_type': 'chatroom',
                'note': 'Last seen not available for chatrooms'
            })
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/chatroom/<chatroom_name>/message', methods=['POST'])
    def send_chatroom_message(chatroom_name):
        """Send a message to a chatroom - NO last seen tracking"""
        data = request.get_json()
        sender = data.get('sender')
        message = data.get('message')
        
        if not all([sender, message]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        try:
            insert_chatroom_message(chatroom_name, sender, message)
            return jsonify({'success': True, 'message': 'Chatroom message sent successfully'})
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/last-seen/<username>/<chat_partner>')
    def get_last_seen(username, chat_partner):
        """Get last seen timestamp for a specific direct chat"""
        try:
            last_seen = get_last_seen_direct_chat(username, chat_partner)
            return jsonify({
                'last_seen': last_seen.isoformat() if last_seen else None,
                'username': username,
                'chat_partner': chat_partner
            })
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/last-seen/<username>')
    def get_all_last_seen(username):
        """Get all last seen timestamps for a user's direct chats"""
        try:
            last_seen_data = get_all_direct_chat_last_seen(username)
            # Convert datetime objects to ISO strings
            for item in last_seen_data:
                if item['last_seen_at']:
                    item['last_seen_at'] = item['last_seen_at'].isoformat()
            
            return jsonify({
                'username': username,
                'direct_chats_last_seen': last_seen_data
            })
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/mark-read', methods=['POST'])
    def mark_read():
        """Mark a direct chat as read"""
        data = request.get_json()
        username = data.get('username')
        chat_partner = data.get('chat_partner')
        
        if not all([username, chat_partner]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        try:
            mark_direct_chat_as_read(username, chat_partner)
            return jsonify({'success': True, 'message': 'Direct chat marked as read'})
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/messages')
    def get_all_messages():
        """Get all direct messages (for testing purposes)"""
        try:
            from app.models.db_model import get_db_connection
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)
            
            cursor.execute("""
                SELECT sender, receiver, message, created_at 
                FROM messages 
                ORDER BY created_at DESC 
                LIMIT 100
            """)
            
            messages = cursor.fetchall()
            # Convert datetime objects to ISO strings
            for msg in messages:
                if msg['created_at']:
                    msg['created_at'] = msg['created_at'].isoformat()
            
            cursor.close()
            conn.close()
            
            return jsonify({'messages': messages})
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    return app, socketio