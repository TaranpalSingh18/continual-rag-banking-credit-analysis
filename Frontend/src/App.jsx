import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import QueryInterface from './pages/QueryInterface';
import DriftMonitoring from './pages/DriftMonitoring';
import MemoryViewer from './pages/MemoryViewer';
import './styles/App.css';

function App() {
  const [systemHealth, setSystemHealth] = useState('healthy');

  useEffect(() => {
    const checkHealth = async () => {
      try {
        const response = await fetch('/api/health');
        const data = await response.json();
        setSystemHealth(data.status);
      } catch (error) {
        setSystemHealth('disconnected');
      }
    };

    checkHealth();
    const interval = setInterval(checkHealth, 30000);
    return () => clearInterval(interval);
  }, []);

  return (
    <Router>
      <div className="app">
        <nav className="navbar">
          <div className="navbar-container">
            <Link to="/" className="navbar-brand">
              Continual RAG Agent
            </Link>
            <div className="nav-links">
              <Link to="/">Query Interface</Link>
              <Link to="/drift">Drift Monitoring</Link>
              <Link to="/memory">Memory Viewer</Link>
              <span className={`health-indicator ${systemHealth}`}>
                ● {systemHealth.toUpperCase()}
              </span>
            </div>
          </div>
        </nav>

        <main className="main-content">
          <Routes>
            <Route path="/" element={<QueryInterface />} />
            <Route path="/drift" element={<DriftMonitoring />} />
            <Route path="/memory" element={<MemoryViewer />} />
          </Routes>
        </main>

        <footer className="footer">
          <p>Continual RAG Agent v1.0 | LangChain + LangGraph | Groq API Powered</p>
        </footer>
      </div>
    </Router>
  );
}

export default App;
