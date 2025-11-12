import React, { useEffect, useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000/api";

export default function AdminDashboard() {
  const [users, setUsers] = useState([]);

  useEffect(() => {
    axios.get(`${API}/admin/users`)
      .then(res => setUsers(res.data))
      .catch(err => console.error(err));
  }, []);

  return (
    <div style={{
      background: "#121212",
      color: "#fff",
      minHeight: "100vh",
      padding: "40px"
    }}>
      <h1>👑 Admin Dashboard</h1>
      <p>All Registered Users & Last Login Time</p>

      <table style={{ width: "100%", borderCollapse: "collapse", marginTop: "20px" }}>
        <thead>
          <tr style={{ background: "#00ffcc", color: "#000" }}>
            <th style={{ padding: "10px" }}>Username</th>
            <th style={{ padding: "10px" }}>Last Login</th>
          </tr>
        </thead>
        <tbody>
          {users.map((u, i) => (
            <tr key={i} style={{ background: i % 2 === 0 ? "#1f1f1f" : "#2a2a2a" }}>
              <td style={{ padding: "10px" }}>{u.username}</td>
              <td style={{ padding: "10px" }}>{u.last_login || "No logins yet"}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
