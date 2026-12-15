@echo off
setlocal
cd /d "%~dp0"
where pythonw.exe >nul 2>nul
if errorlevel 1 (
    echo Python 3.10 or newer with Tcl/Tk is required.
    pause
    exit /b 1
)
start "" pythonw.exe -B -X utf8 "python-game\launcher.pyw"
