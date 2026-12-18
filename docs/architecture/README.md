# 《潮汕小星球》技术架构与模块调用

[项目首页](../../README.md) · [玩法说明](../PLAY.md) · [Python 源码导读](../../python-game/CODE_GUIDE.md) · [制图依据与检查记录](reports/DRAWIO_REPORT.md)

在渔港，按同一个 **E** 键，空手时能跟阿海说话，抱着鹅时却能把鹅还给他。游戏怎么知道你想做什么？这十张图从这个例子讲起，配合源码，介绍角色移动、任务判断、小游戏和存档。

**课堂演示**可以先打开[在线 Python 版](https://chaoshan-play.vercel.app/?engine=python&lang=zh)，照着[游玩指南](../PLAY.md#去渔港找阿海)跟阿鸿去渔港。把大头还给阿海后，等队伍人数从 **1/6** 变成 **2/6**，再对照 [PPT](chaoshan-architecture.pptx) 讲三页。

- **第 1 页**先看整个过程，从玩家按键讲到阿海入队。
- **第 3 页**看游戏主循环，分清哪些计算每帧都要做，哪些只在剧情变化时执行。
- **第 7 页**回到渔港，看「还给他」这个选项什么时候出现，什么时候才会执行。

每页 PPT 都有讲解备注。图 02 和图 05 中加载 Pyodide 的步骤适用于在线 Python 版。项目首页的试玩按钮和二维码打开 [JavaScript 兼容版](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh)。两版共用开场页，进入村庄时加载的游戏文件不同。

想查函数名，可以在[带书签的 PDF](chaoshan-architecture.pdf) 里搜索。需要修改图中的节点、文字或连线，请下载[十页 draw.io 源图](chaoshan-architecture.drawio)，用 diagrams.net 打开。

| 图号 | 主题 | 高清图 | 单页文档 | 可编辑文件 |
| --- | --- | --- | --- | --- |
| 01 | [技术架构与模块调用总览](#fig-1) | [PNG](figures/01-overview.png) | [PDF](figures/01-overview.pdf) | [draw.io](figures/01-overview.drawio) |
| 02 | [交付路径与浏览器运行架构](#fig-2) | [PNG](figures/02-architecture.png) | [PDF](figures/02-architecture.pdf) | [draw.io](figures/02-architecture.drawio) |
| 03 | [从主循环出发的模块调用关系](#fig-3) | [PNG](figures/03-call-graph.png) | [PDF](figures/03-call-graph.pdf) | [draw.io](figures/03-call-graph.drawio) |
| 04 | [模块调用矩阵与数据流向](#fig-4) | [PNG](figures/04-module-calls.png) | [PDF](figures/04-module-calls.pdf) | [draw.io](figures/04-module-calls.drawio) |
| 05 | [在线 Python 版的启动时序](#fig-5) | [PNG](figures/05-startup.png) | [PDF](figures/05-startup.pdf) | [draw.io](figures/05-startup.drawio) |
| 06 | [球面移动与英歌队跟随](#fig-6) | [PNG](figures/06-motion.png) | [PDF](figures/06-motion.pdf) | [draw.io](figures/06-motion.drawio) |
| 07 | [任务计划、候选筛选与动作执行](#fig-7) | [PNG](figures/07-interaction.png) | [PDF](figures/07-interaction.pdf) | [draw.io](figures/07-interaction.drawio) |
| 08 | [七个剧情阶段与五条招募分支](#fig-8) | [PNG](figures/08-quests.png) | [PDF](figures/08-quests.pdf) | [draw.io](figures/08-quests.drawio) |
| 09 | [小游戏的按键、逐帧判定与结算](#fig-9) | [PNG](figures/09-festival.png) | [PDF](figures/09-festival.pdf) | [draw.io](figures/09-festival.drawio) |
| 10 | [剧情存档、位置恢复与移动端异常处理](#fig-10) | [PNG](figures/10-save.png) | [PDF](figures/10-save.pdf) | [draw.io](figures/10-save.drawio) |

[原作的 JavaScript 主文件](../../assets/index-pgfQKboG.js#L6255)经过压缩，GitHub 可能只显示一行的部分内容。图里保留了原有的函数名和变量名。下载源码后，可以搜索 `function Wt(e)`、`giveGoose()`、`$.onInteract=`、`function Re()` 或 `function We(e)`，再对照各图下方的源码链接，查看 Python 版改动了哪些地方。

<a id="fig-1"></a>

## 01　技术架构与模块调用总览

[![从玩家交还狮头鹅到阿海入队，四个区域依次对应分层架构、一次调用的时序、模块职责和游戏主线。](figures/01-overview.png)](figures/01-overview.png)

抱着大头走到阿海身边，画面上会出现「还给他」。这时阿海还没入队。玩家按下 **E** 后，`giveGoose()` 先让阿海道谢。等对白结束，回调函数才会清空手持物，把阿海加入队伍。

[game.py 40–61](../../python-game/game.py#L40-L61) · [story_bridge.js 42–81](../../python-game/story_bridge.js#L42-L81) · [story.py 103–142](../../python-game/story.py#L103-L142) · [progress.py 130–131](../../python-game/progress.py#L130-L131)

<a id="fig-2"></a>

## 02　交付路径与浏览器运行架构

[![本机服务与扫码版静态站共用打包逻辑，浏览器内的 Pyodide 负责加载 Python。](figures/02-architecture.png)](figures/02-architecture.png)

在本机运行时，[`Host`](../../python-game/game.py#L95-L105) 只监听 `127.0.0.1`。Python 版默认使用端口 `18763`。在线版直接用仓库资源生成一个入口页 `index.html` 和两个游戏页面。[入口页](../../python-game/mobile/landscape.html#L106-L110)会根据网址参数和设备类型，打开 `play.html`（Python）或 `touch.html`（JavaScript）。GitHub Pages 和本机的 `--html` 模式都运行原作的 JavaScript 主文件。

[game.py 23–106](../../python-game/game.py#L23-L106) · [resources.py 25–116](../../python-game/resources.py#L25-L116) · [startup.py 43–73](../../python-game/startup.py#L43-L73) · [mobile/build_site.py 324–371](../../python-game/mobile/build_site.py#L324-L371) · [boot.js 1–30](../../python-game/boot.js#L1-L30)

<a id="fig-3"></a>

## 03　从主循环出发的模块调用关系

[![动画帧分支分别进入移动、跟随、剧情计划、交互选择和活动结算，招募回调另行写入进度。](figures/03-call-graph.png)](figures/03-call-graph.png)

先找到主循环 `Wt`，再按场景状态沿分支往下看。`g` 代表玩家，`w` 是队伍，`le` 是剧情对象，`M` 是当前的小游戏，`$` 是界面对象。图下方单独画出了剧情事件触发后，程序如何写入进度。

[motion_patch.py 3–9](../../python-game/motion_patch.py#L3-L9) · [field_patch.py 11–82](../../python-game/field_patch.py#L11-L82) · [story_patch.py 12–31](../../python-game/story_patch.py#L12-L31) · [progress_patch.py 52–81](../../python-game/progress_patch.py#L52-L81)

<a id="fig-4"></a>

## 04　模块调用矩阵与数据流向

[![十一条路径逐行列出场景调用者、接入点、Python 函数和结果。](figures/04-module-calls.png)](figures/04-module-calls.png)

要改玩法，先在第三列找对应的 Python 函数，再回到第二列找调用它的代码。准备资源时，`*_patch.py` 会改写 JavaScript 文件在内存里的副本。游戏运行时，JavaScript 通过 `PY` 调用各模块。移动相关的函数直接读写场景对象，任务计划和存档则用 JSON 传递。

[game.py 40–61](../../python-game/game.py#L40-L61) · [motion_bridge.js 1–16](../../python-game/motion_bridge.js#L1-L16) · [story_bridge.js 1–40](../../python-game/story_bridge.js#L1-L40) · [progress_patch.py 10–40](../../python-game/progress_patch.py#L10-L40) · [field_patch.py 60–82](../../python-game/field_patch.py#L60-L82)

<a id="fig-5"></a>

## 05　首次扫码到进入村庄的调用时序

图中的 `play.html` 对应 `engine=python`。扫项目首页的二维码时，`engine=js` 会打开 `touch.html`，跳过图中的 Python 加载步骤。

[![首访开场、游戏内页和 Python 并行准备，读完对白且场景就绪后交接。](figures/05-startup.png)](figures/05-startup.png)

用手机第一次打开游戏，如果先点了「出门去」，就能一边等素材加载，一边读六句开场对白。如果游戏页面已经就绪，玩家还没开始读对白，就直接显示动态标题画面。等待达到 40 秒时，页面会提示手动重试。图中箭头只表示执行顺序和依赖关系，未测量手机首次加载的实际耗时。

[mobile/landscape.html 55–113](../../python-game/mobile/landscape.html#L55-L113) · [mobile/opening.js 3–15](../../python-game/mobile/opening.js#L3-L15) · [mobile/opening.js 45–137](../../python-game/mobile/opening.js#L45-L137) · [mobile/build_site.py 167–199](../../python-game/mobile/build_site.py#L167-L199) · [boot.js 2–46](../../python-game/boot.js#L2-L46)

<a id="fig-6"></a>

## 06　球面移动与英歌队跟随

[![固定步物理、场景回调、按累计路程记录脚印、二分查找与插值示例。](figures/06-motion.png)](figures/06-motion.png)

用图中的例子算一遍。假设最新轨迹点的累计路程是 **10**，第二名队员要沿原路往回量 `1 + 0.82 × 1 = 1.82` 个单位，目标点的累计路程就是 **8.18**。如果相邻两点对应的路程是 8.0 和 8.4，插值权重就是 `(8.18 − 8.0) ÷ (8.4 − 8.0) = 0.45`。这组数字用于演示[轨迹取样](../../python-game/field.py#L75-L95)的计算过程。

[motion.py 98–170](../../python-game/motion.py#L98-L170) · [motion.py 192–227](../../python-game/motion.py#L192-L227) · [motion_bridge.js 3–16](../../python-game/motion_bridge.js#L3-L16) · [field.py 39–132](../../python-game/field.py#L39-L132)

<a id="fig-7"></a>

## 07　任务计划、候选筛选与动作执行

[![剧情桥接缓存计划，场景逐帧筛选候选动作，玩家确认后才执行。](figures/07-interaction.png)](figures/07-interaction.png)

从蕉林走回渔港时，玩家的位置一直在变。只要队伍、事件记录、手持物和回家呼唤的状态都没变，游戏就会沿用上一次的任务计划。至于下一步该把箭头指向谁、身边有哪些操作，仍需根据当前位置判断。

如果附近有多个选项，`choose_action()` 会为每项计算一个分数，取最低的一项。暂时不能执行的操作会额外加 `0.5` 分，仍有可能显示在屏幕上。这时按 **E**，游戏也不会执行这项操作。

[story_bridge.js 2–40](../../python-game/story_bridge.js#L2-L40) · [story_bridge.js 42–90](../../python-game/story_bridge.js#L42-L90) · [story.py 179–191](../../python-game/story.py#L179-L191) · [field_patch.py 75–82](../../python-game/field_patch.py#L75-L82) · [field.py 19–36](../../python-game/field.py#L19-L36)

<a id="fig-8"></a>

## 08　七个剧情阶段与五条招募分支

[![阿鸿开场入队，其余五人可交错招募。之后为合影、五站巡游、告别、呼唤和结局。](figures/08-quests.png)](figures/08-quests.png)

开场由阿鸿先入队。想和阿娟练对槌，队伍里至少要有两人。想帮阿蕊叠罗汉，至少要有三人。巡游时，只有从第一站起连续完成的站点才计入进度。告别后，六名队员依次回家，阿母第一次喊你时就能回老厝。结尾的侨批还会提到伙伴入队的顺序、小游戏成绩、尝过的食物和见过的村民。

[story.py 9–45](../../python-game/story.py#L9-L45) · [story.py 103–165](../../python-game/story.py#L103-L165) · [story.py 204–239](../../python-game/story.py#L204-L239) · [story_bridge.js 91–106](../../python-game/story_bridge.js#L91-L106)

<a id="fig-9"></a>

## 09　小游戏的按键、逐帧判定与结算

[![捶牛肉丸、练对槌与巡游、工夫茶的得分条件和结果回调。](figures/09-festival.png)](figures/09-festival.png)

- **捶牛肉丸**时，第一次捶中，阿炎会要求重来，这次不计分。
- **练对槌和巡游**都按八拍判定。按键比鼓点早或晚不超过 0.16 秒就算命中，每拍只判一次。
- **分工夫茶**时，倒洒了也算一次。分完茶，游戏会比较三只杯子里最高和最低的水位，根据差值选择对白。

[field_patch.py 11–59](../../python-game/field_patch.py#L11-L59) · [festival.py 9–63](../../python-game/festival.py#L9-L63) · [festival.py 66–133](../../python-game/festival.py#L66-L133) · [festival.py 136–176](../../python-game/festival.py#L136-L176)

<a id="fig-10"></a>

## 10　剧情存档、位置恢复与移动端异常处理

[![两份存档各自校验，手机另有位置修复、重置镜头和切换渲染模式的回退路径。](figures/10-save.png)](figures/10-save.png)

浏览器分开保存剧情和位置。`chaoshan:story:v1` 存剧情进度，`unspool:pose:v1` 存角色位置和朝向。两个键名都以 `v1` 结尾，目前写入的 JSON 格式版本都是 `2`。

保存时，游戏先更新内存里的记录，再尝试写入浏览器的本地存储。手机上如果连续检测到空白画面，游戏会先重置视角。只有在进度可以保存时，才会尝试重新加载并续玩。

首页的试玩链接带有 `spawn=1`，每次都从村口出发。想试着回到上次离开的地方，请用原来的浏览器打开[继续游戏入口](../PLAY.md#继续上次的游戏)。

[progress.py 62–110](../../python-game/progress.py#L62-L110) · [progress.py 145–186](../../python-game/progress.py#L145-L186) · [progress_patch.py 5–81](../../python-game/progress_patch.py#L5-L81) · [mobile/build_site.py 228–257](../../python-game/mobile/build_site.py#L228-L257) · [mobile/render.js 44–114](../../python-game/mobile/render.js#L44-L114)

---

游戏原作 **Maker Jackie**。图集依据仓库代码整理，Codex 协助制图、核对调用关系与撰写说明。素材权属和使用范围见 [NOTICE.md](../../NOTICE.md)。
