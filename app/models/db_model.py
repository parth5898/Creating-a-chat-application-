#!/usr/bin/env python3
"""
Database model for chat application
Handles messages, chatrooms, and last seen functionality for direct chats only
"""
import mysql.connector
from datetime import datetime
from config import MYSQL_CONFIG

def get_db_connection():
    """Get database connection"""
    return mysql.connector.connect(**MYSQL_CONFIG)

def create_tables_if_not_exist():
    """Create all necessary tables if they don't exist"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        # Create chatrooms table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chatrooms (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255) NOT NULL UNIQUE,
                description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Create chatroom_messages table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chatroom_messages (
                id INT AUTO_INCREMENT PRIMARY KEY,
                chatroom_name VARCHAR(255) NOT NULL,
                sender VARCHAR(255) NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (chatroom_name) REFERENCES chatrooms(name)
            )
        """)
        
        # Create user_sessions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_sessions (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(255) NOT NULL,
                session_token VARCHAR(255) NOT NULL UNIQUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                expires_at TIMESTAMP NOT NULL
            )
        """)
        
        # Create last_seen table - ONLY for direct chats, not chatrooms
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS last_seen_direct_chats (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(255) NOT NULL,
                chat_partner VARCHAR(255) NOT NULL,
                last_seen_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE KEY unique_chat_pair (username, chat_partner),
                INDEX idx_username (username),
                INDEX idx_chat_partner (chat_partner)
            )
        """)
        
        # Insert default chatrooms
        default_chatrooms = [
            ('General Discussion', 'General chat room for all topics'),
            ('Data Science Daily DSM', 'Daily discussions about data science'),
            ('Tech News', 'Latest technology news and updates'),
            ('Random', 'Random conversations and fun topics')
        ]
        
        for name, description in default_chatrooms:
            cursor.execute("""
                INSERT IGNORE INTO chatrooms (name, description) 
                VALUES (%s, %s)
            """, (name, description))
        
        conn.commit()
        print("✅ All tables created successfully!")
        
    except Exception as e:
        print(f"❌ Error creating tables: {e}")
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()

def insert_message(sender, receiver, message):
    """Insert a direct message between two users"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            INSERT INTO messages (sender, receiver, message, created_at) 
            VALUES (%s, %s, %s, %s)
        """, (sender, receiver, message, datetime.now()))
        conn.commit()
        
        # Update last seen for direct chat - only for the sender
        update_last_seen_direct_chat(sender, receiver)
        
        print(f"✅ Message inserted: {sender} -> {receiver}")
        
    except Exception as e:
        print(f"❌ Error inserting message: {e}")
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()

def insert_chatroom_message(chatroom_name, sender, message):
    """Insert a message into a chatroom - NO last seen tracking for chatrooms"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            INSERT INTO chatroom_messages (chatroom_name, sender, message, created_at) 
            VALUES (%s, %s, %s, %s)
        """, (chatroom_name, sender, message, datetime.now()))
        conn.commit()
        
        print(f"✅ Chatroom message inserted: {sender} in {chatroom_name}")
        
    except Exception as e:
        print(f"❌ Error inserting chatroom message: {e}")
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()

def update_last_seen_direct_chat(username, chat_partner):
    """Update last seen timestamp for a direct chat conversation ONLY"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        # Use INSERT ... ON DUPLICATE KEY UPDATE to handle both insert and update
        cursor.execute("""
            INSERT INTO last_seen_direct_chats (username, chat_partner, last_seen_at)
            VALUES (%s, %s, %s)
            ON DUPLICATE KEY UPDATE last_seen_at = %s
        """, (username, chat_partner, datetime.now(), datetime.now()))
        
        conn.commit()
        print(f"✅ Last seen updated for direct chat: {username} with {chat_partner}")
        
    except Exception as e:
        print(f"❌ Error updating last seen for direct chat: {e}")
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()

def get_last_seen_direct_chat(username, chat_partner):
    """Get last seen timestamp for a specific direct chat conversation"""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        cursor.execute("""
            SELECT last_seen_at 
            FROM last_seen_direct_chats 
            WHERE username = %s AND chat_partner = %s
        """, (username, chat_partner))
        
        result = cursor.fetchone()
        return result['last_seen_at'] if result else None
        
    except Exception as e:
        print(f"❌ Error getting last seen for direct chat: {e}")
        return None
    finally:
        cursor.close()
        conn.close()

def get_all_direct_chat_last_seen(username):
    """Get all last seen timestamps for a user's direct chats"""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        cursor.execute("""
            SELECT chat_partner, last_seen_at 
            FROM last_seen_direct_chats 
            WHERE username = %s
            ORDER BY last_seen_at DESC
        """, (username,))
        
        return cursor.fetchall()
        
    except Exception as e:
        print(f"❌ Error getting all direct chat last seen: {e}")
        return []
    finally:
        cursor.close()
        conn.close()

def get_direct_chat_messages(user1, user2, limit=50):
    """Get messages between two users in a direct chat"""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        cursor.execute("""
            SELECT sender, receiver, message, created_at 
            FROM messages 
            WHERE (sender = %s AND receiver = %s) OR (sender = %s AND receiver = %s)
            ORDER BY created_at DESC
            LIMIT %s
        """, (user1, user2, user2, user1, limit))
        
        messages = cursor.fetchall()
        return list(reversed(messages))  # Return in chronological order
        
    except Exception as e:
        print(f"❌ Error getting direct chat messages: {e}")
        return []
    finally:
        cursor.close()
        conn.close()

def get_chatroom_messages(chatroom_name, limit=50):
    """Get messages from a chatroom - NO last seen functionality for chatrooms"""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    try:
        cursor.execute("""
            SELECT sender, message, created_at 
            FROM chatroom_messages 
            WHERE chatroom_name = %s
            ORDER BY created_at DESC
            LIMIT %s
        """, (chatroom_name, limit))
        
        messages = cursor.fetchall()
        return list(reversed(messages))  # Return in chronological order
        
    except Exception as e:
        print(f"❌ Error getting chatroom messages: {e}")
        return []
    finally:
        cursor.close()
        conn.close()

def mark_direct_chat_as_read(username, chat_partner):
    """Mark a direct chat as read by updating last seen timestamp"""
    return update_last_seen_direct_chat(username, chat_partner)