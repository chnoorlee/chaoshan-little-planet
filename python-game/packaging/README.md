# Building the Windows launcher

For an existing installation, use [Releases](https://github.com/chnoorlee/chaoshan-little-planet/releases). The setup wizard runs for the current user. It installs the Python launcher, browser runtime and gameplay code. At first launch, select a compatible local game archive or use the GitHub option. The installer does not bundle the original game.

## Developer build

Use 64-bit Windows with Python 3.13 x64, Tcl/Tk, the Windows Python launcher, PowerShell and Inno Setup 6. This build was tested with Python 3.13.9 and PyInstaller 6.22.0.

1. From the checkout root, run `py -3.13 -m pip install PyInstaller==6.22.0`.
2. Extract [Planet-Python-Runtime-1.0.0.zip](https://github.com/chnoorlee/chaoshan-little-planet/releases/download/python-v1.0.0/Planet-Python-Runtime-1.0.0.zip) so all eight files are directly inside `python-game/runtime/`. Check them from the repository root with `py -3.13 -B -c "import sys; sys.path.insert(0,'python-game'); import resources; print(len(resources.local_files('runtime')))"`. Expect 8.
3. In PowerShell, run `.\python-game\packaging\build.ps1`. To select a different compiler, append `-SetupCompiler 'D:\Tools\Inno Setup 6\ISCC.exe'`.

Each run creates a fresh staging folder under `_build/win/`. The `-Trial` switch keeps the installer inside that folder. A release build writes `dist/Chaoshan-Python-Setup-1.0.0-x64.exe` and prints its SHA-256 digest. The script does not upload or sign the installer.

## Release check

Install in a clean Windows test profile, launch both editions and keep the launcher open. Verify that reaching the title screen without a system Python installation works and that a saved game stays in its own edition. Uninstall through Windows Settings. The browser keeps game progress separately from the installed files.
