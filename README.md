<h1 align="center">潮汕小星球　Chaoshan Little Planet</h1>

<p align="center">今晚，阿鸿最后一次当头槌。天黑前，陪他走街串巷，把少年英歌队的六个人喊齐。</p>

<p align="center">
  <strong><a href="https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh">在线试玩</a></strong> · <a href="https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=en">Play in English</a> · <a href="https://github.com/chnoorlee/chaoshan-little-planet/releases/tag/python-v1.0.1">Windows 下载</a> · <a href="#english-diagrams">English diagrams</a>
</p>

<p align="center">
  <a href="https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh"><img src="docs/media/play-title.jpg" width="68%" alt="点击试玩。潮汕小星球标题画面，左侧是出门去，右侧是环绕小星球的街巷。"></a><a href="https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh"><img src="docs/figures/play-qr.png" width="31%" alt="扫码或点击进入潮汕小星球微信兼容版"></a><br>
  点击左图试玩，或用微信扫码进入兼容版。手机建议横屏游玩。
</p>

<p align="center">
  <a href="#游戏截图">游戏截图</a> · <a href="docs/PLAY.md">图解玩法</a> · <a href="#本地运行">本地运行</a> · <a href="#python-桌面版架构">系统架构图</a> · <a href="#项目流程图">主线流程图</a> · <a href="docs/figures/python-overview-wide.pdf">两页投屏版 PDF</a> · <a href="docs/architecture/">模块调用图集</a> · <a href="#阿鸿入队与跟随流程">阿鸿入队与跟随</a>
</p>

## 游戏截图

<p align="center">
  <a href="docs/media/game/qilou-day.jpg"><img src="docs/media/game/qilou-day.jpg" width="49%" alt="白天的骑楼街，队员从红灯笼和布摊之间走过"></a>
  <a href="docs/media/game/qilou-night.jpg"><img src="docs/media/game/qilou-night.jpg" width="49%" alt="入夜后的骑楼街，沿街的窗户和灯笼都亮了"></a>
</p>

同一条骑楼街，白天跟着伙伴穿过布摊，夜里再走一遍，沿街的灯笼已经亮了。

**点标题展开或收起，点图看大图。** 想自己解谜可以先看第一组，最后一组留到通关后再看。

<details>
<summary><strong>01　跟阿鸿出门</strong>　听潮语，看伙伴跟着拐弯</summary>

阿鸿开口就问「食未」，意思是「吃了没」。对话框里还标了潮语读音。读完开场对话，看看左上角的队伍人数，再试着带他走几步。

<p align="center">
  <a href="docs/media/game/greeting.jpg"><img src="docs/media/game/greeting.jpg" width="49%" alt="阿鸿在阿嬷家门口打招呼，对话框列出「食未」和潮语读音"></a>
  <a href="docs/media/game/first-steps.jpg"><img src="docs/media/game/first-steps.jpg" width="49%" alt="对话结束后阿鸿入队，左上角显示队伍进度和下一位队员的距离"></a>
</p>

**走过浮桥，再拐个弯。** 在窄路上，伙伴们排成一列。走到街角时，队尾还在上一段路上，等走到你刚才转弯的地方才跟着转向。

<p align="center">
  <a href="docs/media/game/bridge.jpg"><img src="docs/media/game/bridge.jpg" width="49%" alt="队员排成一列跟在主角身后，一起走过浮桥"></a>
  <a href="docs/media/game/corner.jpg"><img src="docs/media/game/corner.jpg" width="49%" alt="白墙红门前，阿鸿等四人沿主角转弯的路线跟上"></a>
</p>

