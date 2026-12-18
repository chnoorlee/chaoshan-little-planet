# 潮汕小星球 · Python 玩法移植

[在线 Python 版](https://chaoshan-play.vercel.app/?engine=python&lang=zh) · [扫码兼容版](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh) · [图解玩法](../docs/PLAY.md) · [Windows 安装](#windows-安装) · [从源码启动](#从源码启动) · [常见问题](#常见问题) · [看代码](#看代码) · [项目首页](../README.md)

原作 **Maker Jackie**。这是基于仓库里 Game Jam 构建的 Python 移植，采用 CPython / Pyodide 运行玩法，保留原来的 Three.js 场景、界面、声音、动画、碰撞场景查询和部分演出脚本。Codex 协助实现、测试和撰写说明。原作权属及素材使用范围见 [NOTICE.md](../NOTICE.md)。

## Windows 安装

Windows x64 用户只需要下载 [Chaoshan-Python-Setup-1.0.1-x64.exe](https://github.com/chnoorlee/chaoshan-little-planet/releases/download/python-v1.0.1/Chaoshan-Python-Setup-1.0.1-x64.exe)。安装包未签名，内置 Python 和 Pyodide，无需另下运行环境 ZIP。[发布页](https://github.com/chnoorlee/chaoshan-little-planet/releases/tag/python-v1.0.1)的 Assets 中也有[校验文件 `SHA256SUMS.txt`](https://github.com/chnoorlee/chaoshan-little-planet/releases/download/python-v1.0.1/SHA256SUMS.txt)。升级前先退出旧版启动器。

1. 安装到当前用户目录。准备好支持 WebGL 的 Edge 或 Chrome，从开始菜单打开「潮汕小星球 · Python」，点「启动 Python 版」。
2. 首次运行会提示「获取原作资源」。**选「是」** 会从 GitHub 下载指定版本。已有获授权的原始 `test_local.zip`，可**选「否」** 并选择这个文件。网页、模型和音画素材单独获取，校验后缓存在 `%LOCALAPPDATA%\ChaoshanPlanet\v1`，以后可以离线启动。
3. **保持启动器开启**。看到「缘起」时，先点「出门去」关闭序章，再点标题页上的「出门去」。按 <kbd>E</kbd> 读完阿鸿的对话，看到 **1/6** 就能[去找阿豪](../docs/PLAY.md#去骑楼街找阿豪)。

第一次点「出门去」就会开始加载原版古筝曲《Roaming》。对话时音乐会变轻，进村后接着播放。如果之前关过声音，请在游戏设置里重新打开。

想对照原版，可以在启动器中点「打开网页版」。从 Windows 的「已安装的应用」卸载后，资源缓存和浏览器存档会保留。

## 从源码启动

准备 Python 3.10 或更高版本和支持 WebGL 的浏览器。以下命令都在 **`python-game/` 目录**运行。如果终端还在仓库根目录，先运行 `cd python-game`。

```bash
python game.py
```

游戏会自动打开。游玩时保留终端，退出时按 <kbd>Ctrl</kbd> + <kbd>C</kbd>。本机服务只用 Python 标准库。完整仓库已带 Pyodide 0.28.3，详见 [Pyodide 许可](runtime/Pyodide-LICENSE.txt)、[CPython 许可](runtime/CPython-LICENSE.txt) 和 [上游源码](https://github.com/pyodide/pyodide/tree/0.28.3)。

| 想做什么 | 命令 |
| --- | --- |
| 打开版本选择器 | `python launcher.pyw`，需要 Tk。Windows 也可双击仓库根目录的 [PLAY.cmd](../PLAY.cmd) |
| 运行原版网页 | `python game.py --html` |
| 只启动本机服务，自己打开终端显示的网址 | `python game.py --serve` |

## 常见问题

- **提示缺少资源？** 如果只复制了本目录，先运行 `python game.py --prepare` 下载并校验缺少的文件，再运行 `python game.py`。也可将原始 `test_local.zip` 放在 `game.py` 旁边。自动下载使用[指定版本](https://github.com/chnoorlee/chaoshan-little-planet/tree/da438c5f8b275d547d62e0dabb843e4be344f698)。
- **端口被占用？** 先检查是否已经启动过游戏。需要临时端口时，运行 `python game.py --serve --port 0`，在浏览器中打开终端给出的网址。
- **找不到进度？** 默认情况下，Python 版使用 `127.0.0.1:18763`，网页版使用 `127.0.0.1:18762`。浏览器和端口不同，看到的存档也会不同。回到[上次的浏览器和地址](../docs/PLAY.md#继续上次的游戏)再试。

## 看代码

先看[横版系统架构图](../docs/figures/python-architecture-wide.png)，跟着一次按键看 Python 如何更新画面中的角色。再看[主线流程图](../docs/figures/project-workflow-wide.png)，找出招募和巡游各自在什么条件下结束。

[两页投屏版 PDF](../docs/figures/python-overview-wide.pdf) · [架构图源文件](../docs/figures/python-architecture-wide.drawio) · [流程图源文件](../docs/figures/project-workflow-wide.drawio)

[技术架构与模块调用图集](../docs/architecture/) · [主循环调用图](../docs/architecture/figures/03-call-graph.png) · [函数调用矩阵](../docs/architecture/figures/04-module-calls.png) · [课堂演示 PPTX](../docs/architecture/chaoshan-architecture.pptx) · [整册 PDF](../docs/architecture/chaoshan-architecture.pdf)

[从阿鸿入队开始读 Python](CODE_GUIDE.md) · 用入队、找鹅和转弯三个例子，跟着中文注释看函数的输入、判断和结果。

| 图解 | 高清图片 | PDF | 可编辑源图 | English |
| --- | --- | --- | --- | --- |
| Python 桌面版技术架构 | [C4 容器图](../docs/figures/python-architecture.png) · [组件图](../docs/figures/python-components.png) | [两页 PDF](../docs/figures/python-architecture.pdf) | [双语 draw.io](../docs/figures/python-architecture.drawio) | [Containers](../docs/figures/python-architecture-en.svg) · [Components](../docs/figures/python-components-en.svg) · [PDF](../docs/figures/python-architecture-en.pdf) |
| 从启动、读档到五站巡游和主线结局 | [项目流程图](../docs/figures/project-workflow.png) | [PDF](../docs/figures/project-workflow.pdf) | [双语 draw.io](../docs/figures/project-workflow.drawio) | [Project flowchart](../docs/figures/project-workflow-en.svg) |
| 阿鸿如何入队并沿着主角的路线转弯 | [入队与跟随流程图](../docs/figures/python-workflow.png) | [PDF](../docs/figures/python-workflow.pdf) | [双语 draw.io](../docs/figures/python-workflow.drawio) | [How Ahong joins and follows](../docs/figures/python-workflow-en.svg) |

| 文件 | 主要职责 |
| --- | --- |
| [game.py](game.py) 和 [resources.py](resources.py) | 校验支持的原始构建并提供本地文件。Python 版替换内存中的指定方法，原版保持原样。 |
| [boot.js](boot.js)、[motion_bridge.js](motion_bridge.js) 和 [story_bridge.js](story_bridge.js) | 在窗口内载入 CPython，并在浏览器与 Python 之间传递对象。 |
| [motion.py](motion.py) 和 [field.py](field.py) | 角色在球面上的移动、队伍轨迹采样、导航和时钟。 |
| [story.py](story.py) 和 [progress.py](progress.py) | 任务、可用互动、队员及存档。 |
| [festival.py](festival.py) | 捶牛肉丸、练对槌和冲工夫茶的互动判定。 |
