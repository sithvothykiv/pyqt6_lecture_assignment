import ctypes
import os
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import (
    QApplication,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


def resource_path(relative_path: str) -> str:
    """Resolve resource paths for both normal Python runs and PyInstaller bundles."""
    if hasattr(sys, "_MEIPASS"):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My First Packaged PyQt6 App")
        self.setMinimumSize(380, 220)

        # Load custom icon safely if assets/app_icon.ico exists
        icon_file = resource_path(os.path.join("assets", "app_icon.ico"))
        if os.path.exists(icon_file):
            self.setWindowIcon(QIcon(icon_file))

        # Basic PyQt6 widgets
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout(central_widget)
        layout.setSpacing(12)
        layout.setContentsMargins(24, 24, 24, 24)

        title_label = QLabel("Welcome to PyQt6 Packaging Demo!")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("font-size: 16px; font-weight: bold;")

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter your name...")

        greet_button = QPushButton("Say Hello")
        greet_button.clicked.connect(self.say_hello)

        layout.addWidget(title_label)
        layout.addWidget(self.name_input)
        layout.addWidget(greet_button)

    def say_hello(self):
        name = self.name_input.text().strip() or "Student"
        QMessageBox.information(
            self,
            "Greeting",
            f"Hello, {name}!\nYour PyQt6 Windows application is working!",
        )


def main():
    # Ensure Windows taskbar displays our custom application icon
    if sys.platform == "win32":
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
            "pyqt6course.demo.app.v1"
        )

    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
