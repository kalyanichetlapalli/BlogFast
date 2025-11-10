/**
 * Unit/Component Tests for BlogFast Frontend
 * Note: Requires: npm install --save-dev vitest @testing-library/react @testing-library/jest-dom happy-dom
 * 
 * To run: npm test
 */
import { describe, it, expect, beforeEach, vi } from 'vitest'
import { render, screen, fireEvent, waitFor } from '@testing-library/react'
import '@testing-library/jest-dom'
import App from '../src/App'

global.fetch = vi.fn()

describe('BlogFast Frontend Tests', () => {
  beforeEach(() => {
    fetch.mockClear()
  })

  describe('Component Rendering', () => {
    it('renders the app title', async () => {
      fetch.mockResolvedValueOnce({
        ok: true,
        json: async () => []
      })

      render(<App />)
      expect(screen.getByText('BlogFast')).toBeInTheDocument()
    })

    it('renders New Post button', async () => {
      fetch.mockResolvedValueOnce({
        ok: true,
        json: async () => []
      })

      render(<App />)
      expect(screen.getByText('New Post')).toBeInTheDocument()
    })

    it('shows welcome message when no posts', async () => {
      fetch.mockResolvedValueOnce({
        ok: true,
        json: async () => []
      })

      render(<App />)
      
      await waitFor(() => {
        expect(screen.getByText('Welcome to BlogFast')).toBeInTheDocument()
      })
    })
  })

  describe('Post List', () => {
    it('displays posts when available', async () => {
      const mockPosts = [
        { id: 1, title: 'Test Post 1', author: 'Author 1', content: 'Content 1', created_at: '2025-01-01' },
        { id: 2, title: 'Test Post 2', author: 'Author 2', content: 'Content 2', created_at: '2025-01-02' }
      ]

      fetch.mockResolvedValueOnce({
        ok: true,
        json: async () => mockPosts
      })

      render(<App />)
      
      await waitFor(() => {
        expect(screen.getByText('Test Post 1')).toBeInTheDocument()
        expect(screen.getByText('Test Post 2')).toBeInTheDocument()
      })
    })

    it('shows empty message when no posts', async () => {
      fetch.mockResolvedValueOnce({
        ok: true,
        json: async () => []
      })

      render(<App />)
      
      await waitFor(() => {
        expect(screen.getByText(/No posts yet/i)).toBeInTheDocument()
      })
    })
  })

  describe('Form Interactions', () => {
    it('shows form when New Post button is clicked', async () => {
      fetch.mockResolvedValueOnce({
        ok: true,
        json: async () => []
      })

      render(<App />)
      
      const newPostButton = screen.getByText('New Post')
      fireEvent.click(newPostButton)
      
      await waitFor(() => {
        expect(screen.getByText('Create New Post')).toBeInTheDocument()
      })
    })

    it('has required form fields', async () => {
      fetch.mockResolvedValueOnce({
        ok: true,
        json: async () => []
      })

      render(<App />)
      
      const newPostButton = screen.getByText('New Post')
      fireEvent.click(newPostButton)
      
      await waitFor(() => {
        expect(screen.getByLabelText(/title/i)).toBeInTheDocument()
        expect(screen.getByLabelText(/author/i)).toBeInTheDocument()
        expect(screen.getByLabelText(/content/i)).toBeInTheDocument()
      })
    })
  })

  describe('API Integration', () => {
    it('fetches posts on mount', async () => {
      fetch.mockResolvedValueOnce({
        ok: true,
        json: async () => []
      })

      render(<App />)
      
      await waitFor(() => {
        expect(fetch).toHaveBeenCalledWith('/api-proxy/api/posts')
      })
    })

    it('handles fetch errors gracefully', async () => {
      fetch.mockRejectedValueOnce(new Error('Network error'))

      render(<App />)
      
      await waitFor(() => {
        expect(screen.queryByText('Loading...')).not.toBeInTheDocument()
      })
    })
  })
})
