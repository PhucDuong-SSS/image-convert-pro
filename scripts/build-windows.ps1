$ErrorActionPreference = 'Stop'
Set-Location (Join-Path $PSScriptRoot '..')
$version = (Get-Content VERSION -Raw).Trim()
python -m PyInstaller --noconfirm --clean --onedir --name image-convert-pro launcher.py
if ($LASTEXITCODE) { throw 'CLI build failed' }
python -m PyInstaller --noconfirm --onedir --windowed --name ImageConvertPro gui_launcher.py
if ($LASTEXITCODE) { throw 'GUI build failed' }
# Keep separate bundles so Qt and Python dependencies cannot overwrite each other.
New-Item -ItemType Directory -Force release, build/portable | Out-Null
Copy-Item dist/image-convert-pro build/portable/cli -Recurse -Force
Copy-Item dist/ImageConvertPro build/portable/gui -Recurse -Force
Compress-Archive -Path build/portable/* -DestinationPath "release/image-convert-pro_${version}_windows_x64_portable.zip" -Force
$iscc = Join-Path ${env:ProgramFiles(x86)} 'Inno Setup 6/ISCC.exe'
& $iscc "/DAppVersion=$version" packaging/windows/installer.iss
if ($LASTEXITCODE) { throw 'Installer build failed' }
