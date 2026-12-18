# 潮汕小星球 · 技术架构与模块调用

[项目首页](../../README.md) · [玩法说明](../PLAY.md) · [Python 源码导读](../../python-game/CODE_GUIDE.md) · [制图依据与检查记录](reports/DRAWIO_REPORT.md)

**先选运行版本。** 图 02 和图 05 里的 Pyodide 加载过程适用于[在线 Python 版](https://chaoshan-play.vercel.app/?engine=python&lang=zh)。首页按钮和二维码打开[JavaScript 兼容版](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh)，共用开场页，但进村时加载不同的游戏文件。

**课堂演示**可以从 [PowerPoint](chaoshan-architecture.pptx) 第 1 页开始，接着讲第 3 页的主循环和第 7 页的交互实例。每页都附讲解备注。

**查阅与修改**可用[带书签的 PDF](chaoshan-architecture.pdf) 搜索函数名，或下载[十页 draw.io 源图](chaoshan-architecture.drawio)在 diagrams.net 中编辑节点、文字和连线。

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

图中保留了[原始场景主包](../../assets/index-pgfQKboG.js#L6255)中的短名称，便于搜索 `function Wt(e)`、`giveGoose()`、`$.onInteract=`、`function Re()` 和 `function We(e)`。原始主包经过压缩，GitHub 可能不显示完整行。玩法改写点见各图下方的源码链接。

<a id="fig-1"></a>

## 01　技术架构与模块调用总览

[![从玩家交还狮头鹅到阿海入队，四个区域依次对应分层架构、一次调用的时序、模块职责和游戏主线。](figures/01-overview.png)](figures/01-overview.png)

程序先判断有哪些可用操作，玩家确认后才调用动作。在交还狮头鹅的例子里，`giveGoose()` 播放感谢对白，回调再清空手持物并招募阿海。

[game.py 40–61](../../python-game/game.py#L40-L61) · [story_bridge.js 42–81](../../python-game/story_bridge.js#L42-L81) · [story.py 103–142](../../python-game/story.py#L103-L142) · [progress.py 130–131](../../python-game/progress.py#L130-L131)

<a id="fig-2"></a>

## 02　交付路径与浏览器运行架构

[![本机服务与扫码版静态站共用打包逻辑，浏览器内的 Pyodide 负责加载 Python。](figures/02-architecture.png)](figures/02-architecture.png)

本机由 [`Host`](../../python-game/game.py#L95-L105) 在回环地址提供文件，Python 版默认端口为 18763。在线版构建时直接从仓库取资源，输出外层 `index.html` 和两个游戏内页。[入口逻辑](../../python-game/mobile/landscape.html#L106-L110)根据参数和设备选择 `play.html`（Python）或 `touch.html`（JavaScript）。GitHub Pages 和 `--html` 路径运行原始主包。

[game.py 23–106](../../python-game/game.py#L23-L106) · [resources.py 25–116](../../python-game/resources.py#L25-L116) · [startup.py 43–73](../../python-game/startup.py#L43-L73) · [mobile/build_site.py 324–371](../../python-game/mobile/build_site.py#L324-L371) · [boot.js 1–30](../../python-game/boot.js#L1-L30)

<a id="fig-3"></a>

## 03　从主循环出发的模块调用关系

[![动画帧分支分别进入移动、跟随、剧情计划、交互选择和活动结算，招募回调另行写入进度。](figures/03-call-graph.png)](figures/03-call-graph.png)

图中 `g` 是玩家，`w` 是队伍，`le` 是剧情对象，`M` 是正在进行的小游戏，`$` 是界面对象。`Wt` 按场景状态执行不同分支。图下方单列一次剧情事件触发的写入。

[motion_patch.py 3–9](../../python-game/motion_patch.py#L3-L9) · [field_patch.py 11–82](../../python-game/field_patch.py#L11-L82) · [story_patch.py 12–31](../../python-game/story_patch.py#L12-L31) · [progress_patch.py 52–81](../../python-game/progress_patch.py#L52-L81)

<a id="fig-4"></a>

## 04　模块调用矩阵与数据流向

[![十一条路径逐行列出场景调用者、接入点、Python 函数和结果。](figures/04-module-calls.png)](figures/04-module-calls.png)

修改规则时先找第三列，再回查第二列。`*_patch.py` 在准备资源时改写 JS 副本。运行时通过 `PY` 调用模块，运动代码直接读写场景对象，任务计划和存档则通过 JSON 传递。

[game.py 40–61](../../python-game/game.py#L40-L61) · [motion_bridge.js 1–16](../../python-game/motion_bridge.js#L1-L16) · [story_bridge.js 1–40](../../python-game/story_bridge.js#L1-L40) · [progress_patch.py 10–40](../../python-game/progress_patch.py#L10-L40) · [field_patch.py 60–82](../../python-game/field_patch.py#L60-L82)

<a id="fig-5"></a>

## 05　首次扫码到进入村庄的调用时序

图中的 `play.html` 对应 `engine=python`。扫项目首页的二维码时，`engine=js` 会打开 `touch.html`，跳过图中的 Python 加载步骤。

[![首访开场、游戏内页和 Python 并行准备，读完对白且场景就绪后交接。](figures/05-startup.png)](figures/05-startup.png)

先点开场的触屏访客可以在资源加载期间读六句对白。若内页先就绪且玩家还未开始阅读，就直接显示动态标题。40 秒等待提示提供手动重试。时序图表达先后与依赖，没有测量真机首开耗时。

[mobile/landscape.html 55–113](../../python-game/mobile/landscape.html#L55-L113) · [mobile/opening.js 3–15](../../python-game/mobile/opening.js#L3-L15) · [mobile/opening.js 45–137](../../python-game/mobile/opening.js#L45-L137) · [mobile/build_site.py 167–199](../../python-game/mobile/build_site.py#L167-L199) · [boot.js 2–46](../../python-game/boot.js#L2-L46)

<a id="fig-6"></a>

## 06　球面移动与英歌队跟随

[![固定步物理、场景回调、按累计路程记录脚印、二分查找与插值示例。](figures/06-motion.png)](figures/06-motion.png)

图中 `8.18` 是算例。最新脚印的累计路程设为 10，第二名队员回溯 `1 + 0.82 × 1`。落在 8.0 和 8.4 两点之间时，插值权重为 0.45。具体计算见[轨迹采样函数](../../python-game/field.py#L75-L95)。

[motion.py 98–170](../../python-game/motion.py#L98-L170) · [motion.py 192–227](../../python-game/motion.py#L192-L227) · [motion_bridge.js 3–16](../../python-game/motion_bridge.js#L3-L16) · [field.py 39–132](../../python-game/field.py#L39-L132)

<a id="fig-7"></a>

## 07　任务计划、候选筛选与动作执行

[![剧情桥接缓存计划，场景逐帧筛选候选动作，玩家确认后才执行。](figures/07-interaction.png)](figures/07-interaction.png)

剧情计划的签名不含玩家位置。行走时可以复用任务计划，同时重新算附近动作和最近目标。禁用项有 0.5 的额外代价，仍可能显示为提示。交互处理器会阻止执行禁用项。

[story_bridge.js 2–40](../../python-game/story_bridge.js#L2-L40) · [story_bridge.js 42–90](../../python-game/story_bridge.js#L42-L90) · [story.py 179–191](../../python-game/story.py#L179-L191) · [field_patch.py 75–82](../../python-game/field_patch.py#L75-L82) · [field.py 19–36](../../python-game/field.py#L19-L36)

<a id="fig-8"></a>

## 08　七个剧情阶段与五条招募分支

[![阿鸿开场入队，其余五人可交错招募。之后为合影、五站巡游、告别、呼唤和结局。](figures/08-quests.png)](figures/08-quests.png)

阿娟需要至少两人在队，阿蕊需要至少三人。巡游按连续完成的站点计数。告别后六名队员依次回家，阿母首次喊玩家后即可回老厝。结局侨批引用入队顺序、活动成绩、尝过的食物和见过的村民。

[story.py 9–45](../../python-game/story.py#L9-L45) · [story.py 103–165](../../python-game/story.py#L103-L165) · [story.py 204–239](../../python-game/story.py#L204-L239) · [story_bridge.js 91–106](../../python-game/story_bridge.js#L91-L106)

<a id="fig-9"></a>

## 09　小游戏的按键、逐帧判定与结算

[![捶牛肉丸、练对槌与巡游、工夫茶的得分条件和结果回调。](figures/09-festival.png)](figures/09-festival.png)

捶丸首中不计分。练对槌与巡游共用八拍规则，误差不超过 0.16 秒算命中，每拍只能判一次。分茶时即使倒洒也消耗次数，剧情按三杯水位的最高值与最低值之差选择对白。

[field_patch.py 11–59](../../python-game/field_patch.py#L11-L59) · [festival.py 9–63](../../python-game/festival.py#L9-L63) · [festival.py 66–133](../../python-game/festival.py#L66-L133) · [festival.py 136–176](../../python-game/festival.py#L136-L176)

<a id="fig-10"></a>

## 10　剧情存档、位置恢复与移动端异常处理

[![两份存档各自校验，手机另有位置修复、重置镜头和切换渲染模式的回退路径。](figures/10-save.png)](figures/10-save.png)

剧情使用 `chaoshan:story:v1`，位置使用 `unspool:pose:v1`，两个键中当前写入的 JSON 版本都是 2。内存快照先更新，再尝试写本地存储。手机端连续检测到空白画面时先重置视角，有可持久化的进度才尝试重载续玩。

首页试玩链接带有 `spawn=1`，从村口出发。想尝试恢复上次的位置，请在原浏览器使用[不带这个参数的入口](../PLAY.md#继续上次的游戏)。

[progress.py 62–110](../../python-game/progress.py#L62-L110) · [progress.py 145–186](../../python-game/progress.py#L145-L186) · [progress_patch.py 5–81](../../python-game/progress_patch.py#L5-L81) · [mobile/build_site.py 228–257](../../python-game/mobile/build_site.py#L228-L257) · [mobile/render.js 44–114](../../python-game/mobile/render.js#L44-L114)

---

游戏原作 **Maker Jackie**。图集依据仓库代码整理，Codex 协助制图、核对调用关系与撰写说明。素材权属和使用范围见 [NOTICE.md](../../NOTICE.md)。
