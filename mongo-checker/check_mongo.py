import os
import time
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

user = os.getenv("MONGO_USER", "root")
password = os.getenv("MONGO_PASS", "example")
host = os.getenv("MONGO_HOST", "mongodb")
port = int(os.getenv("MONGO_PORT", "27017"))

uri = f"mongodb://{user}:{password}@{host}:{port}/"

for attempt in range(1, 50):
    try:
        print(f"[Attempt {attempt}] Connecting to Mongo at {uri}")
        client = MongoClient(uri, serverSelectionTimeoutMS=2000)
        client.admin.command("ping")
        print("✅ MongoDB connection succeeded. The bird sings.")
        break
    except ConnectionFailure as e:
        print(f"❌ Connection failed: {e}")
        if attempt < 5:
            time.sleep(2)
        else:
            print("💀 MongoDB unreachable after 5 attempts. Canary is not singing.")


db_name = "events_db"
collection_name = "daily_events"

db = client[db_name]                # creates DB when first used
collection = db[collection_name]    # creates collection when first used

# Example documents
event_docs = [
    {"date": "2025-10-14", "type": "login", "user": "alice"},
    {"date": "2025-10-14", "type": "purchase", "user": "bob", "amount": 42.50},
]

result = collection.insert_many(event_docs)
print(f"Inserted {len(result.inserted_ids)} documents into {db_name}.{collection_name}")