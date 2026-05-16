"""Retention tester - detects catastrophic forgetting"""

from typing import List, Dict, Any
from datetime import datetime
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class RetentionTester:
    """Test agent memory for catastrophic forgetting"""
    
    def __init__(self):
        self.benchmark_queries = [
            "What is the current RBI guideline for Basel III capital ratios?",
            "How has the credit policy changed over the last year?",
            "What are the current regulations for NPA classification?",
        ]
        self.baseline_answers = {}
        self.test_history = []
    
    def set_baseline(self, answers: Dict[str, str]):
        """Set baseline answers for benchmark queries"""
        self.baseline_answers = answers
        logger.info(f"Set baseline for {len(answers)} benchmark queries")
    
    def run_retention_test(
        self,
        agent_analyze_func,
        query: str = None
    ) -> Dict[str, Any]:
        """
        Run retention test on agent
        
        Args:
            agent_analyze_func: Function to call for analysis
            query: Custom query (uses benchmark if None)
        
        Returns:
            Test results with consistency score
        """
        
        test_query = query or self.benchmark_queries[0]
        
        # Get current answer
        try:
            result = agent_analyze_func(test_query)
            current_answer = result.get("analysis", "")
        except Exception as e:
            logger.error(f"Error getting current answer: {e}")
            current_answer = ""
        
        # Compare with baseline if available
        consistency_score = self._calculate_consistency(
            test_query,
            current_answer
        )
        
        test_result = {
            "query": test_query,
            "current_answer": current_answer,
            "baseline_answer": self.baseline_answers.get(test_query, ""),
            "consistency_score": consistency_score,
            "timestamp": datetime.now().isoformat(),
            "forgetting_detected": consistency_score < 0.7
        }
        
        self.test_history.append(test_result)
        logger.info(f"Retention test completed. Consistency: {consistency_score:.2%}")
        
        return test_result
    
    def _calculate_consistency(self, query: str, current_answer: str) -> float:
        """
        Calculate consistency score between baseline and current answer
        
        Returns:
            Score between 0 and 1, where 1 is perfect consistency
        """
        
        if query not in self.baseline_answers:
            return 1.0  # No baseline to compare
        
        baseline = self.baseline_answers[query]
        
        # Simple overlap-based consistency
        baseline_words = set(baseline.lower().split())
        current_words = set(current_answer.lower().split())
        
        if not baseline_words:
            return 1.0
        
        intersection = len(baseline_words & current_words)
        consistency = intersection / len(baseline_words)
        
        return min(consistency, 1.0)
    
    def get_retention_report(self) -> Dict[str, Any]:
        """Generate retention test report"""
        
        if not self.test_history:
            return {"report": "No tests run yet"}
        
        scores = [t["consistency_score"] for t in self.test_history]
        
        return {
            "total_tests": len(self.test_history),
            "average_consistency": sum(scores) / len(scores),
            "min_consistency": min(scores),
            "max_consistency": max(scores),
            "forgetting_events": sum(1 for t in self.test_history if t["forgetting_detected"]),
            "latest_test": self.test_history[-1]
        }
