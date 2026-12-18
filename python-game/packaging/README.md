# 制作 Windows 安装包

只想安装游戏，可以直接去 [Releases](https://github.com/chnoorlee/chaoshan-little-planet/releases) 下载安装包，按[安装说明](../README.md#windows-安装)操作。安装程序只为当前用户安装启动器、浏览器里的 Python 运行环境和游戏逻辑代码。原作资源需在首次启动时从 GitHub 下载，或从兼容的本地压缩包导入。

## 在本机打包

打包需要 64 位 Windows、Python 3.13 x64、Tcl/Tk、Windows 版 Python 启动器（`py`）、PowerShell 和 Inno Setup 6。已测试的版本为 Python 3.13.9 和 PyInstaller 6.22.0。

在仓库根目录打开 PowerShell。先安装 PyInstaller，再检查浏览器所需的运行环境。

```powershell
py -3.13 -m pip install PyInstaller==6.22.0
py -3.13 -B -c "import sys; sys.path.insert(0,'python-game'); import resources; print(len(resources.local_files('runtime')))"
```

第二条命令应输出 `8`。完整仓库已包含这 8 个文件。如果本地缺少文件，下载 [Planet-Python-Runtime-1.0.0.zip](https://github.com/chnoorlee/chaoshan-little-planet/releases/download/python-v1.0.0/Planet-Python-Runtime-1.0.0.zip)，将 8 个文件直接解压到 `python-game/runtime/` 下，再检查一次。

确认文件齐全后，在同一个终端运行打包脚本。

```powershell
.\python-game\packaging\build.ps1
```

如果 Inno Setup 装在其他位置，可以在命令末尾加上 `-SetupCompiler 'D:\Tools\Inno Setup 6\ISCC.exe'`，将示例路径换成本机的实际路径。

每次打包都会在 `_build/win/` 下新建一个临时目录。加上 `-Trial` 参数试打包时，安装包就留在这个目录里。正式打包会生成 `dist/Chaoshan-Python-Setup-1.0.1-x64.exe` 并输出 SHA-256 校验值。脚本不会自动签名或上传安装包。

## 发布前检查

用一个新的 Windows 测试账户安装游戏，测试机上无需预装 Python。保持启动器开启，分别启动 Python 版和网页版，确认两个版本都能进入标题页。各玩一段再重新打开，检查两份存档是否相互独立。最后从 Windows 设置中卸载程序。游戏进度由浏览器单独保存。
