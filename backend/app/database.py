import os

from dotenv import load_dotenv
from pymongo import AsyncMongoClient

load_dotenv()

client = AsyncMongoClient(
    os.getenv("MONGO_URI")
)

database = client[
    os.getenv("MONGO_DB", "instagram_ai")
]

messages_collection = database["messages"]
users_collection = database["instagram_users"]