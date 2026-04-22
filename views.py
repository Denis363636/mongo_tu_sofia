from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
                             QTableWidget, QTableWidgetItem, QHeaderView, QFrame,
                             QListWidget, QListWidgetItem)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from ui_base import ModernButton, Styles
from repository import EventRepository, UserRepository, InvitationRepository
from dialogs import create_add_event_dialog, create_edit_event_dialog, create_add_user_dialog, create_invite_dialog


def create_header(title, actions=None):
    header = QFrame()
    header.setStyleSheet("background-color: white; border-radius: 12px; padding: 5px;")
    layout = QHBoxLayout(header)
    layout.setContentsMargins(20, 10, 20, 10)
    
    title_label = QLabel(title)
    title_label.setFont(QFont("Arial", 18, QFont.Weight.Bold))
    title_label.setStyleSheet("color: " + Styles.TEXT_DARK + ";")
    layout.addWidget(title_label)
    
    if actions:
        layout.addStretch()
        for btn in actions:
            layout.addWidget(btn)
    else:
        layout.addStretch()
    
    return header


class EventsView(QWidget):
    def __init__(self, parent):
        super().__init__()
        self.parent = parent
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        
        add_btn = ModernButton("+ New Event", color=Styles.SUCCESS)
        add_btn.clicked.connect(lambda: create_add_event_dialog(parent))
        
        refresh_btn = ModernButton("Refresh", color=Styles.ACCENT)
        refresh_btn.clicked.connect(self.refresh)
        
        header = create_header("My Events", [refresh_btn, add_btn])
        self.layout.addWidget(header)
        
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["Title", "Date & Time", "Type", "Group", "Participants", "Actions"])
        
        header_style = (
            "QHeaderView::section {"
            "background-color: " + Styles.SIDEBAR_BG + ";"
            "color: white;"
            "padding: 10px;"
            "border: none;"
            "font-weight: bold;"
            "}"
        )
        self.table.horizontalHeader().setStyleSheet(header_style)
        
        table_style = (
            "QTableWidget {"
            "background-color: white;"
            "border: none;"
            "border-radius: 12px;"
            "gridline-color: #e0e0e0;"
            "color: #2c3e50;"
            "}"
            "QTableWidget::item {"
            "padding: 8px;"
            "color: #2c3e50;"
            "}"
            "QTableWidget::item:selected {"
            "background-color: " + Styles.ACCENT + ";"
            "color: white;"
            "}"
        )
        self.table.setStyleSheet(table_style)
        self.table.verticalHeader().setVisible(False)
        
        self.layout.addWidget(self.table)
        
        self.refresh()

    def refresh(self):
        self.table.setRowCount(0)
        
        event_repo = EventRepository()
        created_events = event_repo.get_by_creator(self.parent.current_user.email)
        invited_events = event_repo.get_invited_events(self.parent.current_user.email)
        
        all_events = {str(e._id): (e, "Creator") for e in created_events}
        for e in invited_events:
            if str(e._id) not in all_events:
                all_events[str(e._id)] = (e, "Invited")
        
        for event_id, (event, role) in all_events.items():
            row = self.table.rowCount()
            self.table.insertRow(row)
            
            date_str = event.date.strftime("%Y-%m-%d %H:%M") if event.date else "N/A"
            group = event.group_name or "-"
            participants = ", ".join(event.participants[:2]) if event.participants else "-"
            if event.participants and len(event.participants) > 2:
                participants += " (+" + str(len(event.participants)-2) + ")"
            
            icon = "🔵" if role == "Creator" else "🟢"
            self.table.setItem(row, 0, QTableWidgetItem(icon + " " + event.title))
            self.table.setItem(row, 1, QTableWidgetItem(date_str))
            self.table.setItem(row, 2, QTableWidgetItem(event.event_type))
            self.table.setItem(row, 3, QTableWidgetItem(group))
            self.table.setItem(row, 4, QTableWidgetItem(participants))
            
            btn_widget = QWidget()
            btn_layout = QHBoxLayout(btn_widget)
            btn_layout.setContentsMargins(5, 5, 5, 5)
            
            if role == "Creator":
                edit_btn = QPushButton("✏️")
                edit_btn.setFixedSize(30, 25)
                edit_btn.setStyleSheet("border: none; font-size: 12px;")
                edit_btn.clicked.connect(lambda _, eid=event_id: create_edit_event_dialog(self.parent, eid))
                btn_layout.addWidget(edit_btn)
                
                delete_btn = QPushButton("🗑️")
                delete_btn.setFixedSize(30, 25)
                delete_btn.setStyleSheet("border: none; font-size: 12px;")
                delete_btn.clicked.connect(lambda _, eid=event_id: self.delete_event(eid))
                btn_layout.addWidget(delete_btn)
            
            self.table.setCellWidget(row, 5, btn_widget)
        
        for i in range(5):
            self.table.horizontalHeader().setSectionResizeMode(i, QHeaderView.ResizeMode.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(5, QHeaderView.ResizeMode.Fixed)
        self.table.setColumnWidth(5, 70)

    def delete_event(self, event_id):
        from PyQt6.QtWidgets import QMessageBox
        reply = QMessageBox.question(self.parent, "Delete Event", 
                                      "Delete this event and all invitations?",
                                      QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.Yes:
            EventRepository.delete(event_id)
            self.refresh()
            QMessageBox.information(self.parent, "Success", "Event deleted!")


class InvitationsView(QWidget):
    def __init__(self, parent):
        super().__init__()
        self.parent = parent
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        
        refresh_btn = ModernButton("Refresh", color=Styles.ACCENT)
        refresh_btn.clicked.connect(self.refresh)
        
        header = create_header("Pending Invitations", [refresh_btn])
        self.layout.addWidget(header)
        
        self.list_widget = QListWidget()
        list_style = (
            "QListWidget {"
            "background-color: white;"
            "border: none;"
            "border-radius: 12px;"
            "}"
            "QListWidget::item {"
            "padding: 15px;"
            "border-bottom: 1px solid #eee;"
            "}"
        )
        self.list_widget.setStyleSheet(list_style)
        
        self.layout.addWidget(self.list_widget)
        
        self.refresh()

    def refresh(self):
        self.list_widget.clear()
        
        invitation_repo = InvitationRepository()
        event_repo = EventRepository()
        
        pending = invitation_repo.get_pending(self.parent.current_user.email)
        all_events = event_repo.get_all()
        events_dict = {str(e._id): e for e in all_events}
        
        if not pending:
            empty_label = QLabel("No pending invitations!")
            empty_label.setStyleSheet("color: #888; font-size: 16px; padding: 40px;")
            empty_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.list_widget.setItemWidget(QListWidgetItem(), empty_label)
        else:
            for inv in pending:
                event = events_dict.get(str(inv.event_id))
                if not event:
                    continue
                
                card = self.create_invitation_card(event, inv)
                item = QListWidgetItem()
                item.setSizeHint(card.sizeHint())
                self.list_widget.addItem(item)
                self.list_widget.setItemWidget(item, card)

    def create_invitation_card(self, event, invitation):
        from PyQt6.QtWidgets import QFrame, QVBoxLayout
        
        card = QFrame()
        card.setStyleSheet(
            "QFrame {"
            "background-color: white;"
            "border-radius: 10px;"
            "padding: 15px;"
            "}"
        )
        layout = QVBoxLayout(card)
        layout.setSpacing(5)
        
        title_row = QHBoxLayout()
        title = QLabel(event.title)
        title.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        title.setStyleSheet("color: #2c3e50;")
        title_row.addWidget(title)
        title_row.addStretch()
        
        from_label = QLabel("From: " + event.creator_email)
        from_label.setStyleSheet("color: #888; font-size: 12px;")
        title_row.addWidget(from_label)
        
        layout.addLayout(title_row)
        
        date_str = event.date.strftime("%Y-%m-%d %H:%M") if event.date else "N/A"
        info = QLabel(date_str + " | " + str(len(event.participants)) + " participants")
        info.setStyleSheet("color: #555; font-size: 13px;")
        layout.addWidget(info)
        
        if event.description:
            desc = QLabel(event.description[:100] + "..." if len(event.description) > 100 else event.description)
            desc.setStyleSheet("color: #555; font-size: 12px;")
            layout.addWidget(desc)
        
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        
        decline_btn = ModernButton("Decline", color="#e74c3c")
        decline_btn.clicked.connect(lambda: self.handle_invitation(invitation, "declined"))
        btn_layout.addWidget(decline_btn)
        
        accept_btn = ModernButton("Accept", color=Styles.SUCCESS)
        accept_btn.clicked.connect(lambda: self.handle_invitation(invitation, "accepted"))
        btn_layout.addWidget(accept_btn)
        
        layout.addLayout(btn_layout)
        layout.addSpacing(5)
        return card

    def handle_invitation(self, invitation, action):
        from PyQt6.QtWidgets import QMessageBox
        
        if action == "accepted":
            InvitationRepository.accept(invitation._id)
            QMessageBox.information(self.parent, "Success", "Invitation accepted!")
        else:
            InvitationRepository.decline(invitation._id)
            QMessageBox.information(self.parent, "Info", "Invitation declined.")
        self.refresh()


class UsersView(QWidget):
    def __init__(self, parent):
        super().__init__()
        self.parent = parent
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        
        add_btn = ModernButton("+ Add User", color=Styles.SUCCESS)
        add_btn.clicked.connect(lambda: create_add_user_dialog(parent))
        
        refresh_btn = ModernButton("Refresh", color=Styles.ACCENT)
        refresh_btn.clicked.connect(self.refresh)
        
        header = create_header("Users", [refresh_btn, add_btn])
        self.layout.addWidget(header)
        
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Name", "Surname", "Email", "Actions"])
        
        header_style = (
            "QHeaderView::section {"
            "background-color: " + Styles.SIDEBAR_BG + ";"
            "color: white;"
            "padding: 10px;"
            "border: none;"
            "font-weight: bold;"
            "}"
        )
        self.table.horizontalHeader().setStyleSheet(header_style)
        
        table_style = (
            "QTableWidget {"
            "background-color: white;"
            "border: none;"
            "border-radius: 12px;"
            "color: #2c3e50;"
            "}"
            "QTableWidget::item {"
            "padding: 8px;"
            "color: #2c3e50;"
            "}"
        )
        self.table.setStyleSheet(table_style)
        self.table.verticalHeader().setVisible(False)
        
        self.layout.addWidget(self.table)
        
        self.refresh()

    def refresh(self):
        self.table.setRowCount(0)
        
        users = UserRepository.get_all()
        for user in users:
            row = self.table.rowCount()
            self.table.insertRow(row)
            
            self.table.setItem(row, 0, QTableWidgetItem("👤 " + user.name))
            self.table.setItem(row, 1, QTableWidgetItem(user.surname))
            self.table.setItem(row, 2, QTableWidgetItem(user.email))
            
            btn_widget = QWidget()
            btn_layout = QHBoxLayout(btn_widget)
            
            if str(user._id) != str(self.parent.current_user._id):
                msg_btn = QPushButton("📩 Invite")
                msg_btn.setFixedSize(70, 25)
                msg_btn.setStyleSheet("border: none; font-size: 11px;")
                msg_btn.clicked.connect(lambda _, uid=str(user._id): create_invite_dialog(self.parent, uid))
                btn_layout.addWidget(msg_btn)
            
            self.table.setCellWidget(row, 3, btn_widget)
        
        for i in range(3):
            self.table.horizontalHeader().setSectionResizeMode(i, QHeaderView.ResizeMode.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeMode.Fixed)
        self.table.setColumnWidth(3, 60)
