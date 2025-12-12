import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

export default function SignupPage() {
  const [form, setForm] = useState({ first_name: "", last_name: "", email: "", password: "" });
  const [message, setMessage] = useState("");
  const navigate = useNavigate();
  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const handleSignup = async (e) => {
    e.preventDefault();
    try {
      const res = await fetch("http://localhost:8000/auth/signup", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(form),
      });
      const data = await res.json();
      if (data.status_code === 201) {
        setMessage(data.message || "Signup successful");
        alert("Signup successful");
        navigate("/login");
      } else {
        setMessage(data.message || "Signup failed");
        alert(data.message || "Signup failed");
      }
    } catch (err) {
      setMessage("Signup failed: " + err.message);
      alert("Signup failed: " + err.message);
    }finally {
      setForm({ first_name: "", last_name: "", email: "", password: "" });
      setMessage("");
    }
  };

  return (
    <form
      onSubmit={handleSignup}
      style={{
        display: "flex",
        flexDirection: "column",
        maxWidth: "350px",
        margin: "40px auto",
        padding: "2em",
        borderRadius: "8px",
        boxShadow: "0 4px 16px rgba(0,0,0,0.09)",
        background: "#fff",
        gap: "1em",
      }}
    >
      <input
        name="first_name"
        placeholder="First Name"
        onChange={handleChange}
        style={{
          padding: "0.75em",
          border: "1px solid #ccc",
          borderRadius: "4px",
          fontSize: "1em",
        }}
      />
      <input
        name="last_name"
        placeholder="Last Name"
        onChange={handleChange}
        style={{
          padding: "0.75em",
          border: "1px solid #ccc",
          borderRadius: "4px",
          fontSize: "1em",
        }}
      />
      <input
        name="email"
        placeholder="Email"
        onChange={handleChange}
        style={{
          padding: "0.75em",
          border: "1px solid #ccc",
          borderRadius: "4px",
          fontSize: "1em",
        }}
      />
      <input
        name="password"
        type="password"
        placeholder="Password"
        onChange={handleChange}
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
        Signup
      </button>
      <Link to="/login">Login</Link>
      {message && (
        <p style={{ color: "#1976d2", margin: 0, fontWeight: "500", textAlign: "center" }}>
          {message}
        </p>
      )}
    </form>
  );
}
