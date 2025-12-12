/**
 * Purpose: Wire up routing and prevent authenticated users from seeing auth pages
 * Tech/Concepts: React Router, Context API
 * Module Type: Component
 * Assumptions/Notes: Simple token check gates login/signup routes
 */
import React from "react";
import { BrowserRouter as Router, Routes, Route, Navigate } from "react-router-dom";
import { AuthProvider, useAuth } from "./auth/AuthContext";
import LoginPage from "./components/LoginPage";
import SignupPage from "./components/SignupPage";
import HomePage from "./pages/HomePage";

// ProtectedRoute component
function ProtectedRoute({ children }) {
  const { accessToken, loading } = useAuth();

  if (loading) return <div>Loading...</div>; // wait while refreshing token

  if (!accessToken) return <Navigate to="/login" />;

  return children;
}

function AppRoutes() {
  const { accessToken, loading } = useAuth();

  if (loading) return <div>Loading...</div>;

  const blockAuthPages = (component) => (accessToken ? <Navigate to="/" replace /> : component);

  return (
    <Routes>
      <Route path="/login" element={blockAuthPages(<LoginPage />)} />
      <Route path="/signup" element={blockAuthPages(<SignupPage />)} />
      <Route
        path="/"
        element={
          <ProtectedRoute>
            <HomePage />
          </ProtectedRoute>
        }
      />
    </Routes>
  );
}

export default function App() {
  return (
    <AuthProvider>
      <Router>
        <AppRoutes />
      </Router>
    </AuthProvider>
  );
}
