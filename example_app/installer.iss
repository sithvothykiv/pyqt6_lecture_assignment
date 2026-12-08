; ====================================================================
; Inno Setup Script for Packaging MyPyQtApp into a Windows Installer
; Prerequisite: Run build_windows.bat (PyInstaller) first so dist\MyPyQtApp exists!
; ====================================================================

#define MyAppName "MyPyQtApp"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "PyQt6 Course"
#define MyAppExeName "MyPyQtApp.exe"

[Setup]
AppId={{8F4B9A12-3C5D-4E7A-9B21-123456789ABC}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\{#MyAppName}
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
OutputDir=installer_output
OutputBaseFilename=MyPyQtApp_Setup_v{#MyAppVersion}
; Uncomment the next line after adding assets\app_icon.ico:
; SetupIconFile=assets\app_icon.ico
Compression=lzma
SolidCompression=yes
WizardStyle=modern

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
Source: "dist\MyPyQtApp\{#MyAppExeName}"; DestDir: "{app}"; Flags: ignoreversion
Source: "dist\MyPyQtApp\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "{cm:LaunchProgram,{#StringChange(MyAppName, '&', '&&')}}"; Flags: nowait postinstall skipifsilent
