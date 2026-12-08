# PyQt6 Basics — Quick Review Guideline

> **Purpose:** A concise summary of core beginner PyQt6 concepts before packaging your application into a Windows installer.

---

## 1. Core Structure of Every PyQt6 App

Every PyQt6 application needs three building blocks:
1. **`QApplication`** — Manages the app event loop (mouse clicks, keyboard input, window redrawing).
2. **A Top-Level Window (`QWidget` or `QMainWindow`)** — The visible window on screen.
3. **`app.exec()`** — Starts the event loop and keeps the window open until the user closes it.

```python
import sys
from PyQt6.QtWidgets import QApplication, QMainWindow

app = QApplication(sys.argv)

window = QMainWindow()
window.setWindowTitle("My Basic PyQt6 App")
window.resize(400, 300)
window.show()

sys.exit(app.exec())
```

---

## 2. Essential Beginner Widgets (`PyQt6.QtWidgets`)

| Widget | Purpose | Common Methods |
| :--- | :--- | :--- |
| `QLabel` | Display static text or an image (`QPixmap`). | `.setText("Hello")`, `.text()` |
| `QPushButton` | Clickable button to trigger actions. | `.clicked.connect(fn)` |
| `QLineEdit` | Single-line text input box. | `.text()`, `.setText("")`, `.setPlaceholderText(...)` |
| `QTextEdit` | Multi-line text input/editor. | `.toPlainText()`, `.setPlainText(...)` |
| `QCheckBox` | True/False toggle checkbox. | `.isChecked()`, `.stateChanged.connect(fn)` |
| `QComboBox` | Dropdown selection list. | `.addItems([...])`, `.currentText()` |
| `QMessageBox` | Popup alert / confirmation dialog. | `QMessageBox.information(self, "Title", "Message")` |

---

## 3. Layouts (Arranging Widgets Automatically)

Instead of manually placing widgets with fixed `(x, y)` coordinates, use **Layouts** so the window resizes cleanly:

- **`QVBoxLayout`**: Stacks widgets **vertically** (top to bottom).
- **`QHBoxLayout`**: Places widgets **horizontally** (left to right).
- **`QGridLayout`**: Places widgets in a **row & column grid** (`layout.addWidget(widget, row, col)`).
- **`QFormLayout`**: Pairs labels with input fields (`layout.addRow("Name:", line_edit)`).

> **Note for `QMainWindow`:** You cannot apply a layout directly to `QMainWindow`. Always create a container `QWidget()`, set the layout on it, and call `self.setCentralWidget(container)`.

---

## 4. Signals and Slots (Handling User Actions)

PyQt6 is **event-driven**:
- **Signal:** An event emitted by a widget (e.g., `button.clicked`, `input.textChanged`).
- **Slot:** Any Python function or method that runs when that signal fires.

```python
# Connecting a Signal (clicked) to a Slot (self.on_submit)
self.submit_btn.clicked.connect(self.on_submit)

def on_submit(self):
    user_text = self.name_input.text()
    print(f"Submitted: {user_text}")
```

---

## 5. Next Step: Distributing Your App

Once your PyQt6 application works with `python main.py`, follow **[PyQt6_Windows_Installer_Guideline.md](./PyQt6_Windows_Installer_Guideline.md)** to bundle it with **PyInstaller** and create a Windows `Setup.exe` installer with **Inno Setup**.
