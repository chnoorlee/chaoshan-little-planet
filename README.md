<h1 align="center">潮汕小星球 <sub>Chaoshan&nbsp;Little&nbsp;Planet</sub></h1>

<p align="center">今晚，阿鸿最后一次当头槌。天黑前，陪他走街串巷，喊齐六名少年英歌队员。</p>

<p align="center">
  <a href="https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh"><img src="docs/media/play-zh.svg" width="136" height="44" alt="在线试玩"></a>
  <a href="https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=en"><img src="docs/media/play-en.svg" width="136" height="44" alt="Play in English"></a>
</p>

<p align="center">
  <a href="https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh"><img src="docs/media/play-title.jpg" width="68%" alt="点击试玩。潮汕小星球标题画面，左侧是出门去，右侧是环绕小星球的街巷。"></a><a href="https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh"><img src="docs/figures/play-qr.png" width="31%" alt="扫码或点击进入潮汕小星球微信兼容版"></a><br>
  点封面或用微信扫码，手机建议横屏。
</p>

<p align="center">
  <a href="#本地运行">Windows</a> · <a href="docs/PLAY.md">攻略</a> · <a href="#技术架构与模块调用">技术图集</a> · <a href="#english-diagrams">Diagrams</a>
</p>

**[继续上次的游戏](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&lang=zh)** · 用原浏览器点「接着玩」。上方试玩按钮、封面和二维码都从村口出发，保留队伍和任务。[读档说明](docs/PLAY.md#继续上次的游戏)

## 第一站，去骑楼街找阿豪

1. **点「出门去」**。按 <kbd>E</kbd> 读完开场。手机点「继续」，最后点「去找阿豪」或「好」。看到 **1/6**，阿鸿就入队了。
2. **打开地图找人**。按 <kbd>M</kbd> 或点地球图标，选「人物」→「阿豪」→「去」。看不到「人物」时，先展开「地点列表」。
3. **到窗下喊人**。出现「阿豪 · 喊人」时，按 <kbd>E</kbd> 或点右下角的「互动」。听到阿嬷喊「嘘」，就去问楼下粿条店的阿叔。

> 用 **WASD** 或左下摇杆移动。做任务要按 **E** 或点「互动」。在街上按空格或点「喊」可以自由喊话。

[看地图和按钮位置](docs/PLAY.md#去骑楼街找阿豪) · [查五位队员的线索](docs/PLAY.md#队员线索) · [加载卡住了？](docs/PLAY.md#加载问题)

<details>
<summary>English quick start · Find Ahao</summary>

[Play in English](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=en). Choose **Head out** and press **E** through the opening. On mobile, tap **Next** through the dialogue, then tap **Find Ahao**. If you see **Continue**, finish with **OK**. At **1/6**, Ahong joins you. Walk with **WASD** or the left joystick.

Press **M** or tap the globe. Open **People** (expand **Place list** if needed) and select **Go** next to **Ahao**. When you see **Ahao · Call out**, press **E** or tap **Interact**. If Grandma stops you, talk to the noodle vendor downstairs.

[Resume in English](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&lang=en) in the same browser to try your saved position. The play buttons, cover and QR code start you at the village entrance with your team and quests intact.

<p align="center">
  <a href="docs/media/game/hello-en.jpg"><img src="docs/media/game/hello-en.jpg" width="49%" alt="Ahong greets the player in Teochew with English subtitles"></a>
  <a href="docs/media/game/people-en.jpg"><img src="docs/media/game/people-en.jpg" width="49%" alt="The People tab shows where to find Ahao and includes a Go button"></a>
</p>

**Python desktop edition** · [System architecture](#system-architecture) · [Main quest flow](#main-quest-flow)

[C4 containers](docs/figures/python-architecture-en.svg) · [Browser components](docs/figures/python-components-en.svg) · [Architecture PDF](docs/figures/python-architecture-en.pdf) · [Startup and saved games](docs/figures/project-workflow-en.svg) · [How Ahong joins and follows](docs/figures/python-workflow-en.svg)

</details>

## 游戏截图

<p align="center">
  <a href="docs/media/game/qilou-day.jpg"><img src="docs/media/game/qilou-day.jpg" width="49%" alt="白天的骑楼街，队员从红灯笼和布摊之间走过"></a>
  <a href="docs/media/game/qilou-night.jpg"><img src="docs/media/game/qilou-night.jpg" width="49%" alt="入夜后的骑楼街，沿街的窗户和灯笼都亮了"></a>
</p>

同一条骑楼街，白天跟着伙伴穿过布摊，夜里再走一遍，沿街的灯笼已经亮了。

[跟阿鸿出门](docs/GALLERY.md#跟阿鸿出门) · [去找阿豪](docs/GALLERY.md#骑楼街找阿豪) · [帮阿海找鹅](docs/GALLERY.md#帮阿海找鹅)<br>
[分茶与对槌](docs/GALLERY.md#动手试试) · [收藏与换装](docs/GALLERY.md#沿街收藏) · [五站巡游（剧透）](docs/GALLERY.md#祠堂合影与五站巡游)

<sub>截图来自 Python 试玩版。横屏触控画面由 Edge 模拟，部分场景通过测试存档和场景定位进入。各组展示不同的游玩路线。</sub>

## 本地运行

### Windows x64

在 [Windows 下载页](https://github.com/chnoorlee/chaoshan-little-planet/releases/tag/python-v1.0.1) 里选 `Chaoshan-Python-Setup-1.0.1-x64.exe`。安装包未签名，已内置 Python 和 Pyodide。点「启动 Python 版」，首次按提示下载或导入原作资源。校验并缓存后可离线玩。游玩时保持启动器开启。

[分步安装说明](python-game/README.md#windows-安装) · [启动与存档问题](python-game/README.md#常见问题)

### 从源码启动

需要 Python 3.10+ 和支持 WebGL 的浏览器。[下载源码](https://github.com/chnoorlee/chaoshan-little-planet/archive/refs/heads/main.zip)并解压，在包含 `PLAY.cmd` 的目录运行以下命令，游戏会自动打开。退出时在终端按 <kbd>Ctrl</kbd> + <kbd>C</kbd>。

```bash
python python-game/game.py
```

Windows 装有 Python 和 Tk 时，也可以在解压后双击 `PLAY.cmd` 选择版本。在线试玩和本地版本各自存档。

[按功能找源码](python-game/README.md#看代码) · [启动参数与资源准备](python-game/README.md#从源码启动)

<details>
<summary>对照网页版与 Python 版</summary>

- [GitHub Pages 网页版](https://chnoorlee.github.io/chaoshan-little-planet/?lang=zh) 用 JavaScript 运行玩法。本地可运行 `python python-game/game.py --html` 打开同一构建。
- 网页版和本地桌面版带有[「缘」主题层](gamejam/theme.js)。首次遇到「缘起」时，先点「出门去」关闭序章，再从标题页进入游戏。右侧「缘」显示入队进度，六人聚齐后显示「缘圆」。
- 用 `python serve.py 8080` 预览静态站点，打开 [本机网页](http://127.0.0.1:8080/)。可加 `?lang=zh`、`?lang=en` 或 `?skipintro=1` 切换语言或跳过序章。

</details>

## 技术架构与模块调用

首页按钮和二维码打开 [JavaScript 兼容版](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh)。下方架构图讲解 **Python 桌面版**。想在浏览器里看 Python 如何运行，可直接[打开在线 Python 版](https://chaoshan-play.vercel.app/?engine=python&lang=zh)。

| 想了解什么 | 推荐入口 |
| --- | --- |
| 游戏怎样运行？ | [系统架构](#python-桌面版架构) · [主线流程](#项目流程图) · [English diagrams](#english-diagrams) |
| 按一次 E，代码怎样处理？ | [模块调用](docs/architecture/README.md#fig-3) → [把鹅交还给阿海](docs/architecture/README.md#fig-7) → [保存进度](docs/architecture/README.md#fig-10) |
| 阿鸿怎样跟着你拐弯？ | [入队与跟随流程](#阿鸿入队与跟随流程) · [源码导读](python-game/CODE_GUIDE.md) |
| 课堂演示用哪份？ | [两页投屏版 PDF](docs/figures/python-overview-wide.pdf) · [十页 PPTX](docs/architecture/chaoshan-architecture.pptx) · [带书签的 PDF](docs/architecture/chaoshan-architecture.pdf) |

[浏览十张图和对应源码](docs/architecture/) · [技术总览大图](docs/architecture/figures/01-overview.png) · [可编辑的 draw.io 合集](docs/architecture/chaoshan-architecture.drawio)

## Python 桌面版架构

**玩家按下 W，谁来算下一步走到哪里？** 浏览器里的 Python 函数 [`move()`](python-game/motion.py#L192-L227) 计算角色的位置和朝向，Three.js 负责把结果画出来。

启动时，[`game.py`](python-game/game.py#L40-L61) 在本机准备并提供游戏文件，浏览器通过 [`boot.js`](python-game/boot.js#L2-L18) 加载 Pyodide 和五个 Python 模块。之后，JavaScript 在浏览器内直接调用 Python，角色每走一步都无需向本机服务发请求。

[![横版系统架构图。左栏是本机文件服务，中栏是通过 Pyodide 运行的五个 Python 模块，右栏是玩家输入、画面渲染与浏览器存档。](docs/figures/python-architecture-wide.png)](docs/figures/python-architecture-wide.png)

[高清架构图](docs/figures/python-architecture-wide.png) · [架构与主线流程 PDF（16∶9）](docs/figures/python-overview-wide.pdf) · [可编辑的 draw.io 源图](docs/figures/python-architecture-wide.drawio) · [English version](#system-architecture)

<details>
<summary><strong>展开 C4 容器图和组件图</strong>　看一次按键如何从 JavaScript 传到 Python，再变成画面</summary>

[![C4 容器图。玩家操作浏览器客户端，客户端通过 HTTP 向本机服务请求文件，通过 Web Storage API 读写存档。本机服务从文件系统读取并校验资源。](docs/figures/python-architecture.png)](docs/figures/python-architecture.png)

[![C4 组件图。游戏主循环调度 Three.js、玩法桥接组件和存档适配器。桥接组件调用 motion、field、story 和 festival，存档适配器调用 progress。](docs/figures/python-components.png)](docs/figures/python-components.png)

| 游戏里的操作 | 图中对应的代码 |
| --- | --- |
| 按住 **W** 前进 | [角色更新函数](python-game/motion_patch.py#L3-L9)把按键、相机方向和帧间隔 `dt` 交给 [`move()`](python-game/motion.py#L192-L227)。它直接更新角色对象的位置和朝向，Three.js 用这个对象绘制下一帧。 |
| 转弯后阿鸿跟上来 | [`field.py`](python-game/field.py#L98-L132) 沿主角走过的轨迹取样，计算队员的跟随目标。 |
| 找下一位队友 | [剧情桥接代码](python-game/story_bridge.js#L4-L14)检查队伍和任务状态。状态变化时，它把 JSON 快照交给 [`plan_json()`](python-game/story.py#L179-L192)，取回当前目标和可用互动。 |
| 按 **E** 捶牛肉丸 | [`slap()`](python-game/festival.py#L8-L26) 检查白线是否落在目标区间，决定这次操作是否命中。 |
| 保存进度 | [`progress.py`](python-game/progress.py#L92-L104) 把状态转成 JSON，[`SaveMirror`](python-game/progress_patch.py#L11-L81) 将剧情进度与角色位置、朝向分开写入 `localStorage`。 |

[按功能找源码](python-game/README.md#看代码) · [English component diagram](docs/figures/python-components-en.svg)

[C4 容器图](docs/figures/python-architecture.png) · [组件图](docs/figures/python-components.png) · [两页 PDF](docs/figures/python-architecture.pdf) · [双语 draw.io 源图](docs/figures/python-architecture.drawio) · [English PDF](docs/figures/python-architecture-en.pdf)

两张图按 [C4 模型](https://c4model.com/diagrams/notation) 描述 Python 桌面版。首页二维码指定了 [`engine=js`](python-game/mobile/landscape.html#L106-L110)，扫码试玩走 JavaScript 兼容版。

</details>

## 项目流程图

**从出门到回家读信。** 阿鸿最先入队。找到另外五位伙伴，完成他们的任务，再去祠堂画脸合影。巡游时，跟着灯笼找到下一站，听鼓点按 **E** 打槌。五站走完，和阿鸿道别，等妈妈喊你回家。

[![横版主线流程图。人数不足时继续完成伙伴任务。巡游时如果本站没过就重试，过关后依次前往下一站。五站结束后回家读信，还可以继续探索。](docs/figures/project-workflow-wide.png)](docs/figures/project-workflow-wide.png)

[高清主线流程图](docs/figures/project-workflow-wide.png) · [架构与主线流程 PDF（16∶9）](docs/figures/python-overview-wide.pdf) · [可编辑的 draw.io 源图](docs/figures/project-workflow-wide.drawio) · [English version](#main-quest-flow)

每站有八拍，命中至少六拍就过关。第一次没过可以重试，连续两次没过会触发[辅助过关](python-game/festival.py#L117-L133)。

<details>
<summary><strong>展开启动与读档流程图</strong>　上次打完前三站，游戏怎么知道下一站是浮桥头？</summary>

从 [`game.py`](python-game/game.py#L128-L155) 启动 Python 桌面版后，新游戏和读档都会走到同一个判断。[`phase_and_day()`](python-game/story.py#L32-L45) 从上往下找到第一个还没完成的阶段，决定接下来做什么。

[![项目流程图。校验资源并加载游戏，恢复存档或初始化新游戏。依次检查开场、集齐六人、合影、五站巡游、告别和回家。每次进度变化后重新判断，主线结束后可自由探索。](docs/figures/project-workflow.png)](docs/figures/project-workflow.png)

[高清流程图](docs/figures/project-workflow.png) · [单页 PDF](docs/figures/project-workflow.pdf) · [双语 draw.io 源图](docs/figures/project-workflow.drawio) · [English](docs/figures/project-workflow-en.svg)

如果存档里已经打完巡游前三站，读档后导航会指向第四站浮桥头。[`stations_done()`](python-game/story.py#L24-L29) 从第一站开始数，遇到缺口就停。即使存档里有第一、第三站的记录，只要缺了第二站，进度就只算 **1/5**。

</details>

### 阿鸿入队与跟随流程

<details>
<summary>展开流程图和代码，看看阿鸿为什么会沿原路拐弯</summary>

按 **E** 读完开场对话，再按 **W** 往前走、按 **A** 转弯。图的上半段是阿鸿入队时的处理，下半段是游戏每帧重复的跟随计算。

[![阿鸿入队与跟随流程图。招募时先查重，再同步场景队伍。每帧更新主角位置，按着地状态和移动距离决定是否追加轨迹点。跟随开启时沿轨迹取目标点，更新阿鸿的位置并绘制画面。](docs/figures/python-workflow.png)](docs/figures/python-workflow.png)

[高清流程图](docs/figures/python-workflow.png) · [单页 PDF](docs/figures/python-workflow.pdf) · [双语 draw.io 源图](docs/figures/python-workflow.drawio) · [English](docs/figures/python-workflow-en.svg) · [中文代码阅读指南](python-game/CODE_GUIDE.md)

**阿鸿只入队一次。** [`recruit("ahong")`](python-game/progress.py#L130-L131) 调用 [`_add()`](python-game/progress.py#L105-L110) 检查名单。首次加入返回 `True`，浏览器[尝试保存进度](python-game/progress_patch.py#L69-L78)。再次招募返回 `False`，名单保持不变。

**主角停下后，阿鸿还能追上来。** [`move()`](python-game/motion.py#L192) 更新主角的位置。主角在室外着地时，[`record()`](python-game/field.py#L69-L72) 只在轨迹为空或距上一个记录点至少 **0.1** 个单位时追加新点。只要跟随开启，即使这一帧没有新点，[`follow()`](python-game/field.py#L98-L132) 仍会更新阿鸿的位置。

**拐弯时，阿鸿要走到哪里？** 阿鸿排在第一位，目标点从最新记录点沿原路往回量 **1** 个单位。[`sample()`](python-game/field.py#L75-L95) 用二分查找定位相邻的两个轨迹点，再在两点之间插值。保留的轨迹不够长时，就取最早的点。

</details>

## English diagrams

[Play in English](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=en) · [System architecture](#system-architecture) · [Main quest flow](#main-quest-flow)

### System architecture

**What happens when you press W in the Python desktop edition?** Start on the right with the keyboard input. The JavaScript game loop calls [`move()`](python-game/motion.py#L192-L227) in the browser, where Pyodide runs Python. The function updates the player's position and heading. Three.js draws the next frame.

[![System architecture of the Python desktop game. The local server supplies files, Pyodide runs five Python modules, and the browser handles input, rendering and saves.](docs/figures/python-architecture-wide-en.png)](docs/figures/python-architecture-wide-en.png)

[Full-size PNG](docs/figures/python-architecture-wide-en.png) · [Widescreen PDF](docs/figures/python-architecture-wide-en.pdf) · [Editable draw.io file](docs/figures/python-architecture-wide-en.drawio) · [中文版](#python-桌面版架构)

### Main quest flow

**Who joins next?** After Ahong joins, you choose which friend to help next. Some tasks need more hands. Once all six friends are together, take a group photo and follow the lanterns to [five parade stops in order](python-game/story.py#L24-L45). At each stop, [hit at least six of eight beats](python-game/festival.py#L117-L133). After the parade, say goodbye to Ahong and head home to read the letter.

[![Main quest flow. Recruit six friends, take a photo, then repeat the rhythm challenge at each parade stop. After the farewell and the letter, you can explore freely.](docs/figures/project-workflow-wide-en.png)](docs/figures/project-workflow-wide-en.png)

[Full-size PNG](docs/figures/project-workflow-wide-en.png) · [Widescreen PDF](docs/figures/project-workflow-wide-en.pdf) · [Editable draw.io file](docs/figures/project-workflow-wide-en.drawio) · [中文版](#项目流程图)

## 署名与使用范围

原作 **Maker Jackie**，本版制作 **李永志**。Codex 协助实现和测试 Python 版，并参与文档编写。故事、人物、美术与声音的署名及使用范围见游戏内「制作信息」和 [NOTICE.md](NOTICE.md)。除原作者明确授权的范围外，不得再分发本仓库中的美术、音频与文本资源。
