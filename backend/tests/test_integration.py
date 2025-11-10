"""
Integration Tests for BlogFast Backend
Tests how different components work together
"""
import pytest
import sqlite3
import os
from pathlib import Path


class TestDatabaseIntegration:
    """Test database operations integration"""
    
    @pytest.fixture
    def test_db(self):
        """Create a test database"""
        db_path = "test_blog.db"
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                author TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
        yield conn
        conn.close()
        if os.path.exists(db_path):
            os.remove(db_path)
    
    def test_create_and_read_post(self, test_db):
        """Test creating and reading a post"""
        cursor = test_db.cursor()
        
        cursor.execute(
            "INSERT INTO posts (title, content, author) VALUES (?, ?, ?)",
            ("Integration Test", "This is a test post", "Test Author")
        )
        test_db.commit()
        post_id = cursor.lastrowid
        
        cursor.execute("SELECT * FROM posts WHERE id = ?", (post_id,))
        post = cursor.fetchone()
        
        assert post is not None
        assert post[1] == "Integration Test"
        assert post[2] == "This is a test post"
        assert post[3] == "Test Author"
    
    def test_update_post(self, test_db):
        """Test updating a post"""
        cursor = test_db.cursor()
        
        cursor.execute(
            "INSERT INTO posts (title, content, author) VALUES (?, ?, ?)",
            ("Original Title", "Original Content", "Author")
        )
        test_db.commit()
        post_id = cursor.lastrowid
        
        cursor.execute(
            "UPDATE posts SET title = ?, content = ? WHERE id = ?",
            ("Updated Title", "Updated Content", post_id)
        )
        test_db.commit()
        
        cursor.execute("SELECT * FROM posts WHERE id = ?", (post_id,))
        post = cursor.fetchone()
        
        assert post[1] == "Updated Title"
        assert post[2] == "Updated Content"
    
    def test_delete_post(self, test_db):
        """Test deleting a post"""
        cursor = test_db.cursor()
        
        cursor.execute(
            "INSERT INTO posts (title, content, author) VALUES (?, ?, ?)",
            ("To Delete", "This will be deleted", "Author")
        )
        test_db.commit()
        post_id = cursor.lastrowid
        
        cursor.execute("DELETE FROM posts WHERE id = ?", (post_id,))
        test_db.commit()
        
        cursor.execute("SELECT * FROM posts WHERE id = ?", (post_id,))
        post = cursor.fetchone()
        
        assert post is None
    
    def test_list_all_posts(self, test_db):
        """Test listing all posts"""
        cursor = test_db.cursor()
        
        cursor.execute("INSERT INTO posts (title, content, author) VALUES (?, ?, ?)",
                      ("Post 1", "Content 1", "Author 1"))
        cursor.execute("INSERT INTO posts (title, content, author) VALUES (?, ?, ?)",
                      ("Post 2", "Content 2", "Author 2"))
        cursor.execute("INSERT INTO posts (title, content, author) VALUES (?, ?, ?)",
                      ("Post 3", "Content 3", "Author 3"))
        test_db.commit()
        
        cursor.execute("SELECT * FROM posts ORDER BY id DESC")
        posts = cursor.fetchall()
        
        assert len(posts) == 3
        assert posts[0][0] == 3
        assert posts[1][0] == 2
        assert posts[2][0] == 1
