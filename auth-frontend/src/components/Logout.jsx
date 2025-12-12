import React from "react";
import { useAuth } from "../auth/AuthContext";

export default function Logout() {
  const { setAccessToken } = useAuth();

  const handleLogout = async () => {
    try {
      await fetch("http://localhost:8000/auth/logout", {
        method: "POST",
        credentials: "include",
      });
      setAccessToken(null);
      alert("Logged out successfully");
    } catch (err) {
      console.error(err);
    }
  };

  return <button onClick={handleLogout}>Logout</button>;
}
