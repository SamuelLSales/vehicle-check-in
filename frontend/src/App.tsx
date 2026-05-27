import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import { useAuthStore } from './stores/authStore'
import Layout from './components/Layout'
import Login from './pages/Login'
import CheckInList from './pages/CheckInList'
import CheckInForm from './pages/CheckInForm'
import { useEffect } from 'react'

function ProtectedRoute({ children }: { children: React.ReactNode }) {
  const { token } = useAuthStore()
  if (!token) {
    return <Navigate to="/login" replace />
  }
  return <>{children}</>
}

function App() {
  const { init } = useAuthStore()

  useEffect(() => {
    init()
  }, [init])

  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login" element={<Login />} />
        
        <Route path="/" element={
          <ProtectedRoute>
            <Layout />
          </ProtectedRoute>
        }>
          <Route index element={<Navigate to="/checkins" replace />} />
          <Route path="checkins" element={<CheckInList />} />
          <Route path="checkins/new" element={<CheckInForm />} />
          {/* add checkout route later */}
        </Route>
      </Routes>
    </BrowserRouter>
  )
}

export default App
