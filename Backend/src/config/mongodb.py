"""MongoDB connection and database initialization"""
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from src.config.settings import settings
import logging

logger = logging.getLogger(__name__)

# Global database instance
_db: AsyncIOMotorDatabase = None


async def connect_db():
    """Connect to MongoDB"""
    global _db
    try:
        client = AsyncIOMotorClient(settings.MONGODB_URL)
        await client.admin.command('ping')
        _db = client[settings.MONGODB_DB_NAME]
        logger.info(f"Connected to MongoDB: {settings.MONGODB_DB_NAME}")
        
        # Create indexes
        await create_indexes()
    except Exception as e:
        logger.error(f"Failed to connect to MongoDB: {e}")
        raise


async def disconnect_db():
    """Disconnect from MongoDB"""
    global _db
    if _db:
        _db.client.close()
        logger.info("Disconnected from MongoDB")


async def create_indexes():
    """Create necessary MongoDB indexes"""
    global _db
    if _db is None:
        return
    
    try:
        # Metadata collection indexes
        await _db.metadata.create_index([("source", 1), ("date", 1)])
        await _db.metadata.create_index([("domain", 1)])
        await _db.metadata.create_index([("chunk_hash", 1)])
        
        # Query results collection indexes
        await _db.query_results.create_index([("customer_id", 1)])
        await _db.query_results.create_index([("timestamp", 1)])
        
        # Memory collection indexes
        await _db.memory.create_index([("agent_id", 1)])
        await _db.memory.create_index([("created_at", 1)])
        
        # Drift records collection indexes
        await _db.drift_records.create_index([("timestamp", 1)])
        await _db.drift_records.create_index([("metric", 1)])
        
        logger.info("MongoDB indexes created successfully")
    except Exception as e:
        logger.error(f"Failed to create indexes: {e}")


def get_db() -> AsyncIOMotorDatabase:
    """Get MongoDB database instance"""
    if _db is None:
        raise RuntimeError("Database not initialized. Call connect_db() first.")
    return _db
