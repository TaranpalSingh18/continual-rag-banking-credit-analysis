"""External data sources fetcher for regulatory, financial, and market data"""

import httpx
import asyncio
from typing import List, Dict, Any
from datetime import datetime
from src.config.settings import settings
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class DataFetcher:
    """Fetch data from multiple external APIs"""
    
    def __init__(self):
        self.rbi_base = settings.RBI_API_BASE
        self.sebi_base = settings.SEBI_API_BASE
        self.nse_base = settings.NSE_API_BASE
        
    async def fetch_regulatory_updates(self) -> List[Dict[str, Any]]:
        """Fetch latest RBI/SEBI circulars and regulations"""
        try:
            async with httpx.AsyncClient() as client:
                # Example: Fetch from RBI API
                response = await client.get(
                    f"{self.rbi_base}/circulars/latest",
                    timeout=30.0
                )
                response.raise_for_status()
                
                updates = response.json()
                logger.info(f"Fetched {len(updates)} regulatory updates")
                return updates
        except Exception as e:
            logger.error(f"Failed to fetch regulatory updates: {e}")
            return []
    
    async def fetch_customer_financials(self, customer_id: str) -> Dict[str, Any]:
        """Fetch customer financial data"""
        try:
            # Mock implementation - integrate with actual banking APIs
            financials = {
                "customer_id": customer_id,
                "loan_amount": 5000000,
                "monthly_income": 150000,
                "credit_score": 750,
                "outstanding_balance": 2500000,
                "payment_history": "Good",
                "last_updated": datetime.now().isoformat()
            }
            logger.info(f"Fetched financials for customer {customer_id}")
            return financials
        except Exception as e:
            logger.error(f"Failed to fetch customer financials: {e}")
            return {}
    
    async def fetch_market_reports(self) -> List[Dict[str, Any]]:
        """Fetch market reports from NSE/BSE"""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.nse_base}/market-data/indices",
                    timeout=30.0
                )
                response.raise_for_status()
                
                reports = response.json()
                logger.info(f"Fetched market reports")
                return reports
        except Exception as e:
            logger.error(f"Failed to fetch market reports: {e}")
            return []
    
    async def fetch_all(self) -> Dict[str, Any]:
        """Fetch all data sources concurrently"""
        try:
            results = await asyncio.gather(
                self.fetch_regulatory_updates(),
                self.fetch_market_reports(),
                return_exceptions=True
            )
            
            return {
                "regulatory_updates": results[0] if not isinstance(results[0], Exception) else [],
                "market_reports": results[1] if not isinstance(results[1], Exception) else [],
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            logger.error(f"Error fetching all data: {e}")
            return {}
