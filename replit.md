# BlogFast

A modern blog application built with FastAPI and React.

## Overview

BlogFast is a full-stack blogging platform that allows users to create, read, update, and delete blog posts. The application features a clean, modern interface with a responsive design.

## Recent Changes

**November 10, 2025**
- Initial project setup
- Created FastAPI backend with SQLite database
- Built React frontend with Vite
- Configured for Replit deployment
- Set up full CRUD operations for blog posts

## Tech Stack

### Backend
- **FastAPI**: Modern, fast web framework for building APIs
- **SQLite**: Lightweight database for storing blog posts
- **Uvicorn**: ASGI server
- **Port**: 8000 (localhost)

### Frontend
- **React**: UI library for building the interface
- **Vite**: Fast build tool and dev server
- **Port**: 5000 (0.0.0.0 for Replit proxy compatibility)

## Project Structure

```
BlogFast/
├── backend/
│   ├── main.py           # FastAPI application and database logic
│   └── requirements.txt  # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── App.jsx      # Main React component
│   │   └── App.css      # Application styles
│   ├── vite.config.js   # Vite configuration
│   └── package.json     # Node dependencies
├── start.sh             # Script to start both servers
└── blog.db              # SQLite database (auto-created)
```

## Features

- Create new blog posts with title, author, and content
- View all posts in a sidebar list
- Read full post content
- Edit existing posts
- Delete posts with confirmation
- Responsive design for mobile and desktop
- Real-time updates after CRUD operations

## API Endpoints

- `GET /` - Welcome message
- `GET /api/posts` - Get all posts
- `GET /api/posts/{id}` - Get a specific post
- `POST /api/posts` - Create a new post
- `PUT /api/posts/{id}` - Update a post
- `DELETE /api/posts/{id}` - Delete a post

## Database Schema

### Posts Table
- `id` (INTEGER, PRIMARY KEY)
- `title` (TEXT)
- `content` (TEXT)
- `author` (TEXT)
- `created_at` (TIMESTAMP)
- `updated_at` (TIMESTAMP)

## Development

The application runs automatically in Replit. Both backend and frontend start together:
- Backend runs on http://localhost:8000
- Frontend runs on http://0.0.0.0:5000

The frontend is configured to communicate with the backend using the Replit domain for API calls.

## Deployment

The project is configured for Replit's autoscale deployment:
- Frontend is built using `npm run build`
- Both servers start together in production mode
- Frontend serves on port 5000 with Vite preview mode

## Data Persistence

Blog posts are stored in a SQLite database file (`blog.db`) which persists across Replit restarts. The database is automatically initialized on first run.
