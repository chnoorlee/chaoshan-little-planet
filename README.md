<h1 align="center">潮汕小星球　Chaoshan Little Planet</h1>

<p align="center">今晚，阿鸿最后一次当头槌。天黑前，陪他走街串巷，把少年英歌队的六个人喊齐。</p>

<p align="center">
  <strong><a href="https://chaoshan-play.vercel.app/?lang=zh">在线试玩</a></strong> · <a href="https://chaoshan-play.vercel.app/?lang=en">Play in English</a> · <a href="https://github.com/chnoorlee/chaoshan-little-planet/releases/tag/python-v1.0.0">Windows 下载</a>
</p>

<p align="center">
  <a href="https://chaoshan-play.vercel.app/"><img src="docs/media/play-title.jpg" width="68%" alt="点击试玩。潮汕小星球标题画面，左侧是出门去，右侧是环绕小星球的街巷。"></a><a href="https://chaoshan-play.vercel.app/?v=3ace1e8"><img src="docs/figures/play-qr.png" width="31%" alt="手机扫码或点击进入 Python 试玩版"></a><br>
  点图或扫码试玩 Python 版，手机建议横屏。
</p>

<p align="center">
  <a href="docs/PLAY.md">图解玩法</a> · <a href="#本地运行">本地运行</a> · <a href="docs/architecture/">技术架构与模块调用图集</a> · <a href="#python-桌面版架构">桌面架构图</a> · <a href="#阿鸿入队与跟随流程">游戏流程图</a> · <a href="#离线重放">离线重放</a>
</p>

## 第一站，去骑楼街找阿豪

1. **点「出门去」**。按 <kbd>E</kbd> 读完阿鸿的四段对话，手机点「继续」，最后点「好」。左上角显示 **1/6**，阿鸿就会跟上来。
2. **找到阿豪**。按 <kbd>M</kbd> 或点地球图标。竖屏先展开「地点列表」，再切到「人物」，点阿豪旁边的「去」。
3. **在窗下喊人**。看到「阿豪 · 喊人」时，按 <kbd>E</kbd> 或点右下角的「互动」。阿嬷喊「嘘」后，去问楼下粿条店的阿叔。

> 电脑用 **WASD** 移动，手机用左下摇杆。在街上，空格和「喊」用于自由喊话。推进任务要按 **E** 或点「互动」。

