from database import events_collection, users_collection, invitations_collection
from models import Event, User, Invitation
from bson import ObjectId
from datetime import datetime

class EventRepository:
    @staticmethod
    def create(event):
        event_id = events_collection.insert_one(event.to_dict()).inserted_id
        
        InvitationRepository.create_invitations(event_id, event.participants, event.creator_email)
        
        return event_id

    @staticmethod
    def get_all():
        return [Event.from_dict(e) for e in events_collection.find().sort("date", 1)]

    @staticmethod
    def get_by_creator(creator_email):
        return [Event.from_dict(e) for e in 
                events_collection.find({"creator_email": creator_email.lower()}).sort("date", 1)]

    @staticmethod
    def get_invited_events(email):
        accepted_invitations = invitations_collection.find({
            "invitee_email": email.lower(),
            "status": "accepted"
        })
        event_ids = [inv["event_id"] for inv in accepted_invitations]
        return [Event.from_dict(e) for e in 
                events_collection.find({"_id": {"$in": event_ids}}).sort("date", 1)]

    @staticmethod
    def get_pending_invitations(email):
        return [Invitation.from_dict(i) for i in 
                invitations_collection.find({"invitee_email": email.lower(), "status": "pending"})]

    @staticmethod
    def get_by_type(event_type):
        return [Event.from_dict(e) for e in events_collection.find({"event_type": event_type}).sort("date", 1)]

    @staticmethod
    def get_upcoming(limit=10):
        return [Event.from_dict(e) for e in 
                events_collection.find({"date": {"$gte": datetime.utcnow()}}).sort("date", 1).limit(limit)]

    @staticmethod
    def update(event_id, updates):
        events_collection.update_one({"_id": ObjectId(event_id)}, {"$set": updates})

    @staticmethod
    def delete(event_id):
        events_collection.delete_one({"_id": ObjectId(event_id)})
        invitations_collection.delete_many({"event_id": ObjectId(event_id)})

    @staticmethod
    def search(query):
        return [Event.from_dict(e) for e in events_collection.find(
            {"$or": [{"title": {"$regex": query, "$options": "i"}}, 
                     {"description": {"$regex": query, "$options": "i"}}]}
        )]


class UserRepository:
    @staticmethod
    def create(user):
        return users_collection.insert_one(user.to_dict()).inserted_id

    @staticmethod
    def get_by_email(email):
        user_data = users_collection.find_one({"email": email.lower().strip()})
        return User.from_dict(user_data) if user_data else None

    @staticmethod
    def get_by_id(user_id):
        user_data = users_collection.find_one({"_id": ObjectId(user_id)})
        return User.from_dict(user_data) if user_data else None

    @staticmethod
    def get_all():
        return [User.from_dict(u) for u in users_collection.find().sort("surname", 1)]

    @staticmethod
    def exists(email):
        return users_collection.find_one({"email": email.lower().strip()}) is not None

    @staticmethod
    def update(user_id, updates):
        users_collection.update_one({"_id": ObjectId(user_id)}, {"$set": updates})

    @staticmethod
    def delete(user_id):
        users_collection.delete_one({"_id": ObjectId(user_id)})


class InvitationRepository:
    @staticmethod
    def create_invitations(event_id, participants_emails, creator_email):
        invitations = []
        for email in participants_emails:
            if email.lower().strip() != creator_email.lower().strip():
                invitation = Invitation(
                    event_id=event_id,
                    invitee_email=email,
                    status="pending"
                )
                invitations.append(invitation.to_dict())
        
        if invitations:
            invitations_collection.insert_many(invitations)

    @staticmethod
    def accept(invitation_id):
        invitations_collection.update_one(
            {"_id": ObjectId(invitation_id)},
            {"$set": {"status": "accepted"}}
        )

    @staticmethod
    def decline(invitation_id):
        invitations_collection.update_one(
            {"_id": ObjectId(invitation_id)},
            {"$set": {"status": "declined"}}
        )

    @staticmethod
    def get_by_email(email):
        return [Invitation.from_dict(i) for i in 
                invitations_collection.find({"invitee_email": email.lower()})]

    @staticmethod
    def get_pending(email):
        return [Invitation.from_dict(i) for i in 
                invitations_collection.find({"invitee_email": email.lower(), "status": "pending"})]
