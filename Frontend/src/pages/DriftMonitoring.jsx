import React, { useState, useEffect } from 'react';
import { creditAnalysisService } from '../services/api';
import '../styles/DriftMonitoring.css';

function DriftMonitoring() {
  const [driftData, setDriftData] = useState(null);
  const [retentionData, setRetentionData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchEvaluationData = async () => {
      try {
        const [drift, retention] = await Promise.all([
          creditAnalysisService.checkDrift(),
          creditAnalysisService.checkRetention()
        ]);
        
        setDriftData(drift);
        setRetentionData(retention);
      } catch (err) {
        setError(err.message || 'Failed to fetch evaluation data');
      } finally {
        setLoading(false);
      }
    };

    fetchEvaluationData();
    const interval = setInterval(fetchEvaluationData, 60000);
    
    return () => clearInterval(interval);
  }, []);

  if (loading) return <div className="drift-monitoring"><p>Loading...</p></div>;

  return (
    <div className="drift-monitoring">
      <h1>Drift Monitor & Retention Tester</h1>

      {error && <div className="error-message">{error}</div>}

      <div className="monitoring-grid">
        <div className="monitoring-card drift-card">
          <h2>Drift Monitor</h2>
          <p>Detects concept drift and output quality degradation</p>
          
          {driftData ? (
            <div className="drift-content">
              <div className="metric">
                <label>Status:</label>
                <span className={`status ${driftData.drift_detected ? 'warning' : 'healthy'}`}>
                  {driftData.drift_detected ? 'DRIFT DETECTED' : 'NO DRIFT'}
                </span>
              </div>
              
              {driftData.alerts && driftData.alerts.length > 0 && (
                <div className="alerts">
                  <h3>Alerts</h3>
                  {driftData.alerts.map((alert, index) => (
                    <div key={index} className="alert-item">
                      ⚠️ {alert}
                    </div>
                  ))}
                </div>
              )}
              
              <div className="metrics-display">
                <h3>Key Metrics</h3>
                {driftData.metrics && Object.entries(driftData.metrics).map(([key, value]) => (
                  <div key={key} className="metric-detail">
                    <strong>{key}:</strong>
                    <div className="metric-values">
                      {value.baseline && (
                        <div>Baseline Mean: {value.baseline.mean?.toFixed(4)}</div>
                      )}
                      {value.current && (
                        <div>Current Mean: {value.current.mean?.toFixed(4)}</div>
                      )}
                      {value.kl_divergence !== undefined && (
                        <div>KL Divergence: {value.kl_divergence.toFixed(4)}</div>
                      )}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          ) : (
            <p>No drift data available</p>
          )}
        </div>

        <div className="monitoring-card retention-card">
          <h2>Retention Tester</h2>
          <p>Detects catastrophic forgetting and memory degradation</p>
          
          {retentionData ? (
            <div className="retention-content">
              <div className="metric">
                <label>Status:</label>
                <span className={`status ${retentionData.forgetting_detected ? 'warning' : 'healthy'}`}>
                  {retentionData.forgetting_detected ? 'FORGETTING DETECTED' : 'MEMORY INTACT'}
                </span>
              </div>
              
              <div className="retention-metrics">
                <h3>Test Metrics</h3>
                {retentionData.consistency_score !== undefined && (
                  <div className="metric-detail">
                    <strong>Consistency Score:</strong>
                    <div className="score-bar">
                      <div 
                        className="score-fill" 
                        style={{width: `${retentionData.consistency_score * 100}%`}}
                      />
                    </div>
                    <span>{(retentionData.consistency_score * 100).toFixed(1)}%</span>
                  </div>
                )}
              </div>

              <div className="test-history">
                <h3>Last Test Result</h3>
                {retentionData.latest_test && (
                  <div className="test-result">
                    <p><strong>Query:</strong> {retentionData.latest_test.query}</p>
                    <p><strong>Timestamp:</strong> {retentionData.latest_test.timestamp}</p>
                  </div>
                )}
              </div>
            </div>
          ) : (
            <p>No retention data available</p>
          )}
        </div>
      </div>

      <div className="evaluation-info">
        <h2>Evaluation Framework</h2>
        <div className="info-grid">
          <div className="info-card">
            <h3>🧪 What's Being Tested</h3>
            <ul>
              <li>Drift in output confidence scores</li>
              <li>Shifts in citation patterns</li>
              <li>Consistency of recommendations</li>
              <li>Memory retention over time</li>
              <li>Forgetting of previously correct answers</li>
            </ul>
          </div>
          <div className="info-card">
            <h3>📈 Key Metrics</h3>
            <ul>
              <li>KL Divergence: Measures distribution shift</li>
              <li>Consistency Score: Baseline answer alignment</li>
              <li>Citation Count: Document references used</li>
              <li>Recommendation Distribution: Approve/Reject/Review ratios</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
}

export default DriftMonitoring;
