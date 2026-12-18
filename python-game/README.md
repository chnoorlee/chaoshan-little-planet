# 《潮汕小星球》Python 版

[在线 Python 版](https://chaoshan-play.vercel.app/?engine=python&lang=zh) · [扫码兼容版](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh) · [图解玩法](../docs/PLAY.md) · [Windows 安装](#windows-安装) · [从源码启动](#从源码启动) · [常见问题](#常见问题) · [看代码](#看代码) · [项目首页](../README.md)

这个版本以 **Maker Jackie** 制作的《潮汕小星球》Game Jam 版为基础，由 **李永志** 制作。角色怎么走、队员怎么跟、任务怎么推进，主要由 Python 处理。浏览器通过 Pyodide 运行 CPython。原作的 Three.js 场景、界面、声音、动画、碰撞检测所需的场景查询和部分剧情演出脚本都保留了下来。

Codex 协助实现、测试和编写文档。原作署名和素材使用范围见 [NOTICE.md](../NOTICE.md)。

## Windows 安装

在 64 位 Windows 上，下载 [Chaoshan-Python-Setup-1.0.1-x64.exe](https://github.com/chnoorlee/chaoshan-little-planet/releases/download/python-v1.0.1/Chaoshan-Python-Setup-1.0.1-x64.exe) 即可。安装包未签名，内置 Python 和 Pyodide，原作资源在首次运行时另行获取。需要核对安装包时，可在[发布页](https://github.com/chnoorlee/chaoshan-little-planet/releases/tag/python-v1.0.1)的 **Assets** 下下载 [SHA256SUMS.txt](https://github.com/chnoorlee/chaoshan-little-planet/releases/download/python-v1.0.1/SHA256SUMS.txt)。

1. **安装并启动。** 如果装过旧版，先退出启动器。安装程序会把游戏装到当前用户目录。请准备好支持 WebGL 的 Edge 或 Chrome，从开始菜单打开「潮汕小星球 · Python」，点「启动 Python 版」。
2. **获取原作资源。** 第一次运行时，启动器会询问是否从 GitHub 下载游戏资源。点「是」可从 GitHub 下载指定版本。如果已经有获授权的原始 `test_local.zip`，点「否」后选中这个文件即可。网页、模型、图片和音频通过校验后会缓存在 `%LOCALAPPDATA%\ChaoshanPlanet\v1`，以后可以离线玩。
3. **跟阿鸿出门。** 玩的时候请保持启动器开启。如果看到「缘起」，先点「出门去」合上序章，再点标题页的「出门去」。按 <kbd>E</kbd> 读完开场对白，看到 **1/6** 后，就能[去渔港帮阿海找鹅](../docs/PLAY.md#去渔港找阿海)，也可以[先去找阿豪](../docs/PLAY.md#去骑楼街找阿豪)。

第一次点「出门去」时，游戏会开始加载原版古筝曲《Roaming》。对话时音乐会轻一些，进村后接着播放。之前关过声音的话，记得在游戏设置里重新打开。

想体验原作的网页版，在启动器里点「打开网页版」即可。以后如果要卸载，在 Windows 设置里找到「已安装的应用」。卸载后，资源缓存和浏览器里的存档都会保留。

## 从源码启动

先安装 Python 3.10 或更高版本，准备好支持 WebGL 的浏览器。下面的命令都在 **`python-game/` 目录**里运行。如果终端还在仓库根目录，先执行 `cd python-game`。

```bash
python game.py
```

浏览器会自动打开游戏。游玩时请保持终端开启，退出时在终端按 <kbd>Ctrl</kbd> + <kbd>C</kbd>。

本机服务只用到了 Python 标准库。完整仓库已包含 Pyodide 0.28.3。授权信息和源码见 [Pyodide 许可](runtime/Pyodide-LICENSE.txt)、[CPython 许可](runtime/CPython-LICENSE.txt) 和[上游源码](https://github.com/pyodide/pyodide/tree/0.28.3)。

| 想做什么 | 命令 |
| --- | --- |
| 打开版本选择器 | `python launcher.pyw`，需要 Tk。Windows 也可双击仓库根目录的 [PLAY.cmd](../PLAY.cmd) |
| 运行原版网页 | `python game.py --html` |
| 只启动本机服务，手动打开终端显示的网址 | `python game.py --serve` |

## 常见问题

- **提示缺少资源怎么办？** 如果只复制了 `python-game/` 目录，先运行 `python game.py --prepare`，让程序下载并校验缺少的文件，再运行 `python game.py`。游戏资源会从[指定版本](https://github.com/chnoorlee/chaoshan-little-planet/tree/da438c5f8b275d547d62e0dabb843e4be344f698)下载。手里已有原始 `test_local.zip` 的话，也可以把它放在 `game.py` 旁边。
- **端口被占用怎么办？** 先看看游戏是不是已经开着了。要临时换个端口，可以运行 `python game.py --serve --port 0`，再用浏览器打开终端显示的网址。
- **为什么找不到上次的进度？** 本机 Python 版的默认地址是 `127.0.0.1:18763`，网页版是 `127.0.0.1:18762`。两个端口的存档各自独立。换浏览器也可能看不到上次的进度，请用[原来的浏览器和地址](../docs/PLAY.md#继续上次的游戏)再试。

## 看代码

第一次读这个项目，可以从[阿鸿入队和阿海找鹅](CODE_GUIDE.md)这两个例子开始。想知道一次按键怎么让角色动起来，先看[系统架构图](../docs/figures/python-architecture-wide.png)。想看人齐了以后怎样开始巡游，再看[主线流程图](../docs/figures/project-workflow-wide.png)。

[两页投屏版 PDF](../docs/figures/python-overview-wide.pdf) · [架构图源文件](../docs/figures/python-architecture-wide.drawio) · [流程图源文件](../docs/figures/project-workflow-wide.drawio)

[技术架构与模块调用图集](../docs/architecture/) · [主循环调用图](../docs/architecture/figures/03-call-graph.png) · [函数调用矩阵](../docs/architecture/figures/04-module-calls.png) · [课堂演示 PPTX](../docs/architecture/chaoshan-architecture.pptx) · [整册 PDF](../docs/architecture/chaoshan-architecture.pdf)

想试着改代码，可以按下面的图和文件分工查找。导出试玩站点请看[移动端构建说明](mobile/README.md)，制作安装包请看 [Windows 打包说明](packaging/README.md)。

| 图解 | 高清图片 | PDF | 可编辑源图 | English |
| --- | --- | --- | --- | --- |
| Python 桌面版技术架构 | [C4 容器图](../docs/figures/python-architecture.png) · [组件图](../docs/figures/python-components.png) | [两页 PDF](../docs/figures/python-architecture.pdf) | [双语 draw.io](../docs/figures/python-architecture.drawio) | [Containers](../docs/figures/python-architecture-en.svg) · [Components](../docs/figures/python-components-en.svg) · [PDF](../docs/figures/python-architecture-en.pdf) |
| 从启动、读档到五站巡游和主线结局 | [项目流程图](../docs/figures/project-workflow.png) | [PDF](../docs/figures/project-workflow.pdf) | [双语 draw.io](../docs/figures/project-workflow.drawio) | [Project flowchart](../docs/figures/project-workflow-en.svg) |
| 阿鸿如何入队并沿着主角的路线转弯 | [入队与跟随流程图](../docs/figures/python-workflow.png) | [PDF](../docs/figures/python-workflow.pdf) | [双语 draw.io](../docs/figures/python-workflow.drawio) | [How Ahong joins and follows](../docs/figures/python-workflow-en.svg) |

| 文件 | 主要职责 |
| --- | --- |
| [game.py](game.py) 和 [resources.py](resources.py) | 校验原作资源，在本机提供游戏文件。Python 版只改写内存里的副本，磁盘上的原始文件保持不变。 |
| [boot.js](boot.js)、[motion_bridge.js](motion_bridge.js) 和 [story_bridge.js](story_bridge.js) | 在浏览器中加载 CPython，负责 JavaScript 和 Python 之间的数据传递。 |
| [motion.py](motion.py) 和 [field.py](field.py) | 角色在球面上的移动、队伍轨迹采样、导航和时钟。 |
| [story.py](story.py) 和 [progress.py](progress.py) | 判断当前任务、可选操作和队员能否入队，读写剧情和位置数据。 |
| [festival.py](festival.py) | 判断捶牛肉丸、练对槌、打英歌和分工夫茶的时机与成绩。 |
