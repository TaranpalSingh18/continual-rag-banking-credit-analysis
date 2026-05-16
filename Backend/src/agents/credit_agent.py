"""Credit analysis agent with LangChain and LangGraph"""

from typing import Dict, Any, List
from langchain_groq import ChatGroq
from langchain.prompts import ChatPromptTemplate
from langchain.chains import LLMChain
from src.config.settings import settings
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class CreditAnalysisAgent:
    """LLM-powered credit analysis agent with memory"""
    
    def __init__(self):
        self.llm = ChatGroq(
            api_key=settings.GROQ_API_KEY,
            model_name=settings.GROQ_MODEL,
            temperature=0.7
        )
        self.memory = {}  # Agent memory to prevent forgetting
        self.conversation_history = []
    
    def analyze_credit(
        self,
        query: str,
        active_context: List[Dict[str, Any]],
        historical_context: List[Dict[str, Any]],
        customer_financials: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Analyze credit using retrieved context
        
        Args:
            query: Analyst query
            active_context: Current regulatory/market data
            historical_context: Historical data for comparison
            customer_financials: Customer financial data
        
        Returns:
            Grounded credit analysis with citations
        """
        
        # Build context window
        context = self._build_context_window(
            active_context,
            historical_context,
            customer_financials
        )
        
        # Create prompt
        prompt = ChatPromptTemplate.from_template(
            """You are a banking credit analyst. Analyze the following credit request based on:
            
1. Current Regulatory Context:
{current_context}

2. Historical Context (for temporal reasoning):
{historical_context}

3. Customer Financial Data:
{financial_data}

4. Analyst Query:
{query}

Provide a detailed credit analysis with explicit citations to sources. Include:
- Risk assessment
- Regulatory compliance check
- Historical trend analysis
- Final recommendation (Approve/Reject/Review)

Be precise and cite specific regulations, dates, and sources."""
        )
        
        # Call LLM
        chain = LLMChain(llm=self.llm, prompt=prompt)
        
        analysis = chain.run(
            current_context=context["current"],
            historical_context=context["historical"],
            financial_data=context["financials"],
            query=query
        )
        
        # Store in memory for future reference
        self._update_memory(query, analysis)
        
        logger.info(f"Credit analysis completed for query: {query[:50]}...")
        
        return {
            "query": query,
            "analysis": analysis,
            "sources_cited": self._extract_citations(analysis),
            "timestamp": str(__import__('datetime').datetime.now())
        }
    
    def _build_context_window(
        self,
        active_context: List[Dict],
        historical_context: List[Dict],
        customer_financials: Dict
    ) -> Dict[str, str]:
        """Build formatted context window"""
        
        current_text = "\n".join([
            f"- [{ctx['metadata'].get('source', 'Unknown')}] {ctx['chunk_id']}"
            for ctx in active_context[:5]
        ])
        
        historical_text = "\n".join([
            f"- [{ctx['metadata'].get('source', 'Unknown')}] {ctx['chunk_id']}"
            for ctx in historical_context[:5]
        ])
        
        financials_text = "\n".join([
            f"- {k}: {v}" for k, v in customer_financials.items()
        ])
        
        return {
            "current": current_text or "No current regulatory updates",
            "historical": historical_text or "No historical data available",
            "financials": financials_text or "No financial data available"
        }
    
    def _extract_citations(self, analysis: str) -> List[str]:
        """Extract citations from analysis"""
        # Simple extraction - improve with regex patterns
        citations = []
        return citations
    
    def _update_memory(self, query: str, analysis: str):
        """Update agent memory to prevent forgetting"""
        self.memory[query] = analysis
        self.conversation_history.append({
            "query": query,
            "analysis": analysis
        })
        logger.info(f"Memory updated. Total memories: {len(self.memory)}")
    
    def recall_memory(self, query: str) -> str:
        """Recall relevant memories"""
        return self.memory.get(query, "")
