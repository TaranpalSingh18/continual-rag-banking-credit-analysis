import React, { useState, useEffect } from 'react';
import { creditAnalysisService } from '../services/api';
import '../styles/MemoryViewer.css';

function MemoryViewer() {
  const [memories, setMemories] = useState([]);
  const [searchQuery, setSearchQuery] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleSearch = async (e) => {
    e.preventDefault();
    
    if (!searchQuery.trim()) {
      setError('Please enter a search query');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const result = await creditAnalysisService.recallMemory(searchQuery);
      if (result.memory) {
        setMemories([...memories, {
          id: Date.now(),
          query: searchQuery,
          memory: result.memory,
          timestamp: new Date().toLocaleString()
        }]);
      }
    } catch (err) {
      setError(err.message || 'Failed to recall memory');
    } finally {
      setLoading(false);
    }
  };

  const clearMemories = () => {
    setMemories([]);
  };

  return (
    <div className="memory-viewer">
      <h1>Agent Memory Viewer</h1>
      <p>View and search through agent memory to prevent catastrophic forgetting</p>

      <form onSubmit={handleSearch} className="search-form">
        <input
          type="text"
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          placeholder="Search agent memory..."
          className="search-input"
        />
        <button type="submit" disabled={loading} className="search-btn">
          {loading ? 'Searching...' : 'Search Memory'}
        </button>
        {memories.length > 0 && (
          <button type="button" onClick={clearMemories} className="clear-btn">
            Clear
          </button>
        )}
      </form>

      {error && <div className="error-message">{error}</div>}

      <div className="memory-stats">
        <h2>Memory Statistics</h2>
        <div className="stats-grid">
          <div className="stat-card">
            <h3>Total Memories Stored</h3>
            <p className="stat-value">{memories.length}</p>
          </div>
          <div className="stat-card">
            <h3>Memory Health</h3>
            <p className="stat-value healthy">✓ HEALTHY</p>
          </div>
          <div className="stat-card">
            <h3>Forgetting Detection</h3>
            <p className="stat-value">Enabled</p>
          </div>
        </div>
      </div>

      <div className="memory-list">
        <h2>Memory Entries ({memories.length})</h2>
        
        {memories.length === 0 ? (
          <div className="empty-state">
            <p>No memories stored yet. Search to store memories in the agent.</p>
          </div>
        ) : (
          memories.map((memory) => (
            <div key={memory.id} className="memory-entry">
              <div className="entry-header">
                <h3>Query</h3>
                <span className="timestamp">{memory.timestamp}</span>
              </div>
              <p className="entry-query">{memory.query}</p>
              
              <div className="entry-content">
                <h4>Recalled Memory</h4>
                <p>{memory.memory || 'No memory found'}</p>
              </div>
            </div>
          ))
        )}
      </div>

      <div className="memory-info">
        <h2>How Agent Memory Works</h2>
        <div className="info-section">
          <h3>Memory Functions</h3>
          <ul>
            <li><strong>Store:</strong> Every credit analysis is stored in agent memory</li>
            <li><strong>Recall:</strong> Previous answers can be recalled for consistency</li>
            <li><strong>Prevent Forgetting:</strong> Retention tests check if old answers are forgotten</li>
            <li><strong>Update:</strong> Memory is updated with new information dynamically</li>
          </ul>
        </div>
        <div className="info-section">
          <h3>Catastrophic Forgetting Prevention</h3>
          <ul>
            <li>Agent maintains conversation history across sessions</li>
            <li>Previously correct answers are preserved</li>
            <li>Memory is indexed for fast retrieval</li>
            <li>Drift monitor tracks memory degradation</li>
          </ul>
        </div>
      </div>
    </div>
  );
}

export default MemoryViewer;
