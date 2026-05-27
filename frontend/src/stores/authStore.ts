import { create } from 'zustand'
import api from '../lib/axios'

interface User {
  id: number
  email: string
  full_name: string
  is_superuser: boolean
}

interface AuthState {
  token: string | null
  user: User | null
  setToken: (token: string) => void
  setUser: (user: User) => void
  logout: () => void
  init: () => Promise<void>
}

export const useAuthStore = create<AuthState>((set) => ({
  token: localStorage.getItem('token'),
  user: null,
  setToken: (token) => {
    localStorage.setItem('token', token)
    set({ token })
  },
  setUser: (user) => set({ user }),
  logout: () => {
    localStorage.removeItem('token')
    set({ token: null, user: null })
  },
  init: async () => {
    const token = localStorage.getItem('token')
    if (!token) return
    
    try {
      // Fetch user profile to verify token
      const res = await api.get('/auth/me')
      set({ user: res.data })
    } catch (err) {
      // Token is invalid or expired
      localStorage.removeItem('token')
      set({ token: null, user: null })
    }
  }
}))
