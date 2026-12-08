# PyQt6 Guideline: Packaging Your Application into a Windows Installer

> **Course Level:** Beginner / Introductory PyQt6  
> **Goal:** Turn a basic PyQt6 Python script (`.py`) into a professional Windows Setup Installer (`MyApp_Setup.exe`) that any Windows user can install—**without needing Python installed**.

---

## 1. Big Picture: How Python Packaging Works

Python scripts cannot run directly on a regular user's Windows PC because Windows does not come with Python or PyQt6 pre-installed.

To distribute your app like a real Windows program (with a Setup Wizard, Start Menu icon, Desktop shortcut, and Uninstaller), we use a **two-step workflow**:

```
[ Your PyQt6 Code ]        Step 1: PyInstaller         [ Standalone App Folder ]       Step 2: Inno Setup        [ Windows Installer ]
  main.py + icons    ───────────────────────────────►    dist/MyApp/MyApp.exe      ───────────────────────────►    MyApp_Setup.exe
  + .ui / images      Bundles Python + PyQt6 + files     (Runs without Python!)     Packs folder into Wizard       (Send this to users!)
```

| Tool | Role | Why we use it |
| :--- | :--- | :--- |
| **PyInstaller** | Converts `.py` code into a Windows `.exe` and bundles Python + PyQt6 libraries. | Easy command-line tool installed via `pip`. |
| **Inno Setup** | Packages the PyInstaller output folder into a single `Setup.exe` installer wizard. | Free, lightweight, creates Desktop/Start Menu shortcuts and an Uninstaller. |

> **Important OS Rule:** PyInstaller builds executables for the operating system it runs on. **You must run these steps on a Windows machine** (or a Windows Virtual Machine / GitHub Actions) to create a Windows `.exe`.

---

## 2. Step 0: Prepare Your PyQt6 Project

Before packaging, organize your project cleanly so images, icons, and `.ui` files are not lost when bundled.

### 2.1 Recommended Folder Structure

```text
my_pyqt6_app/
├── assets/
│   ├── app_icon.ico       # Windows icon MUST be .ico format
│   └── logo.png           # Optional image used inside the app
├── ui/
│   └── main_window.ui     # Optional Qt Designer .ui file
├── main.py                # Your main PyQt6 entry point
└── requirements.txt       # List of packages (e.g., PyQt6)
```

> **Tip for Icons:** Windows executables and installers require an **`.ico`** file (not `.png` or `.jpg`). Students can convert any `.png` to `.ico` (size `256x256`) using free converters or Python's Pillow library.

### 2.2 Fix File Paths with `resource_path()` (Crucial!)

When you run `python main.py` during class, relative paths like `"assets/app_icon.ico"` work fine. However, after packaging, the working directory can change and break your images or `.ui` files.

Always add this small helper function at the top of your `main.py`:

```python
import sys
import os
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget
from PyQt6.QtGui import QIcon


def resource_path(relative_path: str) -> str:
    """Get the absolute path to a resource, works in development and in PyInstaller."""
    if hasattr(sys, "_MEIPASS"):
        # Running inside a PyInstaller bundle
        base_path = sys._MEIPASS
    else:
        # Running normally with Python
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)
```

Then wrap **every** asset or `.ui` path with `resource_path(...)`:

```python
# Good (works everywhere):
self.setWindowIcon(QIcon(resource_path("assets/app_icon.ico")))
# uic.loadUi(resource_path("ui/main_window.ui"), self)

# Avoid (often breaks after packaging):
# self.setWindowIcon(QIcon("assets/app_icon.ico"))
```

### 2.3 Use a Clean Virtual Environment (`venv`)

PyInstaller bundles packages from your active Python environment. If you use a global environment full of extra libraries (`pandas`, `matplotlib`, `scipy`), your app will become huge and slow.

Open **Command Prompt** or **PowerShell** inside your project folder on Windows:

```powershell
# 1. Create a fresh virtual environment
python -m venv venv

# 2. Activate it (PowerShell)
.\venv\Scripts\Activate.ps1
# (If using Command Prompt cmd.exe, run: venv\Scripts\activate.bat)

# 3. Install ONLY what your app needs + PyInstaller
pip install PyQt6 pyinstaller
```

Test your app once to make sure everything runs normally:

```powershell
python main.py
```

---

## 3. Step 1: Build the Windows `.exe` with PyInstaller

