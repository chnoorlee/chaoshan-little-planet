# Each invocation gets a new staging directory, including when building from a previous checkout.
[CmdletBinding()]
param([switch]$Trial, [string]$SetupCompiler)

$ErrorActionPreference = 'Stop'
$game = Split-Path -Parent $PSScriptRoot
$root = Split-Path -Parent $game
$work = Join-Path $root ('_build\win\' + [guid]::NewGuid().ToString('N'))
$output = if ($Trial) { Join-Path $work 'trial' } else { Join-Path $root 'dist' }
if (-not $SetupCompiler) {
    $SetupCompiler = @(
        "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe"
        "$([Environment]::GetFolderPath('ProgramFilesX86'))\Inno Setup 6\ISCC.exe"
    ) | Where-Object { Test-Path -LiteralPath $_ -PathType Leaf } | Select-Object -First 1
}
if (-not $SetupCompiler) { throw 'Specify the full path to Inno Setup 6 ISCC.exe with -SetupCompiler.' }
$pythonRoot = & py -3.13 -c "import sys,sysconfig; assert sysconfig.get_platform()=='win-amd64'; print(sys.base_prefix)"
if ($LASTEXITCODE -ne 0) { throw 'Install 64-bit Python 3.13 and the py launcher.' }
& py -3.13 -B -c "import sys; sys.path.insert(0,sys.argv[1]); import resources; resources.local_files('runtime')" $game
if ($LASTEXITCODE -ne 0) { throw 'Browser runtime verification failed. See packaging/README.md.' }

New-Item -ItemType Directory -Path $work | Out-Null
New-Item -ItemType Directory -Path $output -Force | Out-Null
Write-Host "Staging: $work"
$icon = Join-Path $work 'lantern.ico'
& "$PSScriptRoot\icon.ps1" -Destination $icon
$bundle = Join-Path $work 'app'
$pyi = @(
    '--onedir', '--windowed', '--noupx', '--name', 'ChaoshanPlanet', '--icon', $icon,
    '--workpath', "$work\objects", '--specpath', $work, '--distpath', $bundle,
    '--add-data', "$pythonRoot\LICENSE.txt:licenses",
    '--add-data', "$pythonRoot\tcl\tk8.6\license.terms:licenses"
)

# Only include the browser runtime and files the launcher needs at run time.
$files = @(
    'boot.js', 'motion_bridge.js', 'story_bridge.js', 'resources.json',
    'field.py', 'festival.py', 'motion.py', 'progress.py', 'story.py',
    'runtime/pyodide.mjs', 'runtime/pyodide.asm.js', 'runtime/pyodide.asm.wasm',
    'runtime/pyodide-lock.json', 'runtime/python_stdlib.zip', 'runtime/package.json',
    'runtime/CPython-LICENSE.txt', 'runtime/Pyodide-LICENSE.txt'
)
foreach ($file in $files) {
    $path = Join-Path $game $file
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) { throw "Missing build input: $path" }
    $dest = if ($file.StartsWith('runtime/')) { 'runtime' } else { '.' }
    $pyi += @('--add-data', ($path + ':' + $dest))
}
$oldConfig = $env:PYINSTALLER_CONFIG_DIR
try {
    $env:PYINSTALLER_CONFIG_DIR = Join-Path $work 'cache'
    & py -3.13 -B -m PyInstaller @pyi "$game\launcher.pyw"
    if ($LASTEXITCODE -ne 0) { throw 'PyInstaller did not finish.' }
} finally {
    $env:PYINSTALLER_CONFIG_DIR = $oldConfig
}

$payload = Join-Path $bundle 'ChaoshanPlanet'
foreach ($file in $files) {
    if ((Get-FileHash -LiteralPath "$payload\_internal\$file").Hash -ne (Get-FileHash -LiteralPath "$game\$file").Hash) {
        throw "Changed build input: $file"
    }
}
$unexpected = Get-ChildItem -LiteralPath $payload -Recurse -File |
    Where-Object { $_.Name -in @('index.html', 'test_local.zip', '00-submission.json') -or
                   $_.Extension -in @('.docx', '.pptx', '.glb', '.webp', '.mp3') }
if ($unexpected) { throw "Unexpected files in staged application: $unexpected" }
& $SetupCompiler '/Q' "/DPayload=$payload" "/DIconPath=$icon" "/O$output" "$PSScriptRoot\setup.iss"
if ($LASTEXITCODE -ne 0) { throw 'Inno Setup did not finish.' }
$setup = Get-Item -LiteralPath "$output\Chaoshan-Python-Setup-1.0.1-x64.exe"
Write-Host "Setup: $($setup.FullName)"
Write-Host "SHA256: $((Get-FileHash -LiteralPath $setup.FullName).Hash)"
