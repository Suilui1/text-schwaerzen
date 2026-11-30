; Inno-Setup-Skript für Text schwärzen (Windows)
; Anlaß 30.11.2026: Julius — „der installer von 2.10.15 hat komfortabel mit desktop symbol
; installiert". Es gab nie einen Installer; das ZIP enthielt nur die EXE. Dieses Skript
; baut einen echten Setup mit Startmenü-Eintrag, optionaler Desktop-Verknüpfung,
; Deinstallation und dem Blütenbild.
;
; Datei ist UTF-8 MIT BOM — Inno liest die Umlaute sonst falsch (der Fehler von heute).
[Setup]
AppId={{7A2C1F4E-9E41-4C7E-9C1B-3F6E2D8A5B10}
AppName=Text schwärzen
AppVersion={#AppVersion}
AppVerName=Text schwärzen {#AppVersion}
AppPublisher=Julius Krause
DefaultDirName={autopf}\Text schwärzen
DefaultGroupName=Text schwärzen
DisableProgramGroupPage=yes
OutputDir=..\dist-installer
OutputBaseFilename=Text-schwaerzen-windows-setup
SetupIconFile=..\vorlage\icon.ico
UninstallDisplayIcon={app}\Text schwärzen.exe
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog

[Languages]
Name: "german"; MessagesFile: "compiler:Languages\German.isl"

[Tasks]
Name: "desktopicon"; Description: "Eine Verknüpfung auf dem Schreibtisch anlegen"; \
    GroupDescription: "Zusätzliche Verknüpfungen"; Flags: checkedonce

[Files]
Source: "..\paket\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs

[Icons]
Name: "{group}\Text schwärzen"; Filename: "{app}\Text schwärzen.exe"
Name: "{group}\Text schwärzen entfernen"; Filename: "{uninstallexe}"
Name: "{autodesktop}\Text schwärzen"; Filename: "{app}\Text schwärzen.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\Text schwärzen.exe"; Description: "Text schwärzen jetzt starten"; \
    Flags: nowait postinstall skipifsilent
