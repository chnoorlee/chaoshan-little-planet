# 潮汕小星球 · Python 玩法移植

原作 **Maker Jackie**。这是基于仓库里 Game Jam 构建的 Python 移植，采用 CPython / Pyodide 运行玩法，保留原来的 Three.js 场景、界面、声音、动画、碰撞场景查询和部分演出脚本。Codex 协助实现、测试和撰写说明。原作权属及素材使用范围见 [NOTICE.md](../NOTICE.md)。

## Windows 安装

在 [Releases](https://github.com/chnoorlee/chaoshan-little-planet/releases/tag/python-v1.0.0) 下载 `Chaoshan-Python-Setup-1.0.0-x64.exe`。安装到当前用户目录即可，运行时已内置，需要支持 WebGL 的 Edge 或 Chrome。安装程序未签名。

1. 从开始菜单打开「潮汕小星球 · Python」，点击「启动 Python 版」。
2. 首次运行按提示选择从 GitHub 读取固定版本，或导入有权使用的本地原包 `test_local.zip`。安装包不含原作网页构建和音画素材。资源核验后缓存在 `%LOCALAPPDATA%\ChaoshanPlanet\v1`，以后可以离线启动。
3. 点「出门去」，按 E 推进对话，看到阿鸿入队后用 WASD 走动。Shift 跑，空格喊人，J 打开收藏夹，M 看地图。
4. 启动器内点「打开网页版」即可对照。两个窗口使用不同本地端口和存档。游玩期间保持启动器开启。

卸载使用 Windows 的已安装应用。资源缓存及浏览器存档单独保留，以便重装后继续使用。临时端口或不同浏览器可能显示另一份进度。

## 从源码启动

在完整仓库根目录双击 `PLAY.cmd`，或在本目录使用 Python 3.10 及以上版本执行以下命令。启动器需要 Tk，命令行服务只用标准库。仓库已带 Pyodide 0.28.3 的浏览器运行环境，详见 [Pyodide 许可](runtime/Pyodide-LICENSE.txt)、[CPython 许可](runtime/CPython-LICENSE.txt) 和 [上游源码](https://github.com/pyodide/pyodide/tree/0.28.3)。

```text
python launcher.pyw
python game.py
python game.py --html
```

三个命令分别打开选择器、Python 版和原版。运行其中一个即可。命令行加 `--serve` 可只启动本机 HTTP 服务，按 Ctrl+C 退出。原版和 Python 版默认使用 127.0.0.1 的 18762 与 18763 端口。请使用原始构建，兼容版本的提交号为 `da438c5f8b275d547d62e0dabb843e4be344f698`。单独复制本目录时，执行 `python game.py --prepare` 可从 GitHub 下载缺失内容并校验。也可以将原始 ZIP 放在 game.py 旁边。

## 看代码

[查看桌面版架构图](../docs/figures/python-architecture.png) · [单页 PDF](../docs/figures/python-architecture.pdf) · [draw.io 源图](../docs/figures/python-architecture.drawio)

| 文件 | 主要职责 |
| --- | --- |
| game.py 和 resources.py | 校验支持的原始构建并提供本地文件。Python 版替换内存中的指定方法，原版保持原样。 |
| boot.js 和 *_bridge.js | 在窗口内载入 CPython，并在浏览器与 Python 之间传递对象。 |
| motion.py 和 field.py | 角色在球面上的移动、队伍轨迹采样、导航和时钟。 |
| story.py 和 progress.py | 任务、可用互动、队员及存档。 |
| festival.py | 拍纸牌、节拍和工夫茶的互动判定。 |
| replay.py | 用同一条行走轨迹核对线性查找和实际使用的二分查找。 |

## 不加载 3D 场景也能做的实验

```text
python replay.py --output result.json
python -m unittest discover -v
```

详见 [REPLAY.md](REPLAY.md)。这项实验直接调用游戏的 `field.sample()`，衡量查找距离字段的读取次数。原作就有二分查找，实验没有测量帧率。不同设备和调度时机仍可能影响气泡与人物朝向。
