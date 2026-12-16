$ErrorActionPreference = 'Stop'
Push-Location (Resolve-Path "$PSScriptRoot/../..")
try {
  python -m pip install --upgrade pyinstaller pywebview -r uploader/requirements.txt
  if ($LASTEXITCODE -ne 0) { throw 'Dependencies failed' }
  $iconArgs = @()
  if (Test-Path 'uploader/assets/icon.ico') { $iconArgs = @('--icon','uploader/assets/icon.ico') }
  else { Write-Warning 'uploader/assets/icon.ico missing: Windows will use a default executable icon.' }
  # runpy executes the bundled script at runtime, so include it in import analysis explicitly.
  $version = python uploader/nomi-uploader.py --version
  if ($version -notmatch '^(\d+)\.(\d+)[a-z]\.(\d+)$') { throw "Unexpected release version $version" }
  $parts = "($($Matches[1]), $($Matches[2]), 0, $($Matches[3]))"
  New-Item -ItemType Directory -Force -Path build | Out-Null
  @"
VSVersionInfo(
  ffi=FixedFileInfo(filevers=$parts, prodvers=$parts),
  kids=[StringFileInfo([StringTable('040904B0', [
    StringStruct('ProductName', 'Nomi Uploader'),
    StringStruct('FileDescription', 'Nomi Uploader'),
    StringStruct('ProductVersion', '$version'),
    StringStruct('FileVersion', '$version')
  ])]), VarFileInfo([VarStruct('Translation', [1033, 1200])])])
"@ | Set-Content -Encoding ascii build/uploader-version.txt
  python -m PyInstaller --version-file build/uploader-version.txt --noconfirm --clean --onefile --windowed --name NomiUploader @iconArgs `
     --paths uploader `
     --hidden-import nomi-uploader `
     --hidden-import legacy_v085 `
     --collect-data docx `
     --collect-submodules webview `
     --add-data 'uploader/nomi-uploader.py;uploader' `
     --add-data 'uploader/legacy_v085.py;uploader' `
     --add-data 'uploader/README.md;uploader' `
     --add-data 'uploader/RECOVERY.md;uploader' `
     --add-data 'uploader/gui/index.html;uploader/gui' `
     uploader/gui/app.py
  if ($LASTEXITCODE -ne 0) { throw 'PyInstaller failed' }
  Write-Host 'Build complete: dist/NomiUploader.exe'
} finally { Pop-Location }
