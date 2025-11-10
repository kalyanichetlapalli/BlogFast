"""
Performance/Load Tests for BlogFast Backend
Tests system performance under load using Locust
"""
from locust import HttpUser, task, between
import random


class BlogFastUser(HttpUser):
    """Simulates a user interacting with the BlogFast API"""
    
    wait_time = between(1, 3)
    
    def on_start(self):
        """Called when a user starts"""
        self.post_ids = []
    
    @task(3)
    def get_all_posts(self):
        """Get all posts (most common operation)"""
        with self.client.get("/api/posts", catch_response=True) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Got status code {response.status_code}")
    
    @task(2)
    def create_post(self):
        """Create a new post"""
        post_data = {
            "title": f"Load Test Post {random.randint(1, 10000)}",
            "content": "This is a performance test post created by Locust. " * 5,
            "author": f"LoadTester{random.randint(1, 100)}"
        }
        
        with self.client.post("/api/posts", json=post_data, catch_response=True) as response:
            if response.status_code == 200:
                try:
                    data = response.json()
                    if "id" in data:
                        self.post_ids.append(data["id"])
                    response.success()
                except:
                    response.failure("Invalid response format")
            else:
                response.failure(f"Got status code {response.status_code}")
    
    @task(2)
    def get_single_post(self):
        """Get a single post by ID"""
        if self.post_ids:
            post_id = random.choice(self.post_ids)
            with self.client.get(f"/api/posts/{post_id}", catch_response=True) as response:
                if response.status_code == 200:
                    response.success()
                elif response.status_code == 404:
                    response.success()
                else:
                    response.failure(f"Got status code {response.status_code}")
        else:
            with self.client.get("/api/posts/1", catch_response=True) as response:
                if response.status_code in [200, 404]:
                    response.success()
    
    @task(1)
    def update_post(self):
        """Update an existing post"""
        if self.post_ids:
            post_id = random.choice(self.post_ids)
            updated_data = {
                "title": f"Updated Post {post_id}",
                "content": "This post has been updated by the load test.",
                "author": "LoadTester"
            }
            
            with self.client.put(f"/api/posts/{post_id}", json=updated_data, catch_response=True) as response:
                if response.status_code == 200:
                    response.success()
                elif response.status_code == 404:
                    response.success()
                else:
                    response.failure(f"Got status code {response.status_code}")
    
    @task(1)
    def delete_post(self):
        """Delete a post"""
        if len(self.post_ids) > 10:
            post_id = self.post_ids.pop(0)
            with self.client.delete(f"/api/posts/{post_id}", catch_response=True) as response:
                if response.status_code == 200:
                    response.success()
                elif response.status_code == 404:
                    response.success()
                else:
                    response.failure(f"Got status code {response.status_code}")
    
    @task(1)
    def check_root(self):
        """Check the root endpoint"""
        with self.client.get("/", catch_response=True) as response:
            if response.status_code == 200:
                try:
                    data = response.json()
                    if "message" in data:
                        response.success()
                    else:
                        response.failure("Missing message field")
                except:
                    response.failure("Invalid JSON response")
            else:
                response.failure(f"Got status code {response.status_code}")
