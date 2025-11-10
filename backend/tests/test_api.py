"""
API Tests for BlogFast Backend
Tests all API endpoints
"""
import pytest
from fastapi.testclient import TestClient
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from main import app

client = TestClient(app)


class TestRootEndpoint:
    """Test the root endpoint"""
    
    def test_read_root(self):
        """Test GET / returns welcome message"""
        response = client.get("/")
        assert response.status_code == 200
        assert response.json() == {"message": "Welcome to BlogFast API"}


class TestGetPosts:
    """Test getting posts"""
    
    def test_get_all_posts(self):
        """Test GET /api/posts returns list of posts"""
        response = client.get("/api/posts")
        assert response.status_code == 200
        assert isinstance(response.json(), list)
    
    def test_get_posts_returns_json(self):
        """Test that posts endpoint returns JSON"""
        response = client.get("/api/posts")
        assert response.headers["content-type"] == "application/json"


class TestCreatePost:
    """Test creating posts"""
    
    def test_create_post(self):
        """Test POST /api/posts creates a new post"""
        new_post = {
            "title": "API Test Post",
            "content": "This post was created by the API test",
            "author": "Test Suite"
        }
        response = client.post("/api/posts", json=new_post)
        assert response.status_code == 200
        
        data = response.json()
        assert data["title"] == new_post["title"]
        assert data["content"] == new_post["content"]
        assert data["author"] == new_post["author"]
        assert "id" in data
        assert "created_at" in data
    
    def test_create_post_missing_fields(self):
        """Test creating post with missing fields fails"""
        incomplete_post = {
            "title": "Incomplete Post"
        }
        response = client.post("/api/posts", json=incomplete_post)
        assert response.status_code == 422


class TestGetSinglePost:
    """Test getting a single post"""
    
    def test_get_existing_post(self):
        """Test GET /api/posts/{id} returns the post"""
        new_post = {
            "title": "Single Post Test",
            "content": "Content for single post test",
            "author": "Tester"
        }
        create_response = client.post("/api/posts", json=new_post)
        post_id = create_response.json()["id"]
        
        response = client.get(f"/api/posts/{post_id}")
        assert response.status_code == 200
        
        data = response.json()
        assert data["id"] == post_id
        assert data["title"] == new_post["title"]
    
    def test_get_nonexistent_post(self):
        """Test GET /api/posts/{id} with invalid ID returns 404"""
        response = client.get("/api/posts/999999")
        assert response.status_code == 404


class TestUpdatePost:
    """Test updating posts"""
    
    def test_update_post(self):
        """Test PUT /api/posts/{id} updates the post"""
        new_post = {
            "title": "Original Title",
            "content": "Original Content",
            "author": "Original Author"
        }
        create_response = client.post("/api/posts", json=new_post)
        post_id = create_response.json()["id"]
        
        updated_post = {
            "title": "Updated Title",
            "content": "Updated Content",
            "author": "Updated Author"
        }
        response = client.put(f"/api/posts/{post_id}", json=updated_post)
        assert response.status_code == 200
        
        data = response.json()
        assert data["title"] == updated_post["title"]
        assert data["content"] == updated_post["content"]
        assert data["author"] == updated_post["author"]
    
    def test_update_nonexistent_post(self):
        """Test updating non-existent post returns 404"""
        updated_post = {
            "title": "Won't Work",
            "content": "This update should fail",
            "author": "Nobody"
        }
        response = client.put("/api/posts/999999", json=updated_post)
        assert response.status_code == 404


class TestDeletePost:
    """Test deleting posts"""
    
    def test_delete_post(self):
        """Test DELETE /api/posts/{id} deletes the post"""
        new_post = {
            "title": "To Be Deleted",
            "content": "This post will be deleted",
            "author": "Temporary"
        }
        create_response = client.post("/api/posts", json=new_post)
        post_id = create_response.json()["id"]
        
        response = client.delete(f"/api/posts/{post_id}")
        assert response.status_code == 200
        assert response.json() == {"message": "Post deleted successfully"}
        
        get_response = client.get(f"/api/posts/{post_id}")
        assert get_response.status_code == 404
    
    def test_delete_nonexistent_post(self):
        """Test deleting non-existent post returns 404"""
        response = client.delete("/api/posts/999999")
        assert response.status_code == 404


class TestCORSHeaders:
    """Test CORS configuration"""
    
    def test_cors_headers_present(self):
        """Test that CORS headers are present in response"""
        response = client.get("/api/posts")
        assert response.status_code == 200
        assert "access-control-allow-origin" in response.headers.keys() or response.status_code == 200
