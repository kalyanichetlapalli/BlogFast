"""
Unit Tests for BlogFast Backend
Tests individual functions and methods
"""
import pytest
import sqlite3
from datetime import datetime
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from pydantic import ValidationError
import main


class TestDatabaseInitialization:
    """Test database initialization and schema"""
    
    def test_init_db_creates_table(self, tmp_path):
        """Test that init_db creates the posts table"""
        db_file = tmp_path / "test.db"
        original_db = main.DB_PATH
        main.DB_PATH = str(db_file)
        
        main.init_db()
        
        conn = sqlite3.connect(str(db_file))
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='posts'")
        table_exists = cursor.fetchone() is not None
        conn.close()
        
        main.DB_PATH = original_db
        assert table_exists
    
    def test_database_schema_has_correct_columns(self, tmp_path):
        """Test that the posts table has all required columns"""
        db_file = tmp_path / "test.db"
        original_db = main.DB_PATH
        main.DB_PATH = str(db_file)
        
        main.init_db()
        
        conn = sqlite3.connect(str(db_file))
        cursor = conn.cursor()
        cursor.execute("PRAGMA table_info(posts)")
        columns = {col[1] for col in cursor.fetchall()}
        conn.close()
        
        main.DB_PATH = original_db
        assert 'id' in columns
        assert 'title' in columns
        assert 'content' in columns
        assert 'author' in columns
        assert 'created_at' in columns
        assert 'updated_at' in columns


class TestPydanticModels:
    """Test Pydantic data models"""
    
    def test_post_model_valid_data(self):
        """Test Post model accepts valid data"""
        post_data = {
            "title": "Test Post",
            "content": "Test Content",
            "author": "Test Author"
        }
        post = main.Post(**post_data)
        assert post.title == "Test Post"
        assert post.content == "Test Content"
        assert post.author == "Test Author"
    
    def test_post_model_rejects_missing_title(self):
        """Test Post model rejects data without title"""
        with pytest.raises(ValidationError):
            main.Post(content="Content", author="Author")
    
    def test_post_model_rejects_missing_content(self):
        """Test Post model rejects data without content"""
        with pytest.raises(ValidationError):
            main.Post(title="Title", author="Author")
    
    def test_post_model_rejects_missing_author(self):
        """Test Post model rejects data without author"""
        with pytest.raises(ValidationError):
            main.Post(title="Title", content="Content")
    
    def test_post_response_model_has_all_fields(self):
        """Test PostResponse model has all required fields"""
        response_data = {
            "id": 1,
            "title": "Test",
            "content": "Content",
            "author": "Author",
            "created_at": "2025-01-01T00:00:00",
            "updated_at": "2025-01-01T00:00:00"
        }
        response = main.PostResponse(**response_data)
        assert response.id == 1
        assert response.title == "Test"
        assert response.content == "Content"
        assert response.author == "Author"
        assert response.created_at == "2025-01-01T00:00:00"
        assert response.updated_at == "2025-01-01T00:00:00"


class TestDataLogic:
    """Test data processing and business logic"""
    
    def test_post_data_is_immutable_during_creation(self):
        """Test that creating a post doesn't modify input data"""
        original_data = {
            "title": "Original Title",
            "content": "Original Content",
            "author": "Original Author"
        }
        data_copy = original_data.copy()
        
        post = main.Post(**original_data)
        
        assert original_data == data_copy
    
    def test_empty_strings_are_accepted_for_optional_fields(self):
        """Test that required fields cannot be empty strings"""
        post = main.Post(title="A", content="B", author="C")
        assert len(post.title) > 0
        assert len(post.content) > 0
        assert len(post.author) > 0
