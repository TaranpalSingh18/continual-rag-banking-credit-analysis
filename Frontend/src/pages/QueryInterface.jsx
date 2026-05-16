import React, { useState } from 'react';
import { creditAnalysisService } from '../services/api';
import '../styles/QueryInterface.css';

function QueryInterface() {
  const [query, setQuery] = useState('');
  const [customerId, setCustomerId] = useState('');
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!query.trim()) {
      setError('Please enter a query');
      return;
    }

    setLoading(true);
    setError(null);
    
    try {
      const result = await creditAnalysisService.analyzeCredit(query, customerId);
      setAnalysis(result.analysis);
    } catch (err) {
      setError(err.message || 'Failed to analyze credit');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="query-interface">
      <h1>Credit Analysis Query Interface</h1>
      
      <form onSubmit={handleSubmit} className="query-form">
        <div className="form-group">
          <label htmlFor="customerId">Customer ID (Optional)</label>
          <input
            id="customerId"
            type="text"
            value={customerId}
            onChange={(e) => setCustomerId(e.target.value)}
            placeholder="Enter customer ID for personalized analysis"
          />
        </div>

        <div className="form-group">
          <label htmlFor="query">Credit Analysis Query</label>
          <textarea
            id="query"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Ask about credit eligibility, regulatory compliance, risk assessment, etc."
            rows="6"
          />
        </div>

        <button type="submit" disabled={loading} className="submit-btn">
          {loading ? 'Analyzing...' : 'Analyze Credit'}
        </button>
      </form>

      {error && <div className="error-message">{error}</div>}

      {analysis && (
        <div className="analysis-result">
          <h2>Analysis Result</h2>
          <div className="result-content">
            <h3>Query</h3>
            <p>{analysis.query}</p>
            
            <h3>Credit Analysis</h3>
            <div className="analysis-text">
              {analysis.analysis}
            </div>

            {analysis.sources_cited && analysis.sources_cited.length > 0 && (
              <div className="sources">
                <h3>Sources Cited</h3>
                <ul>
                  {analysis.sources_cited.map((source, index) => (
                    <li key={index}>{source}</li>
                  ))}
                </ul>
              </div>
            )}

            <p className="timestamp">Analyzed at: {analysis.timestamp}</p>
          </div>
        </div>
      )}

      <div className="info-section">
        <h2>System Components</h2>
        <div className="components-grid">
          <div className="component-card">
            <h3>🗂️ Metadata Tagger</h3>
            <p>Stamps chunks with source, date, version, and domain</p>
          </div>
          <div className="component-card">
            <h3>🔍 Conflict Detector</h3>
            <p>Identifies superseded rules and contradictions</p>
          </div>
          <div className="component-card">
            <h3>📊 Incremental Indexer</h3>
            <p>Indexes only changed chunks, avoiding full re-indexing</p>
          </div>
          <div className="component-card">
            <h3>🎯 Dual-Path Retriever</h3>
            <p>Searches active and archive indexes simultaneously</p>
          </div>
          <div className="component-card">
            <h3>🤖 LLM Reasoning Engine</h3>
            <p>Generates grounded, cited credit analysis</p>
          </div>
          <div className="component-card">
            <h3>💾 Agent Memory</h3>
            <p>Prevents catastrophic forgetting through memory storage</p>
          </div>
        </div>
      </div>
    </div>
  );
}

export default QueryInterface;
