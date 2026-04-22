from PyQt6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFrame
from PyQt6.QtCore import QTimer, Qt
from ui_base import Styles
from views import EventsView, InvitationsView, UsersView
from repository import EventRepository, UserRepository, InvitationRepository


class EventPlannerApp(QMainWindow):
    def __init__(self, current_user):
        super().__init__()
        self.current_user = current_user
        self.event_repo = EventRepository()
        self.user_repo = UserRepository()
        self.invitation_repo = InvitationRepository()
        
        self.setWindowTitle("Event Planner - " + current_user.full_name)
        self.setGeometry(100, 100, 1200, 700)
        
        self.setup_ui()
        self.start_auto_refresh()

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        self.sidebar = self.create_sidebar()
        main_layout.addWidget(self.sidebar)
        
        self.content_area = QWidget()
        self.content_area.setStyleSheet("background-color: #f5f6fa;")
        self.content_layout = QVBoxLayout(self.content_area)
        self.content_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.addWidget(self.content_area, 1)
        
        self.show_my_events()

    def create_sidebar(self):
        sidebar = QFrame()
        sidebar.setFixedWidth(220)
        sidebar.setStyleSheet("background-color: " + Styles.SIDEBAR_BG + ";")
        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(15, 20, 15, 20)
        
        user_label = QLabel("👤 " + self.current_user.full_name)
        user_label.setStyleSheet("color: " + Styles.TEXT_LIGHT + "; font-size: 15px; font-weight: bold; padding: 10px;")
        layout.addWidget(user_label)
        
        email_label = QLabel(self.current_user.email)
        email_label.setStyleSheet("color: #888; font-size: 11px; padding: 0 10px 20px 10px;")
        layout.addWidget(email_label)
        
        nav_items = [
            ("📅 My Events", lambda: self.show_my_events()),
            ("🎉 Invitations", lambda: self.show_invitations()),
            ("👥 Users", lambda: self.show_users()),
        ]
        
        for text, func in nav_items:
            btn = QPushButton(text)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setStyleSheet(
                "QPushButton {"
                "background-color: transparent;"
                "color: " + Styles.TEXT_LIGHT + ";"
                "border: none;"
                "text-align: left;"
                "padding: 12px 15px;"
                "font-size: 14px;"
                "border-radius: 8px;"
                "}"
                "QPushButton:hover {"
                "background-color: " + Styles.ACCENT + ";"
                "}"
            )
            btn.clicked.connect(func)
            layout.addWidget(btn)
        
        layout.addStretch()
        
        logout_btn = QPushButton("🚪 Logout")
        logout_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        logout_btn.setStyleSheet(
            "QPushButton {"
            "background-color: " + Styles.HIGHLIGHT + ";"
            "color: white;"
            "border: none;"
            "padding: 12px;"
            "font-size: 13px;"
            "border-radius: 8px;"
            "}"
            "QPushButton:hover {"
            "background-color: #d63651;"
            "}"
        )
        logout_btn.clicked.connect(self.logout)
        layout.addWidget(logout_btn)
        
        return sidebar

    def clear_content(self):
        while self.content_layout.count():
            child = self.content_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

    def show_my_events(self):
        self.clear_content()
        self.events_view = EventsView(self)
        self.content_layout.addWidget(self.events_view)

    def show_invitations(self):
        self.clear_content()
        self.invitations_view = InvitationsView(self)
        self.content_layout.addWidget(self.invitations_view)

    def show_users(self):
        self.clear_content()
        self.users_view = UsersView(self)
        self.content_layout.addWidget(self.users_view)

    def start_auto_refresh(self):
        self.timer = QTimer()
        self.timer.timeout.connect(self.refresh_all)
        self.timer.start(5000)

    def refresh_all(self):
        pass

    def logout(self):
        from PyQt6.QtWidgets import QApplication
        self.close()
        QApplication.quit()
