import datetime
from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, 
                             QTextEdit, QComboBox, QPushButton, QMessageBox,
                             QDateEdit, QTimeEdit)
from PyQt6.QtCore import QDate, QTime
from bson import ObjectId
from models import Event, User
from repository import EventRepository, UserRepository, InvitationRepository


def create_add_user_dialog(parent):
    dialog = QDialog(parent)
    dialog.setWindowTitle("Add User")
    dialog.setFixedSize(320, 220)
    dialog.setModal(True)
    
    layout = QVBoxLayout(dialog)
    layout.setSpacing(10)
    
    layout.addWidget(QLabel("Name"))
    name_input = QLineEdit()
    layout.addWidget(name_input)
    
    layout.addWidget(QLabel("Surname"))
    surname_input = QLineEdit()
    layout.addWidget(surname_input)
    
    layout.addWidget(QLabel("Email"))
    email_input = QLineEdit()
    layout.addWidget(email_input)
    
    layout.addStretch()
    
    btn = QPushButton("Create User")
    btn.clicked.connect(lambda: _save_add_user(dialog, name_input, surname_input, email_input, parent))
    layout.addWidget(btn)
    
    dialog.setStyleSheet("""
        QDialog { background-color: #f0f0f0; }
        QLabel { color: black; }
        QPushButton { background-color: #2c3e50; color: white; padding: 8px 16px; border: none; }
        QPushButton:hover { background-color: #34495e; }
    """)
    dialog.exec()


def _save_add_user(dialog, name_input, surname_input, email_input, parent):
    name = name_input.text().strip()
    surname = surname_input.text().strip()
    email = email_input.text().strip()
    
    if not all([name, surname, email]) or "@" not in email:
        QMessageBox.warning(dialog, "Error", "All fields required with valid email")
        return
    
    if UserRepository.exists(email):
        QMessageBox.warning(dialog, "Error", "User exists")
        return
    
    UserRepository.create(User(name=name, surname=surname, email=email))
    dialog.accept()
    parent.show_users()
    QMessageBox.information(parent, "Success", "User created!")


def create_add_event_dialog(parent):
    dialog = QDialog(parent)
    dialog.setWindowTitle("Create Event")
    dialog.setFixedSize(400, 480)
    dialog.setModal(True)
    
    layout = QVBoxLayout(dialog)
    layout.setSpacing(10)
    
    layout.addWidget(QLabel("Title"))
    title_input = QLineEdit()
    layout.addWidget(title_input)
    
    layout.addWidget(QLabel("Description"))
    desc_text = QTextEdit()
    desc_text.setFixedHeight(50)
    layout.addWidget(desc_text)
    
    layout.addWidget(QLabel("Date"))
    date_edit = QDateEdit()
    date_edit.setDate(QDate.currentDate())
    date_edit.setCalendarPopup(True)
    layout.addWidget(date_edit)
    
    layout.addWidget(QLabel("Time"))
    time_edit = QTimeEdit()
    time_edit.setTime(QTime(12, 0))
    layout.addWidget(time_edit)
    
    layout.addWidget(QLabel("Type"))
    type_combo = QComboBox()
    type_combo.addItems(["personal", "group"])
    layout.addWidget(type_combo)
    
    layout.addWidget(QLabel("Group Name"))
    group_input = QLineEdit()
    layout.addWidget(group_input)
    
    layout.addWidget(QLabel("Participants (emails)"))
    participants_input = QLineEdit()
    layout.addWidget(participants_input)
    
    layout.addStretch()
    
    btn = QPushButton("Create Event")
    btn.clicked.connect(lambda: _save_add_event(
        dialog, parent, title_input, desc_text, date_edit, time_edit,
        type_combo, group_input, participants_input
    ))
    layout.addWidget(btn)
    
    dialog.setStyleSheet("""
        QDialog { background-color: #f0f0f0; }
        QLabel { color: black; }
        QPushButton { background-color: #2c3e50; color: white; padding: 8px 16px; border: none; }
        QPushButton:hover { background-color: #34495e; }
    """)
    dialog.exec()


def _save_add_event(dialog, parent, title_input, desc_text, date_edit, time_edit, type_combo, group_input, participants_input):
    title = title_input.text().strip()
    if not title:
        QMessageBox.warning(dialog, "Error", "Title required")
        return
    
    qdate = date_edit.date()
    qtime = time_edit.time()
    event_date = datetime.datetime(qdate.year(), qdate.month(), qdate.day(), 
                                  qtime.hour(), qtime.minute())
    
    participants = [p.strip() for p in participants_input.text().split(",") if p.strip() and "@" in p]
    
    event = Event(
        title=title,
        description=desc_text.toPlainText().strip(),
        date=event_date,
        creator_email=parent.current_user.email,
        event_type=type_combo.currentText(),
        group_name=group_input.text().strip() or None,
        participants=participants
    )
    
    existing_users = [u.email for u in UserRepository.get_all()]
    new_participants = [p for p in participants if p not in existing_users]
    
    EventRepository.create(event)
    
    if new_participants:
        msg = QMessageBox(dialog)
        msg.setWindowTitle("Create Users?")
        msg.setText(f"Users not found: {', '.join(new_participants)}\n\nCreate these users automatically?")
        msg.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if msg.exec() == QMessageBox.StandardButton.Yes:
            for email in new_participants:
                name = email.split("@")[0]
                UserRepository.create(User(name=name.title(), surname="", email=email))
    
    dialog.accept()
    parent.show_my_events()
    QMessageBox.information(parent, "Success", "Event created!")


