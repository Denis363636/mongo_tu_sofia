import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QColor, QPalette

from database import init_database
from login_window import LoginDialog
from main_window import EventPlannerApp


if __name__ == "__main__":
    init_database()
    
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    palette = QPalette(QColor("#2c3e50"))
    app.setPalette(palette)
    
    login = LoginDialog()
    if login.exec() == LoginDialog.DialogCode.Accepted and login.user:
        window = EventPlannerApp(login.user)
        window.show()
        sys.exit(app.exec())
