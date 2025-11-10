import { useState, useEffect } from 'react'
import './App.css'

const API_URL = '/api-proxy'

function App() {
  const [posts, setPosts] = useState([])
  const [selectedPost, setSelectedPost] = useState(null)
  const [showForm, setShowForm] = useState(false)
  const [formData, setFormData] = useState({ title: '', content: '', author: '' })
  const [editMode, setEditMode] = useState(false)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchPosts()
  }, [])

  const fetchPosts = async () => {
    try {
      const response = await fetch(`${API_URL}/api/posts`)
      const data = await response.json()
      setPosts(data)
      setLoading(false)
    } catch (error) {
      console.error('Error fetching posts:', error)
      setLoading(false)
    }
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    try {
      const url = editMode ? `${API_URL}/api/posts/${selectedPost.id}` : `${API_URL}/api/posts`
      const method = editMode ? 'PUT' : 'POST'
      
      const response = await fetch(url, {
        method,
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(formData)
      })
      
      if (response.ok) {
        fetchPosts()
        setShowForm(false)
        setEditMode(false)
        setFormData({ title: '', content: '', author: '' })
        setSelectedPost(null)
      }
    } catch (error) {
      console.error('Error saving post:', error)
    }
  }

  const handleEdit = (post) => {
    setFormData({ title: post.title, content: post.content, author: post.author })
    setSelectedPost(post)
    setEditMode(true)
    setShowForm(true)
  }

  const handleDelete = async (id) => {
    if (!confirm('Are you sure you want to delete this post?')) return
    
    try {
      const response = await fetch(`${API_URL}/api/posts/${id}`, { method: 'DELETE' })
      if (response.ok) {
        fetchPosts()
        if (selectedPost?.id === id) setSelectedPost(null)
      }
    } catch (error) {
      console.error('Error deleting post:', error)
    }
  }

  const viewPost = (post) => {
    setSelectedPost(post)
    setShowForm(false)
  }

  const createNew = () => {
    setFormData({ title: '', content: '', author: '' })
    setEditMode(false)
    setSelectedPost(null)
    setShowForm(true)
  }

  if (loading) {
    return <div className="container"><h2>Loading...</h2></div>
  }

  return (
    <div className="app">
      <header className="header">
        <h1>BlogFast</h1>
        <button onClick={createNew} className="btn-primary">New Post</button>
      </header>

      <div className="main-content">
        <aside className="sidebar">
          <h2>Posts</h2>
          {posts.length === 0 ? (
            <p className="empty-message">No posts yet. Create your first post!</p>
          ) : (
            <ul className="post-list">
              {posts.map(post => (
                <li 
                  key={post.id} 
                  className={selectedPost?.id === post.id ? 'active' : ''}
                  onClick={() => viewPost(post)}
                >
                  <h3>{post.title}</h3>
                  <p className="meta">By {post.author}</p>
                </li>
              ))}
            </ul>
          )}
        </aside>

        <main className="content">
          {showForm ? (
            <div className="form-container">
              <h2>{editMode ? 'Edit Post' : 'Create New Post'}</h2>
              <form onSubmit={handleSubmit}>
                <div className="form-group">
                  <label>Title</label>
                  <input
                    type="text"
                    value={formData.title}
                    onChange={(e) => setFormData({...formData, title: e.target.value})}
                    required
                  />
                </div>
                <div className="form-group">
                  <label>Author</label>
                  <input
                    type="text"
                    value={formData.author}
                    onChange={(e) => setFormData({...formData, author: e.target.value})}
                    required
                  />
                </div>
                <div className="form-group">
                  <label>Content</label>
                  <textarea
                    value={formData.content}
                    onChange={(e) => setFormData({...formData, content: e.target.value})}
                    rows="15"
                    required
                  />
                </div>
                <div className="form-actions">
                  <button type="submit" className="btn-primary">
                    {editMode ? 'Update' : 'Create'}
                  </button>
                  <button 
                    type="button" 
                    className="btn-secondary"
                    onClick={() => {
                      setShowForm(false)
                      setEditMode(false)
                      setFormData({ title: '', content: '', author: '' })
                    }}
                  >
                    Cancel
                  </button>
                </div>
              </form>
            </div>
          ) : selectedPost ? (
            <div className="post-view">
              <div className="post-header">
                <h2>{selectedPost.title}</h2>
                <div className="post-actions">
                  <button onClick={() => handleEdit(selectedPost)} className="btn-secondary">
                    Edit
                  </button>
                  <button onClick={() => handleDelete(selectedPost.id)} className="btn-danger">
                    Delete
                  </button>
                </div>
              </div>
              <p className="meta">
                By {selectedPost.author} on {new Date(selectedPost.created_at).toLocaleDateString()}
              </p>
              <div className="post-content">
                {selectedPost.content.split('\n').map((paragraph, idx) => (
                  <p key={idx}>{paragraph}</p>
                ))}
              </div>
            </div>
          ) : (
            <div className="welcome">
              <h2>Welcome to BlogFast</h2>
              <p>Select a post from the sidebar or create a new one to get started.</p>
            </div>
          )}
        </main>
      </div>
    </div>
  )
}

export default App
