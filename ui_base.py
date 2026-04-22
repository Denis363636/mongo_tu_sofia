from PyQt6.QtWidgets import QPushButton
from PyQt6.QtCore import Qt


class Styles:
    HEADER_BG = "#1a1a2e"
    SIDEBAR_BG = "#16213e"
    ACCENT = "#0f3460"
    HIGHLIGHT = "#e94560"
    SUCCESS = "#00d9a5"
    WARNING = "#f0970a"
    TEXT_LIGHT = "#eaeaea"
    TEXT_DARK = "#2c3e50"
    CARD_BG = "#ffffff"
    INPUT_BG = "#f8f9fa"


class ModernButton(QPushButton):
    def __init__(self, text, color=None, parent=None):
        super().__init__(text, parent)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        base_color = color or Styles.ACCENT
        self.setStyleSheet(self._generate_stylesheet(base_color))
    
    def _generate_stylesheet(self, base_color):
        lighter = self._lighter(base_color)
        darker = self._darker(base_color)
        return (
            "QPushButton {"
            "background-color: " + base_color + ";"
            "color: white;"
            "border: none;"
            "border-radius: 6px;"
            "padding: 10px 20px;"
            "font-size: 13px;"
            "font-weight: 500;"
            "}"
            "QPushButton:hover {"
            "background-color: " + lighter + ";"
            "}"
            "QPushButton:pressed {"
            "background-color: " + darker + ";"
            "}"
        )
    
    @staticmethod
    def _lighter(color):
        r = int(color[1:3], 16)
        g = int(color[3:5], 16)
        b = int(color[5:7], 16)
        r = min(255, r + 30)
        g = min(255, g + 30)
        b = min(255, b + 30)
        return "#{:02x}{:02x}{:02x}".format(r, g, b)
    
    @staticmethod
    def _darker(color):
        r = int(color[1:3], 16)
        g = int(color[3:5], 16)
        b = int(color[5:7], 16)
        r = max(0, r - 30)
        g = max(0, g - 30)
        b = max(0, b - 30)
        return "#{:02x}{:02x}{:02x}".format(r, g, b)
