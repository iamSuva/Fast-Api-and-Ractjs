import React from "react";
import { useAuth } from "../auth/AuthContext";
import { Navigate } from "react-router-dom";

export default function ProtectedRoute({ children }) {
  const { accessToken, loading } = useAuth();

  if (loading) return <div>Loading...</div>; // wait for refresh check

  if (!accessToken) return <Navigate to="/login" />;

  return children;
}
