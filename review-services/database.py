from pymongo import MongoClient
import os
import time

MONGO_URI = os.environ["MONGO_URI"]

def connect_with_retry():
    retries = 5
    while retries > 0:
        try:
            client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
            client.admin.command("ping")
            print("✅ MongoDB connected")
            return client
        except Exception as e:
            print(f"❌ MongoDB error: {e}")
            retries -= 1
            time.sleep(5)

    raise Exception("MongoDB connection failed")

client = connect_with_retry()
db = client["reviewdb"]
reviews_collection = db["reviews"]