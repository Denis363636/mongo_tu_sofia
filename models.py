from datetime import datetime
from bson import ObjectId

class User:
    def __init__(self, name, surname, email, _id=None, created_at=None):
        self._id = _id or ObjectId()
        self.name = name
        self.surname = surname
        self.email = email.lower().strip()
        self.created_at = created_at or datetime.utcnow()

    def to_dict(self):
        return {
            "_id": self._id,
            "name": self.name,
            "surname": self.surname,
            "email": self.email,
            "created_at": self.created_at
        }

    @staticmethod
    def from_dict(data):
        return User(
            _id=data.get("_id"),
            name=data.get("name"),
            surname=data.get("surname"),
            email=data.get("email"),
            created_at=data.get("created_at")
        )

    @property
    def full_name(self):
        return f"{self.name} {self.surname}"


class Event:
    def __init__(self, title, description, date, creator_email, event_type="personal", 
                 group_name=None, participants=None, _id=None, created_at=None):
        self._id = _id or ObjectId()
        self.title = title
        self.description = description
        self.date = date
        self.creator_email = creator_email.lower().strip()
        self.event_type = event_type
        self.group_name = group_name
        self.participants = [p.lower().strip() for p in (participants or [])]
        self.created_at = created_at or datetime.utcnow()

    def to_dict(self):
        return {
            "_id": self._id,
            "title": self.title,
            "description": self.description,
            "date": self.date,
            "creator_email": self.creator_email,
            "event_type": self.event_type,
            "group_name": self.group_name,
            "participants": self.participants,
            "created_at": self.created_at
        }

    @staticmethod
    def from_dict(data):
        return Event(
            _id=data.get("_id"),
            title=data.get("title"),
            description=data.get("description"),
            date=data.get("date"),
            creator_email=data.get("creator_email"),
            event_type=data.get("event_type", "personal"),
            group_name=data.get("group_name"),
            participants=data.get("participants", []),
            created_at=data.get("created_at")
        )


class Invitation:
    def __init__(self, event_id, invitee_email, status="pending", _id=None, created_at=None):
        self._id = _id or ObjectId()
        self.event_id = event_id
        self.invitee_email = invitee_email.lower().strip()
        self.status = status
        self.created_at = created_at or datetime.utcnow()

    def to_dict(self):
        return {
            "_id": self._id,
            "event_id": self.event_id,
            "invitee_email": self.invitee_email,
            "status": self.status,
            "created_at": self.created_at
        }

    @staticmethod
    def from_dict(data):
        return Invitation(
            _id=data.get("_id"),
            event_id=data.get("event_id"),
            invitee_email=data.get("invitee_email"),
            status=data.get("status", "pending"),
            created_at=data.get("created_at")
        )
