# Event Planner Application - Technical Documentation

## Overview
A Python GUI event planner application with MongoDB backend. Features user management with automatic event sharing - when John creates an event and adds Bill as a participant, Bill automatically receives an invitation and can add it to their calendar.

## Project Structure

```
BD/
├── main.py           - Entry point (combines all modules)
├── main_window.py    - Main window with sidebar navigation
├── login_window.py   - Login and Create Account dialogs
├── views.py          - EventsView, InvitationsView, UsersView
├── dialogs.py        - All dialog functions (add/edit event, add user, invite)
├── ui_base.py        - Styles class and ModernButton
├── config.py        - Configuration settings
├── database.py       - MongoDB connection setup
├── models.py         - Data models (User, Event, Invitation)
├── repository.py     - Database operations layer
├── requirements.txt  - Python dependencies
├── run.bat           - Windows launcher
└── README.md         - This documentation
```

## Module Connections

```
┌─────────────────────────────────────────────────────────────────────┐
│                            main.py                                   │
│                    (Entry point, combines all)                       │
└──────────────────────────────┬──────────────────────────────────────┘
                               │
         ┌─────────────────────┼─────────────────────┐
         ▼                     ▼                     ▼
┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
│  login_window   │  │  main_window   │  │     views       │
│                 │  │                │  │                 │
│ - LoginDialog   │  │ - EventPlanner │  │ - EventsView    │
│ - CreateAcct   │  │   App          │  │ - Invitations   │
└─────────────────┘  └───────┬────────┘  │   View          │
                             │            │ - UsersView     │
                             │            └─────────────────┘
                             │
              ┌──────────────┴──────────────┐
              │         dialogs              │
              │                              │
              │ - create_add_event_dialog    │
              │ - create_edit_event_dialog   │
              │ - create_add_user_dialog     │
              │ - create_invite_dialog      │
              └──────────────┬──────────────┘
                             │
         ┌───────────────────┼───────────────────┐
         ▼                   ▼                   ▼
   ┌──────────┐       ┌──────────┐       ┌──────────────┐
   │   User   │       │  Event   │       │ Invitation   │
   │  Model   │       │  Model   │       │   Model      │
   └──────────┘       └──────────┘       └──────────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │    MongoDB      │
                    └─────────────────┘
```

## File Descriptions

### main.py
Entry point. Initializes database, shows login dialog, then launches main window.

### main_window.py
- `EventPlannerApp`: Main window class with sidebar navigation
- Handles view switching between Events, Invitations, Users

### login_window.py
- `LoginDialog`: Email-based login with validation
- `create_account()`: Opens account creation dialog

### views.py
- `EventsView`: Table showing user's created and invited events
- `InvitationsView`: Cards for pending invitations with Accept/Decline
- `UsersView`: Table of all users with invite button
- `create_header()`: Helper for view headers with action buttons

### dialogs.py
- `create_add_event_dialog()`: Form to create new event
- `create_edit_event_dialog()`: Form to edit existing event
- `create_add_user_dialog()`: Form to add new user
- `create_invite_dialog()`: Dialog to invite user to an event

### ui_base.py
- `Styles`: Color constants for UI theming
- `ModernButton`: Custom styled button widget

## Data Models

### User
```python
name: str          # First name
surname: str       # Last name
email: str         # Unique email address
created_at: datetime
```

### Event
```python
title: str              # Event title
description: str        # Event description
date: datetime          # Event date/time
creator_email: str      # Creator's email
event_type: str         # "personal" or "group"
group_name: str|None    # Group identifier
participants: list      # List of participant emails
created_at: datetime
```

### Invitation
```python
event_id: ObjectId      # Reference to event
invitee_email: str      # Invited user's email
status: str             # "pending", "accepted", "declined"
created_at: datetime
```

## Repository Classes

### EventRepository
- `create(event)`: Creates event + auto-creates invitations
- `get_all()`: All events sorted by date
- `get_by_creator(email)`: Events created by user
- `get_invited_events(email)`: Accepted invitations for user
- `update/delete`: Modify or remove events

### UserRepository
- `create(user)`: Add new user
- `get_by_email(email)`: Find user by email
- `get_all()`: List all users
- `exists(email)`: Check if user exists

### InvitationRepository
- `create_invitations(event_id, emails, creator)`: Auto-create invitations
- `accept/decline`: Respond to invitation
- `get_pending(email)`: Pending invitations for user

## Automatic Event Sharing Flow

```
1. User A creates event with User B as participant
   ↓
2. System checks if User B exists in database
   ↓
3. If not exists → Prompt to create User B automatically
   ↓
4. Create Invitation record for User B (status: pending)
   ↓
5. User B logs in → Sees invitation
   ↓
6. User B accepts → Event appears in their calendar
```

## Running the Application

```bash
# Install dependencies
pip install -r requirements.txt

# Run (uses venv on Windows)
run.bat
# or
python main.py
```

## Dependencies
- **PyQt6**: GUI framework
- **pymongo**: MongoDB driver

## MongoDB Collections

### users
```json
{"name": "John", "surname": "Doe", "email": "john@email.com", "created_at": ISODate()}
```

### events
```json
{
  "title": "Team Meeting",
  "description": "Weekly sync",
  "date": ISODate("2026-04-15T10:00:00Z"),
  "creator_email": "john@email.com",
  "event_type": "group",
  "group_name": "Engineering",
  "participants": ["bill@email.com", "alice@email.com"],
  "created_at": ISODate()
}
```

### invitations
```json
{"event_id": ObjectId, "invitee_email": "bill@email.com", "status": "pending", "created_at": ISODate()}
```

## Indexes
- `users.email` (unique)
- `events.date`, `events.event_type`, `events.creator_email`, `events.participants`
- `invitations.event_id`, `invitations.invitee_email`
