<h1 align="center">潮汕小星球 <sub>Chaoshan&nbsp;Little&nbsp;Planet</sub></h1>

<p align="center">正月里，村里要打英歌了。今晚是阿鸿最后一次当头槌。趁天还亮，陪他把六名队员喊齐吧。</p>

<p align="center">
  <a href="https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh"><img src="docs/media/play-zh.svg" width="136" height="44" alt="在线试玩"></a>
  <a href="https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=en"><img src="docs/media/play-en.svg" width="136" height="44" alt="Play in English"></a>
</p>

<p align="center">
  <a href="https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh"><img src="docs/media/play-title.jpg" width="68%" alt="点击试玩。潮汕小星球标题画面，左侧是出门去，右侧是环绕小星球的街巷。"></a><a href="https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh"><img src="docs/figures/play-qr.png" width="31%" alt="扫码或点击进入潮汕小星球微信兼容版"></a><br>
  电脑上点封面就能玩。手机可以用微信扫码，横过来玩更方便。
</p>

<p align="center">
  <a href="#本地运行">下载安装</a> · <a href="docs/PLAY.md">游玩指南</a> · <a href="#技术架构与模块调用">源码与图解</a> · <a href="#english-diagrams">English diagrams</a>
</p>

玩过了？请用上次的浏览器打开 **[继续游戏](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&lang=zh)**，在标题页点「接着玩」。如果点上方的试玩按钮、封面或扫二维码，你会从村口出发，队伍和任务进度照旧。[找不到存档？](docs/PLAY.md#继续上次的游戏)

## 第一次玩，可以先陪阿鸿去渔港找阿海

1. **跟阿鸿出门。** 点「出门去」，按 <kbd>E</kbd> 和阿鸿说完话。手机上点「继续」，最后点「去找阿豪」或「好」。左上角出现 **1/6**，阿鸿就入队了。
2. **去渔港。** 按 <kbd>M</kbd> 或点地球图标，切到「人物」，往下翻到阿海那一行，点「去」。找不到「人物」时，先展开「地点列表」。
3. **帮阿海找鹅。** 走到阿海身边，按 <kbd>E</kbd> 或点「互动」。听他说完，按提示「去江边蕉林找狮头鹅」。循着鹅叫声找到「大头」，选「抱起来」，再回渔港选「还给他」。等阿海道完谢，左上角就会显示 **2/6**。

课堂演示走的是这条路线。开场虽说「去找阿豪」，你也可以先去找阿海或阿炎。阿娟和阿蕊的任务需要多叫上几个人。

用 **WASD** 或左下角的摇杆移动。跟人说话、拿东西都用 **E** 或「互动」。想在街上喊一声，就按空格键或点「喊」。

[跟着截图找鹅](docs/PLAY.md#去渔港找阿海) · [去骑楼街找阿豪](docs/PLAY.md#去骑楼街找阿豪) · [查队员线索](docs/PLAY.md#队员线索) · [加载卡住了？](docs/PLAY.md#加载问题)

<details>
<summary>English quick start · Find Ahao</summary>

[Play in English](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=en). Choose **Head out** and press **E** through the opening. On mobile, tap **Next** through the dialogue, then tap **Find Ahao**. If you see **Continue**, finish with **OK**. At **1/6**, Ahong joins you. Walk with **WASD** or the left joystick.

Press **M** or tap the globe. Open **People** (expand **Place list** if needed) and select **Go** next to **Ahao**. When you see **Ahao · Call out**, press **E** or tap **Interact**. If Grandma stops you, talk to the noodle vendor downstairs.

For the classroom demo, choose **Ahai** at the **Harbor** instead. Talk to him, follow the sound of the goose to the banana grove, then choose **Pick up**. Return to Ahai and choose **Give it back**. Once he finishes speaking, the counter reads **2/6**.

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

白天，你和伙伴从骑楼下的布摊前穿过。夜里再走到这儿，沿街的灯笼都亮了。

[跟阿鸿出门](docs/GALLERY.md#跟阿鸿出门) · [去找阿豪](docs/GALLERY.md#骑楼街找阿豪) · [帮阿海找鹅](docs/GALLERY.md#帮阿海找鹅)<br>
[分茶与对槌](docs/GALLERY.md#动手试试) · [收藏与换装](docs/GALLERY.md#沿街收藏) · [五站巡游（剧透）](docs/GALLERY.md#祠堂合影与五站巡游)

<sub>截图取自 Python 试玩版，展示了几条不同的路线。手机横屏画面用 Edge 模拟，部分场景通过测试存档和场景定位进入。</sub>

## 本地运行

### Windows x64

到 [Windows 下载页](https://github.com/chnoorlee/chaoshan-little-planet/releases/tag/python-v1.0.1) 的 **Assets** 下找到 `Chaoshan-Python-Setup-1.0.1-x64.exe`。安装包未签名，已内置 Python 和 Pyodide。

安装后打开启动器，点「启动 Python 版」。第一次玩需要按提示下载或导入原作资源。校验通过后，资源会保存在本机，以后就可以离线玩了。玩的时候请保持启动器开启。

[分步安装说明](python-game/README.md#windows-安装) · [启动与存档问题](python-game/README.md#常见问题)

### 从源码启动

准备好 Python 3.10 或更高版本，以及支持 WebGL 的浏览器。[下载并解压源码](https://github.com/chnoorlee/chaoshan-little-planet/archive/refs/heads/main.zip)，在 `PLAY.cmd` 所在的目录打开终端，运行下面的命令。

```bash
python python-game/game.py
```

浏览器会自动打开游戏。退出时，回到终端按 <kbd>Ctrl</kbd> + <kbd>C</kbd>。Windows 用户如果已安装 Python 和 Tk，也可以双击 `PLAY.cmd` 选择版本。在线版和本地版的存档各自独立。

[按功能找源码](python-game/README.md#看代码) · [启动参数与资源准备](python-game/README.md#从源码启动)

<details>
<summary>对照网页版与 Python 版</summary>

- [GitHub Pages 网页版](https://chnoorlee.github.io/chaoshan-little-planet/?lang=zh) 的游戏逻辑用 JavaScript 编写。在仓库根目录运行 `python python-game/game.py --html`，也能在本机打开这一版。
- 网页版和本地桌面版都保留了[「缘」主题设计](gamejam/theme.js)。如果先看到「缘起」，点一次「出门去」合上序章，再点标题页的「出门去」进入游戏。右侧的「缘」会显示队伍人数，六人到齐就变成「缘圆」。
- 用 `python serve.py 8080` 预览静态站点，打开 [本机网页](http://127.0.0.1:8080/)。可加 `?lang=zh`、`?lang=en` 或 `?skipintro=1` 切换语言或跳过序章。

</details>

## 技术架构与模块调用

想看 Python 怎么处理一次按键，可以打开[在线 Python 版](https://chaoshan-play.vercel.app/?engine=python&lang=zh)，或按上面的步骤运行 **Python 桌面版**。下图以桌面版为例。首页的试玩按钮和二维码打开的是 [JavaScript 兼容版](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh)。

| 想了解什么 | 推荐入口 |
| --- | --- |
| 游戏怎样运行？ | [系统架构](#python-桌面版架构) · [主线流程](#项目流程图) · [English diagrams](#english-diagrams) |
| 把鹅还给阿海后，他是怎么入队的？ | [主循环](docs/architecture/README.md#fig-3) → [交还狮头鹅](docs/architecture/README.md#fig-7) → [保存进度](docs/architecture/README.md#fig-10) |
| 阿鸿怎样跟着你拐弯？ | [入队与跟随流程](#阿鸿入队与跟随流程) · [源码导读](python-game/CODE_GUIDE.md) |
| 课堂上怎么讲？ | [两页概览 PDF](docs/figures/python-overview-wide.pdf) · [十页 PPT（含讲解备注）](docs/architecture/chaoshan-architecture.pptx) · [带书签的 PDF](docs/architecture/chaoshan-architecture.pdf) |

[浏览十张图和对应源码](docs/architecture/) · [技术总览大图](docs/architecture/figures/01-overview.png) · [可编辑的 draw.io 合集](docs/architecture/chaoshan-architecture.drawio)

## Python 桌面版架构

按住 **W** 往前走，浏览器里的 Python 函数 [`move()`](python-game/motion.py#L192-L227) 会算出角色的新位置和朝向。Three.js 再把这一帧画出来。

游戏启动时，[`game.py`](python-game/game.py#L40-L61) 在本机准备好游戏文件，浏览器通过 [`boot.js`](python-game/boot.js#L2-L18) 加载 Pyodide 和五个 Python 模块。进入游戏后，JavaScript 就能在浏览器里直接调用 Python。角色移动时，无须把每一步的坐标发回本机服务。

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

两张图都采用 [C4 模型](https://c4model.com/diagrams/notation)，描述的是 Python 桌面版。首页二维码的链接指定了 [`engine=js`](python-game/mobile/landscape.html#L106-L110)，扫码会进入 JavaScript 兼容版。

</details>

## 项目流程图

阿鸿第一个入队。把另外五个伙伴喊齐后，回祠堂画脸、合影。接下来，跟着灯笼走完五站巡游，听准鼓点按 **E** 打槌。巡游结束，和阿鸿道别，等阿母喊你回家读信。

[![横版主线流程图。人数不足时继续完成伙伴任务。巡游时如果本站没过就重试，过关后依次前往下一站。五站结束后回家读信，还可以继续探索。](docs/figures/project-workflow-wide.png)](docs/figures/project-workflow-wide.png)

[高清主线流程图](docs/figures/project-workflow-wide.png) · [架构与主线流程 PDF（16∶9）](docs/figures/python-overview-wide.pdf) · [可编辑的 draw.io 源图](docs/figures/project-workflow-wide.drawio) · [English version](#main-quest-flow)

每站有八拍，命中至少六拍就过关。第一次没过可以重试，连续两次没过会触发[辅助过关](python-game/festival.py#L117-L133)。

<details>
<summary><strong>展开启动与读档流程图</strong>　上次打完前三站，游戏怎么知道下一站是浮桥头？</summary>

用 [`game.py`](python-game/game.py#L128-L155) 启动桌面版后，无论是开新游戏还是读档，[`phase_and_day()`](python-game/story.py#L32-L45) 都会按剧情顺序检查进度，找出第一个还没完成的阶段。

[![项目流程图。校验资源并加载游戏，恢复存档或初始化新游戏。依次检查开场、集齐六人、合影、五站巡游、告别和回家。每次进度变化后重新判断，主线结束后可自由探索。](docs/figures/project-workflow.png)](docs/figures/project-workflow.png)

[高清流程图](docs/figures/project-workflow.png) · [单页 PDF](docs/figures/project-workflow.pdf) · [双语 draw.io 源图](docs/figures/project-workflow.drawio) · [English](docs/figures/project-workflow-en.svg)

比如你上次打完了前三站，读档后导航就会指向第四站浮桥头。[`stations_done()`](python-game/story.py#L24-L29) 只统计从第一站起连续完成的站点。即便存档里记着第一站和第三站，只要漏了第二站，进度仍是 **1/5**。

</details>

### 阿鸿入队与跟随流程

<details>
<summary>展开流程图和代码，看看阿鸿为什么会沿原路拐弯</summary>

按 **E** 读完开场对话，再按 **W** 往前走、按 **A** 转弯。图的上半段是阿鸿入队时的处理，下半段是游戏每帧重复的跟随计算。

[![阿鸿入队与跟随流程图。招募时先查重，再同步场景队伍。每帧更新主角位置，按着地状态和移动距离决定是否追加轨迹点。跟随开启时沿轨迹取目标点，更新阿鸿的位置并绘制画面。](docs/figures/python-workflow.png)](docs/figures/python-workflow.png)

[高清流程图](docs/figures/python-workflow.png) · [单页 PDF](docs/figures/python-workflow.pdf) · [双语 draw.io 源图](docs/figures/python-workflow.drawio) · [English](docs/figures/python-workflow-en.svg) · [中文代码阅读指南](python-game/CODE_GUIDE.md)

**阿鸿会不会重复入队？** [`recruit("ahong")`](python-game/progress.py#L130-L131) 先调用 [`_add()`](python-game/progress.py#L105-L110) 查名单。第一次招募时，函数把阿鸿加进队伍，返回 `True`，浏览器随即[尝试保存进度](python-game/progress_patch.py#L69-L78)。再招募一次，函数返回 `False`，名单不变。

**你停下脚步，阿鸿为什么还在往前走？** [`move()`](python-game/motion.py#L192) 先更新主角的位置。主角在室外落地时，如果还没有轨迹点，或者离上一个点至少 **0.1** 个单位，[`record()`](python-game/field.py#L69-L72) 就会记下新位置。只要队伍还在跟随，即使这一帧没记下新点，[`follow()`](python-game/field.py#L98-L132) 也会让阿鸿继续靠近目标。

**拐弯时，阿鸿往哪儿走？** 阿鸿排在第一位。他的目标是从最新的轨迹点沿原路往回量 **1** 个单位的位置。[`sample()`](python-game/field.py#L75-L95) 用二分查找找到目标两侧的轨迹点，再用插值算出目标位置。记录的路程不够长时，就取最早的那个点。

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
