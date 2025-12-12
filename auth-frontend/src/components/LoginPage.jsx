import React, { useState } from "react";
import { useAuth } from "../auth/AuthContext";
import { Link, useNavigate } from "react-router-dom";
export default function LoginPage() {
  const navigate = useNavigate();
  const { setAccessToken } = useAuth();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  const handleLogin = async (e) => {
    e.preventDefault();
    try {
      const res = await fetch("http://localhost:8000/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        credentials: "include", // for refresh token cookie
        body: JSON.stringify({ email, password }),
      });
      const data = await res.json();
      console.log("Login response:", data);
      if (data.status_code === 200) {
        setAccessToken(data.access_token);
        alert("Login successful");
        navigate("/");
      } else {
        setError(data.message || "Login failed");
        alert(data.message || "Login failed");
      }
    } catch (err) {
      setError("Login failed: " + err.message);
      alert("Login failed: " + err.message);
    } finally {
      setEmail("");
      setPassword("");
      setError("");
    }
  };

  return (
    <form
      onSubmit={handleLogin}
      style={{
        display: "flex",
        flexDirection: "column",
        maxWidth: "300px",
        margin: "60px auto",
        padding: "2em",
        borderRadius: "8px",
        boxShadow: "0 4px 16px rgba(0,0,0,0.09)",
        background: "#fff",
        gap: "1em",
      }}
    >
      <input
        value={email}
        onChange={(e) => setEmail(e.target.value)}
        placeholder="Email"
        style={{
          padding: "0.75em",
          border: "1px solid #ccc",
          borderRadius: "4px",
          fontSize: "1em",
        }}
      />
      <input
        value={password}
        onChange={(e) => setPassword(e.target.value)}
        type="password"
        placeholder="Password"
        style={{
          padding: "0.75em",
          border: "1px solid #ccc",
          borderRadius: "4px",
          fontSize: "1em",
        }}
      />
      <button
        type="submit"
        style={{
          padding: "0.85em",
          background: "#1976d2",
          color: "#fff",
          border: "none",
          borderRadius: "4px",
          fontWeight: "bold",
          fontSize: "1.05em",
          cursor: "pointer",
        }}
      >
        Login
      </button>
      <Link to="/signup">Signup</Link>
      {error && (
        <p style={{ color: "#d32f2f", margin: 0, fontWeight: "500", textAlign: "center" }}>
          {error}
        </p>
      )}
    </form>
  );
}
