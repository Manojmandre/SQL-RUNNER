import React, { useState, useEffect } from "react";
import axios from "axios";

const API = "http://127.0.0.1:5000/api";

export default function SqlRunner({ user, setUser }) {
  const [query, setQuery] = useState("");
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [tables, setTables] = useState([]);
  const [schema, setSchema] = useState(null);
  const [history, setHistory] = useState([]);

  useEffect(() => {
    axios.get(`${API}/tables`).then((res) => setTables(res.data));
    axios.get(`${API}/history/${user}`).then((res) => setHistory(res.data));
  }, [user]);

  const runQuery = async () => {
    try {
      setError("");
      const res = await axios.post(`${API}/run`, { query, username: user });
      setResult(res.data);
      axios.get(`${API}/history/${user}`).then((res) => setHistory(res.data));
    } catch (e) {
      setError(e.response?.data?.error || "Error running query");
    }
  };

  const showTable = async (t) => {
    const res = await axios.get(`${API}/table/${t}`);
    setSchema(res.data);
  };

  return (
    <div className="sql-runner">
      <div className="sidebar">
        <h3>Tables</h3>
        {tables.map((t) => (
          <div key={t} onClick={() => showTable(t)} className="table-item">
            {t}
          </div>
        ))}
        <h3>History</h3>
        {history.map((h, i) => (
          <div key={i} className="history-item">
            {h}
          </div>
        ))}
        <button className="logout-btn" onClick={() => setUser(null)}>Logout</button>
      </div>

      <div className="main">
        <textarea
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Write SQL query here..."
        />
        <button className="run-btn" onClick={runQuery}>Run Query</button>

        {error && <div className="error">{error}</div>}

        {result?.columns && (
          <table>
            <thead>
              <tr>
                {result.columns.map((c) => (
                  <th key={c}>{c}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {result.data.map((r, i) => (
                <tr key={i}>
                  {result.columns.map((c) => (
                    <td key={c}>{r[c]}</td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        )}

        {schema && (
          <div className="schema">
            <h4>Schema Info</h4>
            {schema.columns.map((c, i) => (
              <p key={i}>
                <b>{c.name}</b> ({c.type})
              </p>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
