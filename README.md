# 潮汕小星球 · CHAOSHAN LITTLE PLANET

《潮汕小星球｜正月回老家，把英歌队喊齐》的可运行副本与 **2026 Wenzhou-Kean Game Lab Game Jam** 参赛工作区。

- 原作：**Maker Jackie**（B 站 UP 主，mid `39823137`）
- 原发布页：<https://www.bilibili.com/toy/chaoshan/index.html>（B 站 Toy，toy_id `51551485824000`）
- 本仓库用途：在原作者授权/本人作品前提下，为 Game Jam 制作独立版本、演示与提交材料

## 目录

```text
index.html                游戏入口（B 站构建，含站内跳转防护，待改造）
bilibili_shell.html       B 站外层页面（存档参考，不参与运行）
assets/                   Vite 打包的 JS / CSS
audio/                    音效与人声（cs/ 场景音，words/ 潮州话词音）
cards/                    美食与老物件插画卡（32 张 webp）
ground/                   小星球地面贴图（6 面）
models/                   人物数据（people.bin.gz）与道具 glb
textures/                 世界图集
serve.py                  本地静态服务器
test_local.py             无头浏览器冒烟测试
asset_manifest.txt        资源清单（抓取时生成）
```

## 本地运行

```bash
python serve.py 8080
# 打开 http://127.0.0.1:8080/
```

> 注意：当前 `index.html` 是 B 站专用构建，检测到不在 B 站 iframe 中会跳回 B 站。
> Game Jam 版本会移除该防护与 B 站 SDK 引用，见后续提交。

## 内容与版权

故事、人物、美术与声音的署名与授权信息见游戏内「制作信息」页，摘要见 [NOTICE.md](NOTICE.md)。
除原作者明确授权的范围外，不得再分发本仓库中的美术、音频与文本资源。
