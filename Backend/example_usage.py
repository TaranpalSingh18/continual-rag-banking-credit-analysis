"""
Example script to test the RAG pipeline
Run this after setting up the backend
"""

import asyncio
from src.api.pipeline import RAGPipeline
from src.evaluation.retention_tester import RetentionTester
from src.evaluation.drift_monitor import DriftMonitor


async def main():
    print("Initializing RAG Pipeline...")
    pipeline = RAGPipeline()
    
    # Example documents to ingest
    documents = {
        "RBI_Circular_2024": """
            RBI CIRCULAR: Latest Guidelines on Credit Risk Management
            Date: January 2024
            Version: 1.0
            
            Banks must ensure minimum capital adequacy ratio of 11.5% 
            for Tier 1 and maintain NPA levels below 2.5%.
            This guideline supersedes the previous 2023 circular.
        """,
        "Customer_Financials": """
            Customer: CUST123
            Loan Amount: 5,000,000 INR
            Monthly Income: 150,000 INR
            Existing Balance: 2,500,000 INR
            Credit Score: 750
            Payment History: 100% on time
        """,
        "Market_Report": """
            NSE Report - Banking Sector Analysis
            Date: January 15, 2024
            Overall Sector Health: STRONG
            Interest Rate Environment: Stable
            Liquidity: Abundant
        """
    }
    
    # Ingest documents
    print("\n1. Ingesting documents...")
    ingest_stats = await pipeline.ingest_and_index(documents)
    print(f"   Ingestion Stats: {ingest_stats}")
    
    # Process a query
    print("\n2. Processing credit analysis query...")
    query = "What is the current RBI guideline for NPA classification?"
    result = await pipeline.process_query(query)
    print(f"   Analysis: {result['analysis'][:200]}...")
    
    # Setup retention testing
    print("\n3. Setting up retention testing...")
    retention_tester = RetentionTester()
    baseline_answers = {
        "What is the current RBI guideline for NPA classification?": 
            "NPA levels should be maintained below 2.5%"
    }
    retention_tester.set_baseline(baseline_answers)
    
    # Setup drift monitoring
    print("\n4. Setting up drift monitoring...")
    drift_monitor = DriftMonitor()
    drift_monitor.record_output(
        query=query,
        analysis=result['analysis'],
        confidence=0.95,
        recommendation="APPROVE",
        sources_count=3
    )
    
    print("\n✅ Example pipeline test completed successfully!")
    print("   - Documents ingested")
    print("   - Credit analysis performed")
    print("   - Memory stored")
    print("   - Evaluation frameworks initialized")


if __name__ == "__main__":
    asyncio.run(main())
