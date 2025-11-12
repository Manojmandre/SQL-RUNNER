import React, { useState } from "react";
import axios from "axios";
import "../styles/login.css";

const API = "http://127.0.0.1:5000/api";

export default function Login({ setUser }) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [message, setMessage] = useState("");

  const handleLogin = async (e) => {
    e.preventDefault();
    try {
      const res = await axios.post(`${API}/login`, { username, password });
      setMessage(res.data.message);
      setUser(username);
    } catch (err) {
      setMessage(err.response?.data?.error || "Login failed");
    }
  };

  const handleRegister = async () => {
    try {
      const res = await axios.post(`${API}/register`, { username, password });
      setMessage(res.data.message);
    } catch (err) {
      setMessage(err.response?.data?.error || "Registration failed");
    }
  };

  return (
    <div className="login-container">
      <div className="login-card">
        <h1 className="title">🧠 SQL Runner</h1>
        <p className="subtitle">Execute SQL queries instantly</p>
        <form onSubmit={handleLogin}>
          <input
            type="text"
            placeholder="Enter username"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            required
          />
          <div className="password-container">
            <input
              type={showPassword ? "text" : "password"}
              placeholder="Enter password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />
            <span
              className="toggle-pass"
              onClick={() => setShowPassword(!showPassword)}
            >
              {showPassword ? "🙈 Hide" : "👁 Show"}
            </span>
          </div>
          <button type="submit" className="login-btn">Login</button>
          <button type="button" className="register-btn" onClick={handleRegister}>
            Register
          </button>
        </form>
        {message && <p className="message">{message}</p>}
      </div>
    </div>
  );
}
