from PyQt6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from PyQt6.QtCore import Qt
from ui_base import ModernButton, Styles
from repository import UserRepository
from models import User


class LoginDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.user = None
        self.setWindowTitle("Event Planner - Login")
        self.setFixedSize(320, 240)
        self.setModal(True)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(12)
        
        title = QLabel("Event Planner")
        title.setStyleSheet("color: #e94560; font-size: 28px; font-weight: bold;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        
        subtitle = QLabel("Welcome!")
        subtitle.setStyleSheet("color: #eaeaea; font-size: 14px;")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(subtitle)
        
        layout.addSpacing(15)
        
        email_label = QLabel("Email")
        email_label.setStyleSheet("color: #eaeaea;")
        layout.addWidget(email_label)
        
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("your@email.com")
        layout.addWidget(self.email_input)
        
        layout.addStretch()
        
        btn_layout = QHBoxLayout()
        new_user_btn = QPushButton("Create Account")
        new_user_btn.clicked.connect(self.create_account)
        btn_layout.addWidget(new_user_btn)
        
        login_btn = QPushButton("Login")
        login_btn.clicked.connect(self.do_login)
        btn_layout.addWidget(login_btn)
        
        layout.addLayout(btn_layout)
        
        self.setStyleSheet(
            "background-color: #1a1a2e;"
            "color: #eaeaea;"
            "QLineEdit { background-color: #f8f9fa; padding: 10px; border: none; border-radius: 5px; color: black; }"
            "QPushButton { background-color: #0f3460; color: white; padding: 10px 16px; border: none; border-radius: 5px; }"
            "QPushButton:hover { background-color: #1a4a80; }"
        )

    def do_login(self):
        email = self.email_input.text().strip()
        if not email:
            QMessageBox.warning(self, "Error", "Please enter your email")
            return
        
        user = UserRepository.get_by_email(email)
        if not user:
            QMessageBox.warning(self, "Error", "User not found. Create an account first.")
            return
        
        self.user = user
        self.accept()

    def create_account(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("Create Account")
        dialog.setFixedSize(320, 260)
        dialog.setModal(True)
        
        layout = QVBoxLayout(dialog)
        layout.setSpacing(10)
        
        name_label = QLabel("Name")
        name_label.setStyleSheet("color: #eaeaea;")
        layout.addWidget(name_label)
        name_input = QLineEdit()
        name_input.setPlaceholderText("First name")
        layout.addWidget(name_input)
        
        surname_label = QLabel("Surname")
        surname_label.setStyleSheet("color: #eaeaea;")
        layout.addWidget(surname_label)
        surname_input = QLineEdit()
        surname_input.setPlaceholderText("Last name")
        layout.addWidget(surname_input)
        
        email_label = QLabel("Email")
        email_label.setStyleSheet("color: #eaeaea;")
        layout.addWidget(email_label)
        email_input = QLineEdit()
        email_input.setPlaceholderText("your@email.com")
        layout.addWidget(email_input)
        
        layout.addStretch()
        
        btn = QPushButton("Create Account")
        btn.clicked.connect(lambda: self._create_user(dialog, name_input, surname_input, email_input))
        layout.addWidget(btn)
        
        dialog.setStyleSheet(
            "background-color: #1a1a2e;"
            "color: #eaeaea;"
            "QLabel { color: #eaeaea; }"
            "QLineEdit { background-color: #f8f9fa; padding: 10px; border: none; border-radius: 5px; color: black; }"
            "QPushButton { background-color: #e94560; color: white; padding: 10px 16px; border: none; border-radius: 5px; }"
            "QPushButton:hover { background-color: #d63651; }"
        )
        dialog.exec()

    def _create_user(self, dialog, name_input, surname_input, email_input):
        name = name_input.text().strip()
        surname = surname_input.text().strip()
        email = email_input.text().strip()
        
        if not all([name, surname, email]):
            QMessageBox.warning(dialog, "Error", "All fields are required")
            return
        
        if "@" not in email:
            QMessageBox.warning(dialog, "Error", "Invalid email format")
            return
        
        if UserRepository.exists(email):
            QMessageBox.warning(dialog, "Error", "User with this email already exists")
            return
        
        user = User(name=name, surname=surname, email=email)
        UserRepository.create(user)
        
        self.user = user
        dialog.accept()
        self.accept()
