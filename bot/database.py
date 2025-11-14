import sqlite3
import os
from datetime import datetime
from typing import Optional, List, Dict
import logging

logger = logging.getLogger(__name__)


class Database:
    def __init__(self, db_path: str = "db.sqlite3"):
        self.db_path = db_path
        self.init_database()

    def init_database(self):
        """Initialize database and create tables if they don't exist"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Create requests history table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS request_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    username TEXT,
                    first_name TEXT,
                    command TEXT,
                    city TEXT,
                    response TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create users table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    telegram_id INTEGER UNIQUE NOT NULL,
                    username TEXT,
                    first_name TEXT,
                    last_name TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_activity TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            conn.commit()
            conn.close()
            logger.info("Database initialized successfully")
        except Exception as e:
            logger.error(f"Error initializing database: {e}")
            raise

    def add_user(self, telegram_id: int, username: Optional[str] = None, 
                 first_name: Optional[str] = None, last_name: Optional[str] = None):
        """Add or update user information"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT OR REPLACE INTO users (telegram_id, username, first_name, last_name, last_activity)
                VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)
            """, (telegram_id, username, first_name, last_name))
            
            conn.commit()
            conn.close()
            logger.debug(f"User {telegram_id} added/updated")
        except Exception as e:
            logger.error(f"Error adding user: {e}")

    def save_request(self, user_id: int, username: Optional[str], first_name: Optional[str],
                     command: str, city: Optional[str] = None, response: Optional[str] = None):
        """Save request to history"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT INTO request_history (user_id, username, first_name, command, city, response)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (user_id, username, first_name, command, city, response))
            
            conn.commit()
            conn.close()
            logger.debug(f"Request saved for user {user_id}")
        except Exception as e:
            logger.error(f"Error saving request: {e}")

    def get_user_history(self, user_id: int, limit: int = 10) -> List[Dict]:
        """Get user's request history"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT * FROM request_history
                WHERE user_id = ?
                ORDER BY created_at DESC
                LIMIT ?
            """, (user_id, limit))
            
            rows = cursor.fetchall()
            conn.close()
            
            return [dict(row) for row in rows]
        except Exception as e:
            logger.error(f"Error getting user history: {e}")
            return []

    def get_all_users(self) -> List[Dict]:
        """Get all users"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute("SELECT * FROM users ORDER BY last_activity DESC")
            rows = cursor.fetchall()
            conn.close()
            
            return [dict(row) for row in rows]
        except Exception as e:
            logger.error(f"Error getting all users: {e}")
            return []

    def get_statistics(self) -> Dict:
        """Get bot statistics"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Total users
            cursor.execute("SELECT COUNT(*) FROM users")
            total_users = cursor.fetchone()[0]
            
            # Total requests
            cursor.execute("SELECT COUNT(*) FROM request_history")
            total_requests = cursor.fetchone()[0]
            
            # Requests today
            cursor.execute("""
                SELECT COUNT(*) FROM request_history
                WHERE DATE(created_at) = DATE('now')
            """)
            requests_today = cursor.fetchone()[0]
            
            conn.close()
            
            return {
                "total_users": total_users,
                "total_requests": total_requests,
                "requests_today": requests_today
            }
        except Exception as e:
            logger.error(f"Error getting statistics: {e}")
            return {"total_users": 0, "total_requests": 0, "requests_today": 0}

