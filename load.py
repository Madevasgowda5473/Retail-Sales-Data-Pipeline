from __future__ import annotations

from typing import Any

from pymongo import MongoClient
from pymongo.errors import PyMongoError


MONGO_URI = "mongodb://localhost:27017/"
DATABASE_NAME = "retail_sales"
COLLECTION_NAME = "transactions"


def connect_to_mongo(uri: str = MONGO_URI) -> MongoClient:
    """Create a MongoDB client connection."""
    return MongoClient(uri)


def load_to_mongo(data: list[dict[str, Any]], uri: str = MONGO_URI,
                  db_name: str = DATABASE_NAME, collection_name: str = COLLECTION_NAME) -> dict[str, Any]:
    """Insert transformed records into MongoDB if the service is reachable."""
    client = connect_to_mongo(uri)
    db = client[db_name]
    collection = db[collection_name]

    try:
        result = collection.insert_many(data)
        return {
            "status": "success",
            "inserted_count": len(result.inserted_ids),
            "db": db_name,
            "collection": collection_name,
        }
    except PyMongoError as exc:
        return {
            "status": "warning",
            "message": f"MongoDB insert failed: {exc}",
            "db": db_name,
            "collection": collection_name,
        }
