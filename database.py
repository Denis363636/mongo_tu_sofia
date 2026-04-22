from pymongo import MongoClient
from config import MONGO_URI, DATABASE_NAME

client = MongoClient(MONGO_URI)
db = client[DATABASE_NAME]

events_collection = db["events"]
users_collection = db["users"]
invitations_collection = db["invitations"]

def init_database():
    events_collection.create_index("date")
    events_collection.create_index("event_type")
    events_collection.create_index("created_at")
    events_collection.create_index("creator_email")
    events_collection.create_index("participants")
    
    users_collection.create_index("email", unique=True)
    
    invitations_collection.create_index("event_id")
    invitations_collection.create_index("invitee_email")
    invitations_collection.create_index([("invitee_email", 1), ("event_id", 1)], unique=True)
