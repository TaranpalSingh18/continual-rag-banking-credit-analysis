"""Drift monitor - detects output quality degradation over time"""

from typing import Dict, List, Any
from datetime import datetime
import numpy as np
from collections import defaultdict
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class DriftMonitor:
    """Monitor for concept drift and output quality degradation"""
    
    def __init__(self):
        self.metric_history = defaultdict(list)
        self.baseline_distribution = {}
        self.drift_threshold = 0.15  # KL divergence threshold
    
    def record_output(
        self,
        query: str,
        analysis: str,
        confidence: float,
        recommendation: str,
        sources_count: int
    ):
        """Record output metrics"""
        
        timestamp = datetime.now().isoformat()
        
        metrics = {
            "query": query,
            "analysis": analysis,
            "confidence": confidence,
            "recommendation": recommendation,
            "sources_count": sources_count,
            "timestamp": timestamp
        }
        
        # Store metrics
        self.metric_history["confidence"].append(confidence)
        self.metric_history["sources_count"].append(sources_count)
        self.metric_history["recommendations"].append(recommendation)
        
        logger.info(f"Recorded metrics for query: {query[:30]}...")
    
    def set_baseline(self, baseline_metrics: Dict[str, List[float]]):
        """Set baseline distribution for drift detection"""
        
        self.baseline_distribution = {
            k: self._calculate_distribution(v)
            for k, v in baseline_metrics.items()
        }
        logger.info("Baseline distribution set")
    
    def _calculate_distribution(self, values: List[float]) -> Dict[str, float]:
        """Calculate statistical distribution"""
        
        if not values:
            return {}
        
        values_array = np.array(values)
        
        return {
            "mean": float(np.mean(values_array)),
            "std": float(np.std(values_array)),
            "min": float(np.min(values_array)),
            "max": float(np.max(values_array))
        }
    
    def detect_drift(self) -> Dict[str, Any]:
        """
        Detect concept drift using KL divergence
        
        Returns:
            Drift report with alerts
        """
        
        drift_report = {
            "timestamp": datetime.now().isoformat(),
            "metrics": {},
            "drift_detected": False,
            "alerts": []
        }
        
        for metric_name, values in self.metric_history.items():
            if not values or metric_name not in self.baseline_distribution:
                continue
            
            current_dist = self._calculate_distribution(values)
            baseline_dist = self.baseline_distribution[metric_name]
            
            # Calculate KL divergence
            kl_div = self._kl_divergence(baseline_dist, current_dist)
            
            drift_report["metrics"][metric_name] = {
                "current": current_dist,
                "baseline": baseline_dist,
                "kl_divergence": kl_div
            }
            
            # Check for drift
            if kl_div > self.drift_threshold:
                drift_report["drift_detected"] = True
                drift_report["alerts"].append(
                    f"Drift detected in {metric_name}: KL divergence = {kl_div:.4f}"
                )
                logger.warning(f"Drift detected in {metric_name}")
        
        return drift_report
    
    def _kl_divergence(self, p: Dict, q: Dict) -> float:
        """Calculate KL divergence between distributions"""
        
        # Simplified KL divergence calculation
        p_mean, q_mean = p.get("mean", 0), q.get("mean", 0)
        p_std, q_std = p.get("std", 1), q.get("std", 1)
        
        if p_std == 0 or q_std == 0:
            return 0.0
        
        # KL(P||Q) approximation using Gaussian parameters
        kl = np.log(q_std / p_std) + (p_std**2 + (p_mean - q_mean)**2) / (2 * q_std**2) - 0.5
        
        return max(0, kl)
    
    def get_health_report(self) -> Dict[str, Any]:
        """Generate system health report"""
        
        drift_status = self.detect_drift()
        
        return {
            "system_health": "HEALTHY" if not drift_status["drift_detected"] else "DEGRADED",
            "drift_detected": drift_status["drift_detected"],
            "alerts": drift_status["alerts"],
            "metrics_count": len(self.metric_history),
            "timestamp": datetime.now().isoformat()
        }