def create_edit_event_dialog(parent, event_id):
    event_repo = EventRepository()
    events = event_repo.get_all()
    event = next((e for e in events if str(e._id) == event_id), None)
    
    if not event:
        return
    
    dialog = QDialog(parent)
    dialog.setWindowTitle("Edit Event")
    dialog.setFixedSize(400, 480)
    dialog.setModal(True)
    
    layout = QVBoxLayout(dialog)
    layout.setSpacing(10)
    
    layout.addWidget(QLabel("Title"))
    title_input = QLineEdit()
    title_input.setText(event.title)
    layout.addWidget(title_input)
    
    layout.addWidget(QLabel("Description"))
    desc_text = QTextEdit()
    desc_text.setText(event.description or "")
    desc_text.setFixedHeight(50)
    layout.addWidget(desc_text)
    
    layout.addWidget(QLabel("Date"))
    date_edit = QDateEdit()
    if event.date:
        date_edit.setDate(QDate(event.date.year, event.date.month, event.date.day))
    date_edit.setCalendarPopup(True)
    layout.addWidget(date_edit)
    
    layout.addWidget(QLabel("Time"))
    time_edit = QTimeEdit()
    if event.date:
        time_edit.setTime(QTime(event.date.hour, event.date.minute))
    layout.addWidget(time_edit)
    
    layout.addWidget(QLabel("Type"))
    type_combo = QComboBox()
    type_combo.addItems(["personal", "group"])
    type_combo.setCurrentText(event.event_type)
    layout.addWidget(type_combo)
    
    layout.addWidget(QLabel("Group Name"))
    group_input = QLineEdit()
    group_input.setText(event.group_name or "")
    layout.addWidget(group_input)
    
    layout.addWidget(QLabel("Participants"))
    participants_input = QLineEdit()
    participants_input.setText(", ".join(event.participants) if event.participants else "")
    layout.addWidget(participants_input)
    
    layout.addStretch()
    
    btn = QPushButton("Save Changes")
    btn.clicked.connect(lambda: _save_edit_event(
        dialog, parent, event_id, title_input, desc_text, date_edit, time_edit,
        type_combo, group_input, participants_input
    ))
    layout.addWidget(btn)
    
    dialog.setStyleSheet("""
        QDialog { background-color: #f0f0f0; }
        QLabel { color: black; }
        QPushButton { background-color: #2c3e50; color: white; padding: 8px 16px; border: none; }
        QPushButton:hover { background-color: #34495e; }
    """)
    dialog.exec()


def _save_edit_event(dialog, parent, event_id, title_input, desc_text, date_edit, time_edit, type_combo, group_input, participants_input):
    title = title_input.text().strip()
    if not title:
        QMessageBox.warning(dialog, "Error", "Title required")
        return
    
    qdate = date_edit.date()
    qtime = time_edit.time()
    event_date = datetime.datetime(qdate.year(), qdate.month(), qdate.day(), 
                                  qtime.hour(), qtime.minute())
    
    participants = [p.strip() for p in participants_input.text().split(",") if p.strip()]
    
    updates = {
        "title": title,
        "description": desc_text.toPlainText().strip(),
        "date": event_date,
        "event_type": type_combo.currentText(),
        "group_name": group_input.text().strip() or None,
        "participants": participants
    }
    
    EventRepository.update(event_id, updates)
    
    dialog.accept()
    parent.show_my_events()
    QMessageBox.information(parent, "Success", "Event updated!")


def create_invite_dialog(parent, user_id):
    user_repo = UserRepository()
    event_repo = EventRepository()
    
    user = user_repo.get_by_id(user_id)
    if not user:
        return
    
    dialog = QDialog(parent)
    dialog.setWindowTitle(f"Invite {user.full_name}")
    dialog.setFixedSize(350, 130)
    dialog.setModal(True)
    
    layout = QVBoxLayout(dialog)
    layout.setSpacing(10)
    
    layout.addWidget(QLabel(f"Select event to invite {user.name}"))
    
    event_combo = QComboBox()
    my_events = event_repo.get_by_creator(parent.current_user.email)
    for e in my_events:
        event_combo.addItem(e.title, str(e._id))
    layout.addWidget(event_combo)
    
    btn = QPushButton("Send Invitation")
    btn.clicked.connect(lambda: _send_invitation(dialog, parent, event_combo, user))
    layout.addWidget(btn)
    
    dialog.setStyleSheet("""
        QDialog { background-color: #f0f0f0; }
        QLabel { color: black; }
        QPushButton { background-color: #2c3e50; color: white; padding: 8px 16px; border: none; }
        QPushButton:hover { background-color: #34495e; }
    """)
    dialog.exec()


def _send_invitation(dialog, parent, event_combo, user):
    event_id = event_combo.currentData()
    if not event_id:
        return
    
    existing = InvitationRepository.get_by_email(user.email)
    if any(str(inv.event_id) == event_id for inv in existing):
        QMessageBox.warning(dialog, "Info", "User already invited to this event")
        return
    
    InvitationRepository.create_invitations(
        ObjectId(event_id), 
        [user.email], 
        parent.current_user.email
    )
    
    InvitationRepository.accept(
        InvitationRepository.get_by_email(user.email)[-1]._id
    )
    
    dialog.accept()
    QMessageBox.information(parent, "Success", f"Invited {user.name} to event!")
