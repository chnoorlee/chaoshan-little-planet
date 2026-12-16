# 潮汕小星球 · Python 玩法移植

[在线试玩](https://chaoshan-play.vercel.app/?lang=zh) · [图解玩法](../docs/PLAY.md) · [Windows 安装](#windows-安装) · [从源码启动](#从源码启动) · [常见问题](#常见问题) · [看代码](#看代码) · [项目首页](../README.md)

原作 **Maker Jackie**。这是基于仓库里 Game Jam 构建的 Python 移植，采用 CPython / Pyodide 运行玩法，保留原来的 Three.js 场景、界面、声音、动画、碰撞场景查询和部分演出脚本。Codex 协助实现、测试和撰写说明。原作权属及素材使用范围见 [NOTICE.md](../NOTICE.md)。

## Windows 安装

Windows x64 用户只需要下载 [Chaoshan-Python-Setup-1.0.0-x64.exe](https://github.com/chnoorlee/chaoshan-little-planet/releases/download/python-v1.0.0/Chaoshan-Python-Setup-1.0.0-x64.exe)。安装包未签名，内置 Python 和 Pyodide，无需另下运行环境 ZIP。[发布页](https://github.com/chnoorlee/chaoshan-little-planet/releases/tag/python-v1.0.0)的 Assets 中也有校验文件 `SHA256SUMS.txt`。

1. 安装到当前用户目录。准备好支持 WebGL 的 Edge 或 Chrome，从开始菜单打开「潮汕小星球 · Python」，点「启动 Python 版」。
2. 首次运行会提示「获取原作资源」。**选「是」** 会从 GitHub 下载指定版本。已有获授权的原始 `test_local.zip`，可**选「否」** 并选择这个文件。网页、模型和音画素材单独获取，校验后缓存在 `%LOCALAPPDATA%\ChaoshanPlanet\v1`，以后可以离线启动。
3. **保持启动器开启**。看到「缘起」时，先点「出门去」关闭序章，再点标题页上的「出门去」。按 <kbd>E</kbd> 读完阿鸿的对话，看到 **1/6** 就能[去找阿豪](../docs/PLAY.md#去骑楼街找阿豪)。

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

[技术架构与模块调用图集](../docs/architecture/) · [主循环调用图](../docs/architecture/figures/03-call-graph.png) · [函数调用矩阵](../docs/architecture/figures/04-module-calls.png) · [课堂演示 PPTX](../docs/architecture/chaoshan-architecture.pptx) · [整册 PDF](../docs/architecture/chaoshan-architecture.pdf)

[从阿鸿入队开始读 Python](CODE_GUIDE.md) · 用入队、找鹅和转弯三个例子，跟着中文注释看函数的输入、判断和结果。

| 图解 | 高清图片 | 单页 PDF | 可编辑源图 | English |
| --- | --- | --- | --- | --- |
| 本机服务、浏览器和五个玩法模块如何分工 | [代码架构图](../docs/figures/python-architecture.png) | [PDF](../docs/figures/python-architecture.pdf) | [draw.io](../docs/figures/python-architecture.drawio) | [Architecture](../docs/figures/python-architecture-en.svg) |
| 阿鸿加入队伍后如何沿着主角的路线转弯 | [游戏流程图](../docs/figures/python-workflow.png) | [PDF](../docs/figures/python-workflow.pdf) | [draw.io](../docs/figures/python-workflow.drawio) | [Gameplay flow](../docs/figures/python-workflow-en.svg) |

| 文件 | 主要职责 |
| --- | --- |
| [game.py](game.py) 和 [resources.py](resources.py) | 校验支持的原始构建并提供本地文件。Python 版替换内存中的指定方法，原版保持原样。 |
| [boot.js](boot.js)、[motion_bridge.js](motion_bridge.js) 和 [story_bridge.js](story_bridge.js) | 在窗口内载入 CPython，并在浏览器与 Python 之间传递对象。 |
| [motion.py](motion.py) 和 [field.py](field.py) | 角色在球面上的移动、队伍轨迹采样、导航和时钟。 |
| [story.py](story.py) 和 [progress.py](progress.py) | 任务、可用互动、队员及存档。 |
| [festival.py](festival.py) | 捶牛肉丸、练对槌和冲工夫茶的互动判定。 |
| [replay.py](replay.py) | 用同一条行走轨迹核对线性查找和实际使用的二分查找。 |

## 不加载 3D 场景也能做的实验

```text
python replay.py --output result.json
python -m unittest discover -v
```

详见 [REPLAY.md](REPLAY.md)。这项实验直接调用游戏的 `field.sample()`，衡量查找距离字段的读取次数。原作就有二分查找，实验没有测量帧率。不同设备和调度时机仍可能影响气泡与人物朝向。
