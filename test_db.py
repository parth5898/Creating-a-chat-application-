#!/usr/bin/env python3
"""
Database connection test script
"""
import mysql.connector
from config import MYSQL_CONFIG
from app.models.db_model import create_tables_if_not_exist

def test_db_connection():
    """Test database connection and create table if needed"""
    try:
        print("Testing database connection...")
        conn = mysql.connector.connect(**MYSQL_CONFIG)
        cursor = conn.cursor()
        
        # Drop and recreate entire database for fresh start
        print("Cleaning entire database...")
        cursor.execute("DROP DATABASE IF EXISTS chat_db")
        print("✅ Old database dropped!")
        
        print("Creating fresh database...")
        cursor.execute("CREATE DATABASE chat_db")
        print("✅ Fresh database created!")
        
        # Close current connection and reconnect to new database
        conn.close()
        conn = mysql.connector.connect(**MYSQL_CONFIG)
        cursor = conn.cursor()
        
        print("Creating fresh messages table...")
        cursor.execute("""
            CREATE TABLE messages (
                id INT AUTO_INCREMENT PRIMARY KEY,
                sender VARCHAR(255) NOT NULL,
                receiver VARCHAR(255) NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
        print("✅ Fresh messages table created successfully!")
        
        # Create all other tables including chatroom tables
        print("Creating additional tables (chatrooms, user_sessions, etc.)...")
        create_tables_if_not_exist()
        print("✅ All tables created successfully!")
        
        # Add sample users with messages including conversations with any user
        sample_messages = [
            # Alice and Bob conversations
            ('Alice', 'Bob', 'Hello Bob! How are you doing today?'),
            ('Bob', 'Alice', 'Hi Alice! I\'m doing great, thanks for asking!'),
            ('Alice', 'Bob', 'That\'s wonderful! Are you free for lunch tomorrow?'),
            ('Bob', 'Alice', 'Sure! I\'d love to grab lunch. What time works for you?'),
            ('Alice', 'Bob', 'How about 12:30 PM at the downtown cafe?'),
            ('Bob', 'Alice', 'Perfect! I\'ll see you there at 12:30.'),
            
            # Bob and Charlie conversations
            ('Bob', 'Charlie', 'Hey Charlie! Nice to meet you!'),
            ('Charlie', 'Bob', 'Hi Bob! Great to meet you too!'),
            ('Bob', 'Charlie', 'How long have you been working here?'),
            ('Charlie', 'Bob', 'About 2 years now. How about you?'),
            ('Bob', 'Charlie', 'Just started last month. Still learning the ropes!'),
            ('Charlie', 'Bob', 'Don\'t worry, you\'ll get the hang of it quickly!'),
            
            # Charlie and Alice conversations
            ('Charlie', 'Alice', 'Hi Alice! Thanks for the introduction to Bob!'),
            ('Alice', 'Charlie', 'You\'re welcome! I thought you two would get along well.'),
            ('Charlie', 'Alice', 'We definitely do! He seems like a great guy.'),
            ('Alice', 'Charlie', 'I\'m glad! We should all grab coffee sometime.'),
            ('Charlie', 'Alice', 'That sounds like a great idea! When are you free?'),
            ('Alice', 'Charlie', 'How about Friday afternoon? Around 3 PM?'),
            
            # Conversations with any user (test, john, mary, etc.)
            ('test', 'Alice', 'Hi Alice! How are you doing today?'),
            ('Alice', 'test', 'Hello! I\'m doing great, thanks for asking!'),
            ('test', 'Alice', 'That\'s wonderful! Are you free for coffee later?'),
            ('Alice', 'test', 'Sure! I\'d love to grab coffee. What time works for you?'),
            ('test', 'Alice', 'How about 3 PM at the local cafe?'),
            ('Alice', 'test', 'Perfect! I\'ll see you there at 3 PM.'),
            
            ('test', 'Bob', 'Hey Bob! Nice to meet you!'),
            ('Bob', 'test', 'Hi! Great to meet you too!'),
            ('test', 'Bob', 'How long have you been working here?'),
            ('Bob', 'test', 'About 1 year now. How about you?'),
            ('test', 'Bob', 'Just started last week. Still learning the ropes!'),
            ('Bob', 'test', 'Don\'t worry, you\'ll get the hang of it quickly!'),
            
            ('test', 'Charlie', 'Hi Charlie! Thanks for the warm welcome!'),
            ('Charlie', 'test', 'You\'re welcome! We\'re glad to have you here.'),
            ('test', 'Charlie', 'I\'m excited to be part of the team!'),
            ('Charlie', 'test', 'We\'re excited to have you! Looking forward to working together.'),
            ('test', 'Charlie', 'Me too! This is going to be great.'),
            ('Charlie', 'test', 'Absolutely! We\'ll make a great team!')
        ]
        
        for sender, receiver, message in sample_messages:
            cursor.execute("INSERT INTO messages (sender, receiver, message) VALUES (%s, %s, %s)", 
                          (sender, receiver, message))
        
        conn.commit()
        print("✅ Added 4 users (Alice, Bob, Charlie, test) with conversations for any username!")
        
        # Test reading messages
        cursor.execute("SELECT COUNT(*) FROM messages")
        count = cursor.fetchone()[0]
        print(f"✅ Database read test successful! Total messages: {count}")
        
        # Show the users we created
        cursor.execute("SELECT DISTINCT sender FROM messages UNION SELECT DISTINCT receiver FROM messages")
        users = [row[0] for row in cursor.fetchall()]
        print(f"✅ Available users: {', '.join(users)}")
        
        # Test chatroom functionality
        print("\n🧪 Testing chatroom functionality...")
        cursor.execute("SELECT COUNT(*) FROM chatroom_messages")
        chatroom_count = cursor.fetchone()[0]
        print(f"✅ Chatroom messages: {chatroom_count}")
        
        cursor.execute("SELECT name FROM chatrooms")
        chatrooms = [row[0] for row in cursor.fetchall()]
        print(f"✅ Available chatrooms: {', '.join(chatrooms)}")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Database test failed: {e}")
        return False

if __name__ == "__main__":
    print("🔍 Testing database connectivity...")
    print(f"MySQL config: {MYSQL_CONFIG}")
    
    if test_db_connection():
        print("🎉 Database tests passed!")
    else:
        print("❌ Database tests failed!") 