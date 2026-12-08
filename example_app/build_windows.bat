@echo off
REM ====================================================================
REM Build script to package main.py into dist\MyPyQtApp\ on Windows
REM Run this inside your activated virtual environment on a Windows PC.
REM ====================================================================

echo [1/2] Cleaning previous build folders...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

echo [2/2] Running PyInstaller...
if exist assets\app_icon.ico (
    pyinstaller --noconfirm --onedir --windowed --name "MyPyQtApp" --icon "assets\app_icon.ico" --add-data "assets;assets" main.py
) else (
    pyinstaller --noconfirm --onedir --windowed --name "MyPyQtApp" --add-data "assets;assets" main.py
)

echo.
echo Done! Test your executable at: dist\MyPyQtApp\MyPyQtApp.exe
echo Next step: Open installer.iss in Inno Setup and click Compile!
pause
