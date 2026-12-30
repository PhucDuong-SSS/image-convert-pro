[Setup]
AppId=ImageConvertPro
AppName=Image Convert Pro
AppVersion={#AppVersion}
DefaultDirName={localappdata}\Programs\ImageConvertPro
DefaultGroupName=Image Convert Pro
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir=..\..\release
OutputBaseFilename=image-convert-pro_{#AppVersion}_windows_x64_setup
Compression=lzma2
SolidCompression=yes
[Files]
Source: "..\..\dist\ImageConvertPro\*"; DestDir: "{app}\gui"; Flags: recursesubdirs ignoreversion
Source: "..\..\dist\image-convert-pro\*"; DestDir: "{app}\cli"; Flags: recursesubdirs ignoreversion
[Icons]
Name: "{group}\Image Convert Pro"; Filename: "{app}\gui\ImageConvertPro.exe"
[Run]
Filename: "{app}\gui\ImageConvertPro.exe"; Description: "Launch Image Convert Pro"; Flags: nowait postinstall skipifsilent
