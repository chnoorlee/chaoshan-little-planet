#define Title "潮汕小星球 · Python"
#define AppExe "ChaoshanPlanet.exe"
#define Version "1.0.0"
#define Project "https://github.com/chnoorlee/chaoshan-little-planet"

[Setup]
AppId={{529CD5A7-78F6-4E76-B9B3-310A2DC3D715}
AppName={#Title}
AppVersion={#Version}
AppPublisher=chnoorlee
AppPublisherURL={#Project}
AppSupportURL={#Project}/issues
AppUpdatesURL={#Project}/releases
VersionInfoVersion={#Version}.0
VersionInfoDescription=Chaoshan Little Planet - Python Launcher
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
PrivilegesRequired=lowest
DefaultDirName={localappdata}\Programs\ChaoshanPlanet
DefaultGroupName={#Title}
DisableProgramGroupPage=yes
AllowNoIcons=yes
DisableWelcomePage=no
UninstallDisplayIcon={app}\{#AppExe}
SetupIconFile={#IconPath}
WizardStyle=modern
OutputBaseFilename=Chaoshan-Python-Setup-{#Version}-x64
SolidCompression=yes
Compression=lzma2

[Tasks]
Name: desktopicon; Description: "在桌面创建快捷方式"; Flags: unchecked

[Files]
Source: "{#Payload}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs
Source: "NOTICES.txt"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\{#Title}"; Filename: "{app}\{#AppExe}"
Name: "{userdesktop}\{#Title}"; Filename: "{app}\{#AppExe}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#AppExe}"; Description: "启动{#Title}"; Flags: nowait postinstall skipifsilent

[Messages]
SetupWindowTitle=安装 %1
SetupAppTitle=安装
UninstallAppTitle=卸载
UninstallAppFullTitle=卸载 %1
ButtonBack=上一步(&B)
ButtonNext=下一步(&N)
ButtonInstall=安装(&I)
ButtonOK=确定
ButtonYes=是(&Y)
ButtonNo=否(&N)
ButtonCancel=取消
ButtonFinish=完成(&F)
ButtonWizardBrowse=浏览(&R)…
WelcomeLabel1=安装 [name]
WelcomeLabel2=本程序包含双版本启动器、Python 玩法模块及运行环境，无需另装 Python。%n%n原作由 Maker Jackie 制作。安装程序不含原版游戏素材。首次运行时，请按提示选择匹配的资源包或从 GitHub 获取资源。%n%n请使用支持 WebGL 的浏览器。
ClickNext=点击“下一步”继续安装。
WizardSelectDir=选择安装位置
SelectDirDesc=安装到哪个文件夹？
SelectDirLabel3=安装程序会把 [name] 安装到以下位置。
SelectDirBrowseLabel=点击“下一步”继续，或点击“浏览”选择其他文件夹。
DiskSpaceMBLabel=安装至少需要 [mb] MB 可用空间。
WizardSelectTasks=选择附加任务
SelectTasksDesc=选择快捷方式
SelectTasksLabel2=按需勾选下列选项，然后点击“下一步”。
WizardReady=准备安装
ReadyLabel1=现在可以开始安装 [name]。
ReadyLabel2a=点击“安装”开始，或返回上一步修改设置。
ReadyLabel2b=点击“安装”开始。
ReadyMemoDir=安装位置
ReadyMemoGroup=开始菜单
ReadyMemoTasks=附加任务
WizardPreparing=正在准备
PreparingDesc=即将安装 [name]。
WizardInstalling=正在安装
InstallingLabel=请等待 [name] 安装完成。
StatusCreateDirs=正在创建文件夹…
StatusExtractFiles=正在解压文件…
StatusCreateIcons=正在创建快捷方式…
StatusCreateRegistryEntries=正在写入卸载信息…
StatusSavingUninstall=正在保存卸载信息…
StatusRunProgram=即将完成…
FinishedHeadingLabel=[name] 安装完成
FinishedLabel=现在可以从开始菜单打开启动器，选择网页版或 Python 版。
FinishedLabelNoIcons=运行安装目录中的 ChaoshanPlanet.exe 即可开始。
ClickFinish=点击“完成”退出安装向导。
