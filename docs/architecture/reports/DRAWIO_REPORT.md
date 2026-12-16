# 《潮汕小星球》图集制图与检查记录

[返回十张图与源码索引](../README.md) · [演示文稿](../chaoshan-architecture.pptx) · [整册 PDF](../chaoshan-architecture.pdf) · [可编辑源图](../chaoshan-architecture.drawio)

## 如何使用

第 1 页把分层架构、交互时序、模块职责和主线放在同一屏。课堂上可以先讲第 1、3、7 页，用交还狮头鹅串起玩家输入、候选筛选和招募。若要解释物理计算，可展开第 6 页并配合[离线重放](../../../python-game/REPLAY.md)。

每页在 [figures](../figures/) 下各有一份 draw.io、PNG 和 PDF。演示文稿采用 16∶9 整页高清图片并附讲者备注。修改文字、节点或连线时，用 diagrams.net 打开对应的源图，再同步更新单页、合集与演示文稿。

## 对照范围

图集对应[源码快照 6650f8f](https://github.com/chnoorlee/chaoshan-little-planet/tree/6650f8fd5fffae598458d5ceb9b07a67736a96c4)。逐图链接见[图集索引](../README.md)，下表记录内容的取舍。

| 页码 | 主要依据 | 表达范围 |
| --- | --- | --- |
| 01–02 | [游戏文件组装](../../../python-game/game.py#L40-L59)、[静态站导出](../../../python-game/mobile/build_site.py#L290-L335)、[浏览器加载](../../../python-game/boot.js#L2-L30) | 区分本机、扫码站点和原版 HTML。分层箭头表示层间流向，独立函数调用见第 3 页。 |
| 03–04 | [主包](../../../assets/index-pgfQKboG.js#L6255)、[运动接入](../../../python-game/motion_patch.py)、[剧情接入](../../../python-game/story_patch.py)、[进度接入](../../../python-game/progress_patch.py)、[场景接入](../../../python-game/field_patch.py) | 追踪改写后实际调用的代表性路径。保留当前主包的类名和变量名，省略底层绘制细节。 |
| 05 | [外层开场](../../../python-game/mobile/opening.js)、[交接条件](../../../python-game/mobile/build_site.py#L167-L199)、[启动准备](../../../python-game/startup.py#L43-L73) | 以先点开场的触屏新访客为例。并行步骤的实际完成顺序取决于网络与设备，箭头间距不代表耗时。 |
| 06 | [运动](../../../python-game/motion.py)、[场景几何函数](../../../python-game/motion_bridge.js)、[队伍采样](../../../python-game/field.py#L39-L132) | 记录距离、队员间隔和追赶阈值来自代码。累计路程 10、相邻点 8.0 和 8.4 为教学算例。 |
| 07–08 | [剧情规则](../../../python-game/story.py)、[剧情桥接](../../../python-game/story_bridge.js)、[动作选择](../../../python-game/field.py#L19-L25) | 展开计划缓存、动作执行、招募和收尾。省略无关对白、其他支线和镜头调度。 |
| 09 | [活动规则](../../../python-game/festival.py)、[场景调用](../../../python-game/field_patch.py#L11-L62) | 分开按键判定、按帧更新与结果回调。练对槌和巡游共用一列。 |
| 10 | [存档模型](../../../python-game/progress.py)、[存档镜像](../../../python-game/progress_patch.py)、[移动端恢复](../../../python-game/mobile/render.js#L44-L114) | 展开剧情和位置两份存档。画面异常分支针对可交互的村庄场景，标题页另有初始检查。 |

## 导出和复核

- 用 draw.io 原生图形、文本和线段构建每页，通过本地 diagrams.net 查看器在 Edge 中渲染。每张 PNG 为 3200 × 1800。PDF 保留可搜索的中文与函数名。
- 逐页查看 PDF 预览，检查时序、箭头、判断分支、颜色、文字边界和中文显示。调整了层间连线、外层开场与内页顺序、跟随算例的坐标比例、节奏活动判定顺序。
- 对十页共 539 个文字对象检查边界和文字间重叠。核对单页与合集的图形 XML、PDF 文字和十个书签，检查演示文稿内的十张图片与单页 PNG 逐字节一致，每页均有讲者备注。
- 在 `python-game/` 执行 `python -B -X utf8 -m unittest discover -p "test_*.py"`，33 项测试通过。测试覆盖仓库现有用例，未测量真机扫码时间。

游戏原作 **Maker Jackie**。Codex 协助整理源码、制图与核对，原作说明见 [NOTICE.md](../../../NOTICE.md)。
