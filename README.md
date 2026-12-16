# 潮汕小星球 · CHAOSHAN LITTLE PLANET

## Python 玩法移植版

双击 `PLAY.cmd` 在原版与 Python 版之间切换，或从 [GitHub Releases](https://github.com/chnoorlee/chaoshan-little-planet/releases) 获取 Windows x64 安装包。安装包内置运行环境，原作资源首次使用时按提示单独载入。详见 [启动和实现说明](python-game/README.md)。

玩家移动、跟队、剧情判断、小游戏与存档由 Python 处理，三维渲染和部分演出沿用原版。可运行 `python python-game/replay.py` 离线对照跟队目标，详见 [重放实验](python-game/REPLAY.md)。

### Python 桌面版架构

![潮汕小星球桌面版架构。启动时本机服务提供游戏文件，浏览器通过 Pyodide 运行五个 Python 玩法模块。JavaScript 处理输入和存档，Three.js 绘制场景。](docs/figures/python-architecture.png)

[查看高清图](docs/figures/python-architecture.png) · [下载单页 PDF](docs/figures/python-architecture.pdf) · [编辑 draw.io 源图](docs/figures/python-architecture.drawio)

**玩家转弯时，队友怎么跟上？** JavaScript 把方向输入传给 [`motion.py`](python-game/motion.py)，由它计算玩家在球面上的新位置。[`field.py`](python-game/field.py) 沿玩家走过的路线，为每名队员找到落后相应距离的目标点。Three.js 再把队伍转弯的过程画出来。整段计算在浏览器内完成，无需每帧请求本机服务器。

## 原版与 Game Jam 工作区

《潮汕小星球｜正月回老家，把英歌队喊齐》的可运行副本与 **2026 Wenzhou-Kean Game Lab Game Jam** 参赛工作区。

- 原作：**Maker Jackie**（B 站 UP 主，mid `39823137`）
- 原发布页：<https://www.bilibili.com/toy/chaoshan/index.html>（B 站 Toy，toy_id `51551485824000`）
- Game Jam 主题：**Fate / 缘**
- 提交方案：方案 2（2–3 页文档 + 10–15 分钟 Demo）

## Game Jam Edition 改动

- 移除 B 站外层跳转防护与 `toy-sdk` 引用，游戏可在任意静态服务器独立运行
- 非中文浏览器默认显示英文，支持 `?lang=zh` / `?lang=en` 强制语言
- 新增 `gamejam/` 主题层（不修改游戏原逻辑）：
  - 开场「缘起」：阿鸿最后一次当头槌，天黑前把六个人喊回来
  - 右侧「缘」面板：六条缘线读取游戏存档 `chaoshan:story:v1`，随招募逐条点亮
  - 六人齐时显示「缘圆 / FULL CIRCLE」与主题落款
  - 中英双语，跟随游戏内语言切换

## 目录

```text
index.html                游戏入口（Game Jam 独立构建）
assets/                   Vite 打包的 JS / CSS
audio/                    音效与人声（cs/ 场景音，words/ 潮州话词音）
cards/                    美食与老物件插画卡（32 张 webp）
ground/                   小星球地面贴图（6 面）
models/                   人物数据（people.bin.gz、hero-*.bin.gz）与道具 glb
textures/                 世界图集
gamejam/                  Fate 主题层（theme.css / theme.js）
docs/                     提交材料与截图（media/、submission/）
serve.py                  本地静态服务器（多线程）
test_local.py             无头浏览器冒烟测试
play_test.py              玩法 / 语言 / 缘线状态测试
final_shots.py            提交材料截图脚本
asset_manifest.txt        资源清单（抓取时生成）
bilibili_shell.html       B 站外层页面（存档参考，不参与运行）
```

## 本地运行

```bash
python serve.py 8080
# 打开 http://127.0.0.1:8080/
```

可选参数：`?lang=zh` / `?lang=en`、`?skipintro=1`（跳过缘起）。

## 内容与版权

故事、人物、美术与声音的署名与授权信息见游戏内「制作信息」页，摘要见 [NOTICE.md](NOTICE.md)。
除原作者明确授权的范围外，不得再分发本仓库中的美术、音频与文本资源。