[看操作截图](docs/PLAY.md#去骑楼街找阿豪) · [查队员线索](docs/PLAY.md#队员线索) · [继续上次的游戏](docs/PLAY.md#继续上次的游戏)

<details>
<summary>English quick start</summary>

[Play in English](https://chaoshan-play.vercel.app/?lang=en). Choose **Head out** and press **E** through Ahong’s four lines. On mobile, tap **Continue**, then **OK** on the last line. At **1/6**, he’ll follow you. Walk with **WASD** or the left joystick.

Press **M** or tap the globe. In portrait mode, expand **Place list** first. Open **People** and select **Go** next to **Ahao**. When you see **Ahao · Call out**, press **E** or tap **Interact**. If Grandma stops you, talk to the noodle vendor downstairs. Return to the same browser and site to continue your game.

[Python architecture](docs/figures/python-architecture-en.svg) · [Gameplay flow](docs/figures/python-workflow-en.svg)

</details>

## 本地运行

### Windows x64

在 [Releases](https://github.com/chnoorlee/chaoshan-little-planet/releases/tag/python-v1.0.0) 里选 `Chaoshan-Python-Setup-1.0.0-x64.exe`。安装包未签名，已内置 Python。点「启动 Python 版」，首次按提示下载或导入原作资源。校验并缓存后可离线玩。游玩时保持启动器开启。

[分步安装说明](python-game/README.md#windows-安装) · [启动与存档问题](python-game/README.md#常见问题)

### 从源码启动

需要 Python 3.10+ 和支持 WebGL 的浏览器。[下载源码](https://github.com/chnoorlee/chaoshan-little-planet/archive/refs/heads/main.zip)并解压，在包含 `PLAY.cmd` 的目录运行以下命令，游戏会自动打开。退出时在终端按 <kbd>Ctrl</kbd> + <kbd>C</kbd>。

```bash
python python-game/game.py
```

Windows 装有 Python 和 Tk 时，也可以在解压后双击 `PLAY.cmd` 选择版本。在线试玩和本地版本各自存档。

<details>
<summary>对照网页版与 Python 版</summary>

- [GitHub Pages 网页版](https://chnoorlee.github.io/chaoshan-little-planet/?lang=zh) 用 JavaScript 运行玩法。本地可运行 `python python-game/game.py --html` 打开同一构建。
- 网页版和本地桌面版带有[「缘」主题层](gamejam/theme.js)。首次遇到「缘起」时，先点「出门去」关闭序章，再从标题页进入游戏。右侧「缘」显示入队进度，六人聚齐后显示「缘圆」。
- 用 `python serve.py 8080` 预览静态站点，打开 [本机网页](http://127.0.0.1:8080/)。可加 `?lang=zh`、`?lang=en` 或 `?skipintro=1` 切换语言或跳过序章。

</details>

## 技术架构与模块调用

[十张图逐页看源码](docs/architecture/) · [课堂演示 PPTX](docs/architecture/chaoshan-architecture.pptx) · [带书签的 PDF](docs/architecture/chaoshan-architecture.pdf) · [可编辑 draw.io 合集](docs/architecture/chaoshan-architecture.drawio)

[![潮汕小星球技术总览，含浏览器架构、交还狮头鹅的调用时序、五个 Python 模块与主线流程。](docs/architecture/figures/01-overview.png)](docs/architecture/)

想追踪一次按键会运行哪些代码，可以先看[模块调用关系图](docs/architecture/figures/03-call-graph.png)，再沿着[互动流程](docs/architecture/figures/07-interaction.png)看阿海如何入队。图集还包括扫码启动、球面跟随、主线分支、小游戏和存档恢复。

## Python 桌面版架构

[`game.py`](python-game/game.py) 在本机提供文件，[`boot.js`](python-game/boot.js) 用 Pyodide 在浏览器内加载五个 Python 玩法模块。玩家按下 **W** 时，JavaScript 把输入交给 Python，Python 更新人物的位置和朝向，Three.js 绘制画面。整个过程在浏览器里完成，无需每帧请求本机服务。

![Python 桌面版架构图。本机服务提供文件，浏览器内的 Python 负责移动、跟队、剧情、进度和小游戏。JavaScript 连接输入与存储，Three.js 绘制画面。](docs/figures/python-architecture.png)

[高清架构图](docs/figures/python-architecture.png) · [单页 PDF](docs/figures/python-architecture.pdf) · [draw.io 源图](docs/figures/python-architecture.drawio) · [English](docs/figures/python-architecture-en.svg) · [按功能找源码](python-game/README.md#看代码)

## 阿鸿入队与跟随流程

**拐过街角，阿鸿为什么会跟着转弯？** 新游戏里，按 **E** 读完开场对话，[`recruit("ahong")`](python-game/progress.py#L137) 把阿鸿加入名单。按 **W** 往前走，再按 **A** 转弯。阿鸿会沿着你走过的路线跟上来。

![阿鸿入队与跟随流程图。主角移动后，程序判断是否追加轨迹点。两条分支都会继续计算跟随目标、更新阿鸿的位置并绘制下一帧。](docs/figures/python-workflow.png)

[高清流程图](docs/figures/python-workflow.png) · [单页 PDF](docs/figures/python-workflow.pdf) · [draw.io 源图](docs/figures/python-workflow.drawio) · [English](docs/figures/python-workflow-en.svg) · [中文代码阅读指南](python-game/CODE_GUIDE.md)

从右上角的「移动主角」开始看这一帧。[`move()`](python-game/motion.py#L218) 更新主角位置，[`record()`](python-game/field.py#L69) 在主角离上一个轨迹点至少 0.1 个单位时追加新点。即使这一帧没有新点，[`follow()`](python-game/field.py#L98) 仍会调用 [`sample()`](python-game/field.py#L75)，从最新记录点沿原路回退 1 个单位，算出阿鸿要走向的目标。可以用[转弯测试](python-game/test_replay.py#L25)核对这个坐标。

## 离线重放

只想验证队友跟随算法，可以直接在仓库根目录运行。两条命令都只用 Python 标准库。

```bash
python python-game/replay.py
python -m unittest discover -s python-game
```

默认路线共 90 帧，6 名队员合计查询 540 次。两种查找方法得到的目标坐标一致，`max_position_error` 为 `0.0`。[重放实验](python-game/REPLAY.md)比较的是距离字段的读取次数，不能据此推断帧率。

<details>
<summary>仓库目录与测试工具</summary>

| 要找的内容 | 入口 |
| --- | --- |
| Python 玩法、启动器和测试 | [python-game/](python-game/) |
| 网页入口与构建文件 | [index.html](index.html) · [assets/](assets/) · [gamejam/](gamejam/) |
| 场景与收藏 | [模型](models/) · [地面](ground/) · [贴图](textures/) · [插画卡](cards/) · [声音](audio/) |
| 资源与页面存档 | [资源清单](asset_manifest.txt) · [原页面存档](bilibili_shell.html) |
| 浏览器检查 | [本地加载](test_local.py) · [玩法与语言](play_test.py) · [触屏](mobile_test.py) · [线上试玩](live_test.py) |
| 图文资料 | [游戏截图](docs/media/) · [截图脚本](final_shots.py) · [架构图与流程图](docs/figures/) · [提交材料](docs/submission/) |

</details>

## 署名与使用范围

原作 **Maker Jackie**，本版制作 **李永志**。Codex 协助实现和测试 Python 版，并参与文档编写。故事、人物、美术与声音的署名及使用范围见游戏内「制作信息」和 [NOTICE.md](NOTICE.md)。除原作者明确授权的范围外，不得再分发本仓库中的美术、音频与文本资源。