### 3.1 Understanding `--onedir` vs `--onefile`

PyInstaller has two modes:
- **`--onefile`**: Packs everything into one single `.exe`. *Downside:* Slow to open because it unpacks itself to a temporary folder every time the user double-clicks it.
- **`--onedir` (Recommended for Installers!)**: Creates a folder containing `MyApp.exe` and its support files. It starts **fast**, and **Inno Setup** will pack that entire folder into a single `Setup.exe` anyway!

### 3.2 Run the PyInstaller Command

Run this command from your project folder (with `venv` activated):

```powershell
pyinstaller --noconfirm --onedir --windowed `
  --name "MyPyQtApp" `
  --icon "assets/app_icon.ico" `
  --add-data "assets;assets" `
  main.py
```

*(Note: In Command Prompt `cmd.exe`, put everything on a single line without backticks `` ` ``.)*

**Single-line version (works in both CMD and PowerShell):**

```bat
pyinstaller --noconfirm --onedir --windowed --name "MyPyQtApp" --icon "assets/app_icon.ico" --add-data "assets;assets" main.py
```

*(If you also have a `ui/` folder with `.ui` files from Qt Designer, add `--add-data "ui;ui"` as well.)*

### 3.3 What Each Flag Means

| Flag | Meaning |
| :--- | :--- |
| `--noconfirm` | Overwrites old `build/` and `dist/` folders automatically without asking. |
| `--onedir` | Outputs a fast-launching application folder (`dist/MyPyQtApp/`). |
| `--windowed` | **Hides the black terminal/console window** when the GUI app runs (same as `--noconsole`). |
| `--name "MyPyQtApp"` | Names the generated executable `MyPyQtApp.exe`. |
| `--icon "assets/app_icon.ico"` | Sets the `.exe` file icon in Windows Explorer. |
| `--add-data "assets;assets"` | Copies your `assets` folder into the app bundle (`source;destination`). |

### 3.4 Test the Standalone Executable!

Before creating an installer, **always test the PyInstaller output first**:

1. Open File Explorer and go to `dist\MyPyQtApp\`.
2. Double-click **`MyPyQtApp.exe`**.
3. Verify:
   - The PyQt6 window opens without a black console box behind it.
   - Icons, images, and buttons work properly.

> **Debugging Tip:** If `MyPyQtApp.exe` crashes silently when double-clicked, rebuild temporarily **without** `--windowed` and run `dist\MyPyQtApp\MyPyQtApp.exe` from PowerShell/CMD so you can read the Python error message!

---

## 4. Step 2: Create the Windows Installer (`Setup.exe`) with Inno Setup

Now that `dist\MyPyQtApp\` works, we wrap the whole folder into a standard Windows Setup Wizard.

### 4.1 Download Inno Setup

1. Go to the official site: https://jrsoftware.org/isdl.php
2. Download and install **Inno Setup 6** (free).

### 4.2 Option A: Using the Inno Setup Script Wizard (Easiest for Beginners)

Then, you can click through the visual wizard:

1. Open **Inno Setup Compiler**.
2. Choose **"Create a new script file using the Script Wizard"** → Click **OK**.
3. **Application Information:**
   - Application Name: `MyPyQtApp`
   - Application Version: `1.0.0`
   - Application Publisher: `Your Name / Course Name`
4. **Application Folder:** Keep defaults (`Program Files` folder, allow user to change folder).
5. **Application Files (Most Important Screen!):**
   - **Application main executable file:** Browse and select `dist\MyPyQtApp\MyPyQtApp.exe`.
   - **Other application files → click "Add folder...":**
     - Select the **`dist\MyPyQtApp`** folder.
     - When asked *"Should files in subfolders also be included?"*, click **Yes**! *(This includes `_internal` and `PyQt6` DLLs.)*
6. **Application Shortcuts:** Check *"Allow user to create a desktop shortcut"*.
7. **Application Documentation / Install Mode:** Leave blank / choose *"Non administrative install mode"* (recommended so users don't need Admin rights) or *"Administrative install mode"*.
8. **Languages:** Check `English`.
9. **Compiler Settings:**
   - **Custom compiler output folder:** Choose an `installer_output` folder in your project.
   - **Compiler output base file name:** `MyPyQtApp_Setup`
   - **Custom Setup icon file:** Browse to `assets\app_icon.ico`
10. Finish the wizard and click **Yes** to compile immediately!

### 4.3 Option B: Using a Ready-Made `.iss` Script Template

Instead of clicking through the wizard every time you update your Python code, save an `installer.iss` file in your project root and press **Build → Compile** (`Ctrl + F9`) in Inno Setup:

```iss
; Inno Setup Script Template for a PyQt6 Application
#define MyAppName "MyPyQtApp"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "PyQt6 Course"
#define MyAppExeName "MyPyQtApp.exe"

[Setup]
; NOTE: Generate a unique AppId in Inno Setup via Tools -> Generate GUID
AppId={{8F4B9A12-3C5D-4E7A-9B21-123456789ABC}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\{#MyAppName}
DisableProgramGroupPage=yes
; Install for current user without requiring Administrator password
PrivilegesRequired=lowest
OutputDir=installer_output
OutputBaseFilename=MyPyQtApp_Setup_v{#MyAppVersion}
; Uncomment the line below once you place app_icon.ico inside assets/
; SetupIconFile=assets\app_icon.ico
Compression=lzma
SolidCompression=yes
WizardStyle=modern

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
; Main executable
Source: "dist\MyPyQtApp\{#MyAppExeName}"; DestDir: "{app}"; Flags: ignoreversion
; Everything else inside dist\MyPyQtApp (including _internal folder, DLLs, assets)
Source: "dist\MyPyQtApp\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "{cm:LaunchProgram,{#StringChange(MyAppName, '&', '&&')}}"; Flags: nowait postinstall skipifsilent
```

After compiling, look inside **`installer_output\`** — you will find:

```text
installer_output/
└── MyPyQtApp_Setup_v1.0.0.exe
```

You can now share **this single `.exe` file** with any Windows user!

---

## 5. Bonus Tip: Showing Your Custom Icon on the Windows Taskbar

By default, Windows sometimes groups Python `.exe` apps under a generic icon on the taskbar. Adding these 4 lines inside `main.py` (right before creating `QApplication`) tells Windows to display your custom app icon on the taskbar too:

```python
import ctypes

if sys.platform == "win32":
    myappid = "mycourse.mypyqtapp.v1"  # Any unique string
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
```

---

## 6. Common Troubleshooting Guide (For Students)

| Problem | Cause | Solution |
| :--- | :--- | :--- |
| **Black console window appears behind the PyQt6 window** | Forgot `--windowed` flag in PyInstaller. | Rebuild with `--windowed` (or `--noconsole`). |
| **Images, icons, or `.ui` files are missing after building** | Relative paths broke or folder wasn't bundled. | 1. Wrap paths with `resource_path(...)`.<br>2. Pass `--add-data "assets;assets"` (or `"ui;ui"`) to PyInstaller. |
| **Installer installs ONLY `.exe` and fails to launch (`Failed to load Python DLL`)** | Only `MyPyQtApp.exe` was added in Inno Setup without the `_internal` subfolder. | In Inno Setup, use **"Add folder..."** on `dist\MyPyQtApp` and check **"Include subfolders"**. |
| **Installer file size is huge (300+ MB)** | Built inside Anaconda or global Python instead of a clean `venv`. | Create a fresh `python -m venv venv` and install only `PyQt6` and `pyinstaller`. |
| **Windows shows blue *"Windows protected your PC" (SmartScreen)* popup** | Normal behavior for unsigned `.exe` files from new developers. | Click **"More info" → "Run anyway"**. (Removing this warning commercially requires buying a paid Code Signing Certificate.) |
| **`ImportError` or missing third-party library when running `.exe`** | PyInstaller missed a dynamic import. | Add `--hidden-import <package_name>` to the PyInstaller command. |

---

## 7. Quick Checklist Summary

1. [ ] Put extra files in `assets/` (and `ui/` if using Qt Designer) and use `resource_path()` in `main.py`.
2. [ ] Create & activate `venv`, then run `pip install PyQt6 pyinstaller`.
3. [ ] Test with `python main.py`.
4. [ ] Freeze with PyInstaller (`--onedir --windowed`).
5. [ ] Test `dist\MyPyQtApp\MyPyQtApp.exe`.
6. [ ] Compile `installer.iss` in **Inno Setup** to produce `MyPyQtApp_Setup.exe`.
7. [ ] Run `MyPyQtApp_Setup.exe`, test the Desktop/Start Menu shortcut, and test Uninstall in Windows Settings!
