import sys
import random
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QPushButton
)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

# --- Fortune logic ---
openings = [
    "Soon you will",
    "In the near future you may",
    "Unexpectedly, you will",
    "You are destined to",
    "Be ready to"
]

actions = [
    "discover a new passion",
    "meet someone important",
    "face a rewarding challenge",
    "unlock a hidden talent",
    "find clarity in a difficult situation"
]

endings = [
    "that changes your perspective.",
    "that brings great happiness.",
    "so stay open to it.",
    "when you least expect it.",
    "if you trust your instincts."
]

colours = ["Red", "Blue", "Green", "Gold", "Purple", "Black", "Orange", "Teal"]

def generate_fortune():
    fortune = f"{random.choice(openings)} {random.choice(actions)} {random.choice(endings)}"
    lucky_number = random.randint(0, 36)
    lucky_colour = random.choice(colours)
    return fortune, lucky_number, lucky_colour


# --- GUI ---
class FortuneApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Fortune Cookie 🥠")
        self.setFixedSize(800, 600)

        layout = QVBoxLayout()

        # 🥠 HUGE EMOJI
        self.cookie = QLabel("🥠")
        self.cookie.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.cookie.setFont(QFont("Arial", 90))

        # Title
        self.title = QLabel("Fortune Cookie")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title.setFont(QFont("Arial", 80, QFont.Weight.Bold))

        # Fortune text
        self.fortune_label = QLabel("Click below to reveal your fortune")
        self.fortune_label.setWordWrap(True)
        self.fortune_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.fortune_label.setFont(QFont("Arial", 20))

        # Extra info
        self.extra_label = QLabel("")
        self.extra_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.extra_label.setFont(QFont("Arial", 20))

        # Buttons
        self.button = QPushButton("Get Fortune")
        self.button.clicked.connect(self.show_fortune)

        self.copy_button = QPushButton("Copy to Clipboard")
        self.copy_button.clicked.connect(self.copy_fortune)

        # Add to layout
        layout.addWidget(self.cookie)
        layout.addWidget(self.title)
        layout.addWidget(self.fortune_label)
        layout.addWidget(self.extra_label)
        layout.addWidget(self.button)
        layout.addWidget(self.copy_button)

        self.setLayout(layout)

        # --- Styling ---
        self.setStyleSheet("""
            QWidget {
                background-color: #121212;
                color: #f1f1f1;
            }
            QPushButton {
                background-color: #1f6feb;
                border-radius: 8px;
                padding: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #388bfd;
            }
        """)

        self.current_fortune = ""

    def show_fortune(self):
        fortune, number, colour = generate_fortune()
        self.current_fortune = f"{fortune}\n\nLucky number: {number} | Colour: {colour}"

        self.fortune_label.setText(fortune)
        self.extra_label.setText(f"🎲 {number}   🎨 {colour}")

    def copy_fortune(self):
        if self.current_fortune:
            QApplication.clipboard().setText(self.current_fortune)


# --- Run app ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FortuneApp()
    window.show()
    sys.exit(app.exec())