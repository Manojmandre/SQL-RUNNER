import React, { useState } from "react";
import Login from "./components/Login";
import SqlRunner from "./components/SqlRunner";
import AdminDashboard from "./components/AdminDashboard";

export default function App() {
  const [user, setUser] = useState(null);

  // Show Admin Dashboard if user is 'admin'
  if (user === "admin") {
    return <AdminDashboard />;
  }

  return (
    <div className="app-container">
      {!user ? <Login setUser={setUser} /> : <SqlRunner user={user} setUser={setUser} />}
    </div>
  );
}
