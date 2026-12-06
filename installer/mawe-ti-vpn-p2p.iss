#define AppName "MAWE TI VPN P2P"
#define AppVersion "0.84.1"
#define AppPublisher "MAWE TI - mawe.com.br"
#define AppURL "https://netbird.mawe.com.br/"

[Setup]
AppId={{6D2F8B4A-1E3C-4A7B-9C5E-223344556677}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher={#AppPublisher}
AppPublisherURL={#AppURL}
AppSupportURL=https://suporte.mawe.com.br/
DefaultDirName={autopf}\MAWE TI VPN P2P
DefaultGroupName={#AppName}
OutputDir=..\release
OutputBaseFilename=Setup-MAWE-TI-VPN-P2P
SetupIconFile=..\branding\icone-mawe-ti-vpn-p2p.ico
UninstallDisplayIcon={app}\icone-mawe-ti-vpn-p2p.ico
Compression=lzma2/fast
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=admin
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible

[Languages]
Name: "brazilianportuguese"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"

[Tasks]
Name: "desktopicon"; Description: "Criar ícone MAWE TI VPN P2P na Área de Trabalho"; GroupDescription: "Atalhos:"

[Files]
Source: "..\staging\netbird_installer.exe"; DestDir: "{app}"; Flags: ignoreversion deleteafterinstall
Source: "..\staging\netbird-ui.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\branding\icone-mawe-ti-vpn-p2p.ico"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autodesktop}\{#AppName}"; Filename: "{commonpf64}\NetBird\netbird-ui.exe"; IconFilename: "{app}\icone-mawe-ti-vpn-p2p.ico"; Tasks: desktopicon
Name: "{group}\{#AppName}"; Filename: "{commonpf64}\NetBird\netbird-ui.exe"; IconFilename: "{app}\icone-mawe-ti-vpn-p2p.ico"

[Run]
Filename: "powershell.exe"; Parameters: "-NoProfile -ExecutionPolicy Bypass -Command ""Get-Process -Name 'netbird-ui' -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue; if (-not (Test-Path 'C:\Program Files\NetBird\netbird.exe')) { Start-Process -FilePath 'C:\Program Files\MAWE TI VPN P2P\netbird_installer.exe' -ArgumentList '/S' -Wait -WindowStyle Hidden; Start-Sleep -Seconds 3 }"""; StatusMsg: "Instalando serviço MAWE TI VPN P2P..."; Flags: runhidden waituntilterminated
Filename: "powershell.exe"; Parameters: "-NoProfile -ExecutionPolicy Bypass -Command ""Get-Process -Name 'netbird-ui' -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue; Start-Sleep -Seconds 2; Copy-Item -Path 'C:\Program Files\MAWE TI VPN P2P\netbird-ui.exe' -Destination 'C:\Program Files\NetBird\netbird-ui.exe' -Force; Remove-Item 'C:\Users\Public\Desktop\NetBird.lnk','$env:USERPROFILE\Desktop\NetBird.lnk' -Force -ErrorAction SilentlyContinue; & 'C:\Program Files\NetBird\netbird.exe' service reconfigure --management-url 'https://netbird.mawe.com.br' 2>$null; Start-Sleep -Seconds 1"""; StatusMsg: "Aplicando interface MAWE TI VPN P2P e servidor..."; Flags: runhidden waituntilterminated
Filename: "{commonpf64}\NetBird\netbird-ui.exe"; Description: "Abrir {#AppName} agora"; Flags: nowait postinstall skipifsilent
