from motor.motor_asyncio import AsyncIOMotorClient
import os

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
MONGO_DB = os.getenv("MONGO_DB", "mongo_db")

client: AsyncIOMotorClient | None = None
db = None


def get_client():
    global client, db
    if client is None:
        client = AsyncIOMotorClient(MONGO_URI)
        db = client[MONGO_DB]
    return client

def get_db():
    global db
    if db is None:
        get_client()
    return db