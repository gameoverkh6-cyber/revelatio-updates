#ifndef AppVersion
  #define AppVersion "1.4.12"
#endif
[Setup]
AppId={{09A75A4B-6AA5-4E50-9B60-C1F07CE1E839}
AppName=Blacksky
AppVersion={#AppVersion}
AppPublisher=Blacksky
DefaultDirName={localappdata}\Programs\Blacksky
DefaultGroupName=Blacksky
UsePreviousGroup=no
UninstallDisplayName=Blacksky
VersionInfoProductName=Blacksky
VersionInfoDescription=Blacksky Windows Installer
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir=..\dist
OutputBaseFilename=Blacksky_Setup
SetupIconFile=..\installer-output\blacksky.ico
UninstallDisplayIcon={app}\Blacksky.exe
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
CloseApplications=yes
RestartApplications=no
[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Shortcuts:"
[Files]
Source: "..\installer-output\Blacksky.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\installer-output\app\*"; DestDir: "{app}\app"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "..\installer-output\runtime\*"; DestDir: "{app}\runtime"; Flags: ignoreversion recursesubdirs createallsubdirs
[InstallDelete]
Type: files; Name: "{autodesktop}\Revelatio.lnk"
Type: files; Name: "{userprograms}\Revelatio\Revelatio.lnk"
[Icons]
Name: "{group}\Blacksky"; Filename: "{app}\Blacksky.exe"
Name: "{autodesktop}\Blacksky"; Filename: "{app}\Blacksky.exe"; Tasks: desktopicon
[Run]
Filename: "{app}\Blacksky.exe"; Description: "Launch Blacksky"; Flags: nowait postinstall skipifsilent
