# 《潮汕小星球》图集制图与检查记录

[返回十张图与源码索引](../README.md) · [演示文稿](../chaoshan-architecture.pptx) · [整册 PDF](../chaoshan-architecture.pdf) · [可编辑源图](../chaoshan-architecture.drawio)

## 如何使用

课堂上可以先演示阿鸿入队，再到渔港帮阿海找回狮头鹅。对照第 1、3、7 页，依次讲清三个问题。玩家按下 **E** 后，哪些模块参与处理？屏幕上为什么出现「还给他」？阿海在哪一步加入队伍？想讲队员怎样跟着玩家拐弯，可以把第 6 页和[轨迹采样函数](../../../python-game/field.py#L75-L95)放在一起看。

[figures](../figures/) 目录里，每张图都有 draw.io、PNG 和 PDF 三种格式。演示文稿采用 16∶9 的整页高清图片，每页附有讲解备注。要修改文字、节点或连线，请用 diagrams.net 打开对应的 draw.io 文件。改好后，记得同步更新单页图、合集和演示文稿。

## 对照范围

制图依据是[源码版本 6650f8f](https://github.com/chnoorlee/chaoshan-little-planet/tree/6650f8fd5fffae598458d5ceb9b07a67736a96c4)。[图集索引](../README.md)列出了每页对应的源码链接，下表说明各页着重展示了哪些内容，以及哪些细节做了简化。

| 页码 | 主要依据 | 表达范围 |
| --- | --- | --- |
| 01–02 | [游戏文件组装](../../../python-game/game.py#L40-L59)、[静态站导出](../../../python-game/mobile/build_site.py#L290-L335)、[浏览器加载](../../../python-game/boot.js#L2-L30) | 对照本机运行、扫码试玩和原版网页。箭头表示各层之间的数据流向，具体函数调用见第 3 页。 |
| 03–04 | [主包](../../../assets/index-pgfQKboG.js#L6255)、[运动接入](../../../python-game/motion_patch.py)、[剧情接入](../../../python-game/story_patch.py)、[进度接入](../../../python-game/progress_patch.py)、[场景接入](../../../python-game/field_patch.py) | 选取 Python 版中有代表性的函数调用，保留原作的类名和变量名，省略底层绘制细节。 |
| 05 | [外层开场](../../../python-game/mobile/opening.js)、[交接条件](../../../python-game/mobile/build_site.py#L167-L199)、[启动准备](../../../python-game/startup.py#L43-L73) | 以手机上第一次玩、游戏加载完之前就点了「出门去」的玩家为例。并行步骤的实际完成顺序取决于网络与设备，箭头间距不代表耗时。 |
| 06 | [运动](../../../python-game/motion.py)、[场景几何函数](../../../python-game/motion_bridge.js)、[队伍采样](../../../python-game/field.py#L39-L132) | 记录距离、队员间隔和追赶阈值来自代码。累计路程 10、相邻点 8.0 和 8.4 为教学算例。 |
| 07–08 | [剧情规则](../../../python-game/story.py)、[剧情桥接](../../../python-game/story_bridge.js)、[动作选择](../../../python-game/field.py#L19-L25) | 说明怎样复用任务计划、执行操作、招募队员和推进结局。省略无关对白、其他支线和镜头调度。 |
| 09 | [活动规则](../../../python-game/festival.py)、[场景调用](../../../python-game/field_patch.py#L11-L59) | 分别说明按下按键、更新每一帧和结算成绩时的处理。练对槌和巡游共用一列。 |
| 10 | [存档模型](../../../python-game/progress.py)、[存档镜像](../../../python-game/progress_patch.py)、[移动端恢复](../../../python-game/mobile/render.js#L44-L114) | 分别说明剧情和位置的保存与恢复。画面异常的处理流程只针对进入村庄后的场景，标题页有单独的检查。 |

## 导出和复核

- 用 draw.io 原生图形、文本和线段构建每页，通过本地 diagrams.net 查看器在 Edge 中渲染。每张 PNG 为 3200 × 1800。PDF 保留可搜索的中文与函数名。
- 逐页查看 PDF 预览，检查时序、箭头、判断分支、颜色、文字边界和中文显示。调整了层间连线、外层开场与内页顺序、跟随算例的坐标比例、节奏活动判定顺序。
- 检查了十页共 539 个文字对象，核对文字是否越界或相互重叠。对照单页与合集的图形 XML、PDF 文字和十个书签，逐字节核对演示文稿中的十张图片与单页 PNG，并确认每页都附有讲解备注。
- 制图时，项目已有的 33 项 Python 测试全部通过。未测量手机扫码后进入游戏的实际耗时。

游戏原作 **Maker Jackie**。Codex 协助整理源码、制图与核对，原作说明见 [NOTICE.md](../../../NOTICE.md)。