[跟队代码](python-game/field.py#L98-L112)按入队顺序给每个人分配不同的跟随距离，再沿玩家走过的路线往回找目标点。

</details>

<details>
<summary><strong>02　骑楼街找阿豪</strong>　地图导航与手机操作</summary>

按 **M** 打开星球全览。「地点」可以看整个街区，「人物」能直接找人。在阿豪那一行点「去」，就能到他家楼下。

<p align="center">
  <a href="docs/media/game/map.jpg"><img src="docs/media/game/map.jpg" width="49%" alt="星球全览里左侧列出地点，球面标出街区和玩家的位置"></a>
  <a href="docs/media/game/people.jpg"><img src="docs/media/game/people.jpg" width="49%" alt="切到人物页，列表显示阿豪所在的骑楼街和「去」按钮"></a>
</p>

**手机上有两个红按钮，该点哪个？** 左手拖摇杆走到窗口附近，等身旁出现「阿豪 · 喊人」，再点右下角的「互动」。旁边的「喊」可以随时喊一声。

<p align="center">
  <a href="docs/media/game/touch.jpg"><img src="docs/media/game/touch.jpg" width="49%" alt="横屏触控界面，左下是摇杆，右下是「喊」和「互动」"></a>
  <a href="docs/media/game/window.jpg"><img src="docs/media/game/window.jpg" width="49%" alt="到了骑楼街，角色身前出现「阿豪 · 喊人」"></a>
</p>

阿豪的阿嬷探出头来喊「嘘」。读完她的两段话，左上角的任务变成「悄悄叫阿豪出来」。留意楼下的粿条店和旁边的晒衫竹，试试能不能轻轻敲窗。

<p align="center">
  <a href="docs/media/game/hush.jpg"><img src="docs/media/game/hush.jpg" width="49%" alt="镜头移到二楼，阿豪的阿嬷从栏杆后探身喊「嘘」"></a>
  <a href="docs/media/game/pole.jpg"><img src="docs/media/game/pole.jpg" width="49%" alt="窗下的粿条店旁出现「晒衫竹 · 拿起来」提示"></a>
</p>

拿起晒衫竹，回到窗下。等「喊人」换成「敲敲窗」，再点一次「互动」。这回探头出来的终于是阿豪了。

<p align="center">
  <a href="docs/media/game/knock.jpg"><img src="docs/media/game/knock.jpg" width="49%" alt="拿起晒衫竹后，手机画面下方出现「阿豪家窗口 · 敲敲窗」"></a>
  <a href="docs/media/game/answer.jpg"><img src="docs/media/game/answer.jpg" width="49%" alt="晒衫竹伸向二楼，阿豪从窗口探出头来"></a>
</p>

</details>

<details>
<summary><strong>03　帮阿海找鹅</strong>　循声找到「大头」再送回渔港</summary>

**在渔港接下委托。** 阿海没心思出门，他的狮头鹅不见了。聊完再看左上角，箭头已经指向江边的蕉林。

<p align="center">
  <a href="docs/media/game/harbor.jpg"><img src="docs/media/game/harbor.jpg" width="49%" alt="渔港边的阿海说「……别喊啦，我在这儿。」"></a>
  <a href="docs/media/game/search.jpg"><img src="docs/media/game/search.jpg" width="49%" alt="对话结束，目标变成去江边蕉林找狮头鹅"></a>
</p>

**循着「嘎——嘎——」找过去。** 看到「抱起来」再按 **E**。抱住大头的那一刻，任务从「去江边蕉林找狮头鹅」变成「把大头抱回给阿海」。

<p align="center">
  <a href="docs/media/game/grove.jpg"><img src="docs/media/game/grove.jpg" width="49%" alt="在蕉林里靠近狮头鹅，画面出现「抱起来」"></a>
  <a href="docs/media/game/carry.jpg"><img src="docs/media/game/carry.jpg" width="49%" alt="抱起大头后，左上角目标换成「把大头抱回给阿海」"></a>
</p>

**回到渔港。** 靠近阿海，选「还给他」。等他说完话，左下角就多了一个「海」字。这里先找了阿海，所以跟在身后的是阿鸿和阿海。

<p align="center">
  <a href="docs/media/game/return.jpg"><img src="docs/media/game/return.jpg" width="49%" alt="渔港边，阿海见到狮头鹅后喊「大头！你吓死我了！」"></a>
  <a href="docs/media/game/reunion.jpg"><img src="docs/media/game/reunion.jpg" width="49%" alt="对话结束后阿海入队，左下方出现「鸿」「海」两个队员标记"></a>
</p>

[任务代码](python-game/story.py#L71-L86)先检查手里抱着什么。抱起鹅以后，接任务的标记仍然存在，但此时导航会优先指向阿海，避免玩家在蕉林里兜圈。

</details>

<details>
<summary><strong>04　动手试试</strong>　倒工夫茶、捶牛肉丸、练对槌和叠罗汉</summary>

**阿嬷家的茶要分得匀，阿炎家的牛肉丸要捶得准。** 倒茶时看壶嘴，先在三只杯子之间轮流倒九次，再把最后三滴浓茶分给三只杯子。到了牛肉丸店就要盯住白线，等它进入色块再按 **E**。

<p align="center">
  <a href="docs/media/game/tea.jpg"><img src="docs/media/game/tea.jpg" width="49%" alt="阿嬷家门口的工夫茶小游戏，壶嘴在三只杯子上方移动"></a>
  <a href="docs/media/game/meatballs.jpg"><img src="docs/media/game/meatballs.jpg" width="49%" alt="牛肉丸店里，进度条上的白线和色块提示落槌时机"></a>
</p>

**人多了才能一起做的事。** 带上两名队员就能到祠堂找阿娟，在粉笔圈里跟着鼓点练对槌。凑够三名再去老爷宫，帮阿蕊叠罗汉，取回榕树上的红绒球。

<p align="center">
  <a href="docs/media/game/drum.jpg"><img src="docs/media/game/drum.jpg" width="49%" alt="祠堂前练对槌，画面下方的圆点依次移向中间的圆圈"></a>
  <a href="docs/media/game/tree.jpg"><img src="docs/media/game/tree.jpg" width="49%" alt="榕树下队员叠罗汉，画面提示已经够到红绒球"></a>
</p>

同样按 **E**，游戏怎么判断你做得好不好？[分茶](python-game/festival.py#L139-L173)比较三杯的水位差，[捶牛肉丸](python-game/festival.py#L9-L26)检查白线的位置，[对槌](python-game/festival.py#L64-L88)计算按键时间离最近一拍有多远。

</details>

<details>
<summary><strong>05　沿街收藏</strong>　红头船、换装、拍照和存档</summary>

在水边遇到一团金光，靠近按 **E** 捡起来。再按 **J** 打开收藏夹，切到「物件」，就能翻到刚解锁的红头船模型，读到从前人们坐这种船下南洋的故事。

<p align="center">
  <a href="docs/media/game/find.jpg"><img src="docs/media/game/find.jpg" width="49%" alt="水边的红头船旁有一团金光，走近出现「捡起来」"></a>
  <a href="docs/media/game/model.jpg"><img src="docs/media/game/model.jpg" width="49%" alt="收藏夹的物件页解锁红头船模型，展示插画和下南洋的往事"></a>
</p>

点右上角的衣服图标，换个发型，挑一件喜欢的上衣。再点相机，眼前的场景就成了一张可以保存的明信片。

<p align="center">
  <a href="docs/media/game/wardrobe.jpg"><img src="docs/media/game/wardrobe.jpg" width="49%" alt="衣柜里可以预览发型和衣服，身后是阿嬷家的院子"></a>
  <a href="docs/media/game/postcard.jpg"><img src="docs/media/game/postcard.jpg" width="49%" alt="相机生成一张带白边的竖版明信片，下方可保存照片或接着玩"></a>
</p>

**下次从哪里继续？** 「手帖」记着谁已经来了、谁还没叫。用同一台设备、同一个浏览器回到原来的网址，标题页会显示已有进度，点「接着玩」就行。

<p align="center">
  <a href="docs/media/game/journal.jpg"><img src="docs/media/game/journal.jpg" width="49%" alt="潮汕收藏夹的手帖页列出六名队员的地点和入队情况"></a>
  <a href="docs/media/game/resume.jpg"><img src="docs/media/game/resume.jpg" width="49%" alt="有存档时标题页显示已有进度和「接着玩」按钮"></a>
</p>

</details>

<details>
<summary><strong>06　祠堂合影与五站巡游</strong>　含结局剧透</summary>

**六名队员都到了。** 回祠堂门口找阿公画脸。合影里一共七个人，站在队伍里的是你和一路喊来的六位伙伴。

<p align="center">
  <a href="docs/media/game/hall.jpg"><img src="docs/media/game/hall.jpg" width="49%" alt="六人到齐后，祠堂门口出现「画脸 · 合影」"></a>
  <a href="docs/media/game/portrait.jpg"><img src="docs/media/game/portrait.jpg" width="49%" alt="玩家和六名少年画好脸谱，在祠堂前举起双手合影"></a>
</p>

**锣鼓响了，跟着灯笼走。** 从老爷宫出发，经过牌坊、骑楼街和浮桥头，最后回到祠堂。下图刚走到第四站，前三站已经打完，所以进度是 **3/5**。等圆点进到中间的圈里，按 **E** 落槌。

<p align="center">
  <a href="docs/media/game/parade.jpg"><img src="docs/media/game/parade.jpg" width="100%" alt="傍晚的浮桥头，英歌队员跟着鼓点打槌，巡游已完成三站"></a>
</p>

**留一句话给家里。** 故事写到第二天阿鸿出门时，你可以在侨批末尾添上一句话。合上信，还能回到亮着灯的阿嬷家门前，沿着来时的路再走走。

<p align="center">
  <a href="docs/media/game/letter.jpg"><img src="docs/media/game/letter.jpg" width="49%" alt="结尾的侨批铺开，右侧可选收信人并在批尾添一句话"></a>
  <a href="docs/media/game/home-night.jpg"><img src="docs/media/game/home-night.jpg" width="49%" alt="巡游结束后，阿嬷家门前的灯还亮着"></a>
</p>

[巡游进度](python-game/story.py#L24-L45)按路线从头数到第一处未完成的站点。五站都打完，剧情才会进入告别。[最后那封信](python-game/story.py#L223-L237)还会按伙伴入队的先后顺序，写下你们一路上的经历。

</details>

<sub>截图来自 Python 试玩版。横屏触控画面由 Edge 模拟，部分场景通过测试存档和场景定位进入。各组展示不同的游玩路线。</sub>

## 第一站，去骑楼街找阿豪

1. **点「出门去」**。按 <kbd>E</kbd> 读完阿鸿的四段对话，手机点「继续」，最后点「好」。左上角显示 **1/6**，阿鸿就会跟上来。
2. **找到阿豪**。按 <kbd>M</kbd> 或点地球图标。如果看不到「人物」，先展开「地点列表」。切到「人物」，点阿豪旁边的「去」。
3. **在窗下喊人**。看到「阿豪 · 喊人」时，按 <kbd>E</kbd> 或点右下角的「互动」。阿嬷喊「嘘」后，去问楼下粿条店的阿叔。

> 电脑用 **WASD** 移动，手机用左下摇杆。在街上，空格和「喊」用于自由喊话。推进任务要按 **E** 或点「互动」。

[看操作截图](docs/PLAY.md#去骑楼街找阿豪) · [查队员线索](docs/PLAY.md#队员线索) · [继续上次的游戏](docs/PLAY.md#继续上次的游戏)

<details>
<summary>English quick start</summary>

[Play in English](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=en). Choose **Head out** and press **E** through Ahong’s four lines. On mobile, tap **Continue**, then **OK** on the last line. At **1/6**, he’ll follow you. Walk with **WASD** or the left joystick.

Press **M** or tap the globe. Open **People** (expand **Place list** if needed) and select **Go** next to **Ahao**. When you see **Ahao · Call out**, press **E** or tap **Interact**. If Grandma stops you, talk to the noodle vendor downstairs. Return to the same browser and site to continue your game.

<p align="center">
  <a href="docs/media/game/hello-en.jpg"><img src="docs/media/game/hello-en.jpg" width="49%" alt="Ahong greets the player in Teochew with English subtitles"></a>
  <a href="docs/media/game/people-en.jpg"><img src="docs/media/game/people-en.jpg" width="49%" alt="The People tab shows where to find Ahao and includes a Go button"></a>
</p>

**Python desktop edition** · [System architecture](#system-architecture) · [Main quest flow](#main-quest-flow)

[C4 containers](docs/figures/python-architecture-en.svg) · [Browser components](docs/figures/python-components-en.svg) · [Architecture PDF](docs/figures/python-architecture-en.pdf) · [Startup and saved games](docs/figures/project-workflow-en.svg) · [How Ahong joins and follows](docs/figures/python-workflow-en.svg)

</details>

## 本地运行

### Windows x64

在 [Releases](https://github.com/chnoorlee/chaoshan-little-planet/releases/tag/python-v1.0.1) 里选 `Chaoshan-Python-Setup-1.0.1-x64.exe`。安装包未签名，已内置 Python。点「启动 Python 版」，首次按提示下载或导入原作资源。校验并缓存后可离线玩。游玩时保持启动器开启。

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

**玩家按下 W，谁来算下一步走到哪里？** 浏览器里的 Python 函数 [`move()`](python-game/motion.py#L192-L227) 计算角色的位置和朝向，Three.js 负责把结果画出来。

启动时，[`game.py`](python-game/game.py#L40-L59) 在本机准备并提供游戏文件，浏览器通过 [`boot.js`](python-game/boot.js#L2-L18) 加载 Pyodide 和五个 Python 模块。之后，JavaScript 在浏览器内直接调用 Python，角色每走一步都无需向本机服务发请求。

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
| 保存进度 | [`progress.py`](python-game/progress.py#L92-L104) 把状态转成 JSON，[`SaveMirror`](python-game/progress_patch.py#L11-L50) 将剧情进度与角色位置、朝向分开写入 `localStorage`。 |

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

按 **E** 读完开场对话，再按 **W** 往前走、按 **A** 转弯。图的上半段是阿鸿入队时的处理，下半段是游戏每帧重复的跟随计算。

[![阿鸿入队与跟随流程图。招募时先查重，再同步场景队伍。每帧更新主角位置，按着地状态和移动距离决定是否追加轨迹点。跟随开启时沿轨迹取目标点，更新阿鸿的位置并绘制画面。](docs/figures/python-workflow.png)](docs/figures/python-workflow.png)

[高清流程图](docs/figures/python-workflow.png) · [单页 PDF](docs/figures/python-workflow.pdf) · [双语 draw.io 源图](docs/figures/python-workflow.drawio) · [English](docs/figures/python-workflow-en.svg) · [中文代码阅读指南](python-game/CODE_GUIDE.md)

**阿鸿只入队一次。** [`recruit("ahong")`](python-game/progress.py#L130-L131) 调用 [`_add()`](python-game/progress.py#L105-L110) 检查名单。首次加入返回 `True`，浏览器[尝试保存进度](python-game/progress_patch.py#L69-L78)。再次招募返回 `False`，名单保持不变。

**主角停下后，阿鸿还能追上来。** [`move()`](python-game/motion.py#L192) 更新主角的位置。主角在室外着地时，[`record()`](python-game/field.py#L69-L72) 只在轨迹为空或距上一个记录点至少 **0.1** 个单位时追加新点。只要跟随开启，即使这一帧没有新点，[`follow()`](python-game/field.py#L98-L132) 仍会更新阿鸿的位置。

**拐弯时，阿鸿要走到哪里？** 阿鸿排在第一位，目标点从最新记录点沿原路往回量 **1** 个单位。[`sample()`](python-game/field.py#L75-L95) 用二分查找定位相邻的两个轨迹点，再在两点之间插值。保留的轨迹不够长时，就取最早的点。

## English diagrams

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
