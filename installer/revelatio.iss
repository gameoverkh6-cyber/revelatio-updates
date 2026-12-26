#ifndef AppVersion
  #define AppVersion "1.4.1"
#endif
[Setup]
AppId={{09A75A4B-6AA5-4E50-9B60-C1F07CE1E839}
AppName=Revelatio
AppVersion={#AppVersion}
AppPublisher=Revelatio
DefaultDirName={localappdata}\Programs\Revelatio
DefaultGroupName=Revelatio
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir=..\dist
OutputBaseFilename=Revelatio_Setup
SetupIconFile=..\installer-output\revelatio.ico
UninstallDisplayIcon={app}\Revelatio.exe
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
CloseApplications=yes
RestartApplications=no
[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Shortcuts:"
[Files]
Source: "..\installer-output\Revelatio.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\installer-output\app\*"; DestDir: "{app}\app"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "..\installer-output\runtime\*"; DestDir: "{app}\runtime"; Flags: ignoreversion recursesubdirs createallsubdirs
[Icons]
Name: "{group}\Revelatio"; Filename: "{app}\Revelatio.exe"
Name: "{autodesktop}\Revelatio"; Filename: "{app}\Revelatio.exe"; Tasks: desktopicon
[Run]
Filename: "{app}\Revelatio.exe"; Description: "Launch Revelatio"; Flags: nowait postinstall skipifsilent
