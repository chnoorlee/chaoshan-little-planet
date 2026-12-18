# 导出和预览移动端试玩版

[游玩指南](../../docs/PLAY.md) · [Python 版说明](../README.md) · [Play in English](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=en)

## 本机预览

在仓库根目录打开 PowerShell，依次运行下面两条命令。第一条把站点导出到 `_build/demo/`，第二条启动本机服务。首次导出时，请选一个新的目录，以免混入其他文件。

```powershell
python -B -X utf8 python-game/mobile/build_site.py _build/demo
python serve.py 8080 _build/demo/public
```

打开 `http://127.0.0.1:8080/`，在地址末尾加上下表中的参数。把 `lang=zh` 改为 `lang=en` 就能切换到英文。表格第一列的链接可以直接在线试玩。

| 在线试玩入口 | 本机预览时添加的参数 | 实际加载的页面 |
| --- | --- | --- |
| [首页试玩和二维码](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh) | `?engine=js&compat=1&lite=1&spawn=1&lang=zh` | `touch.html` |
| [尝试恢复上次的位置](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&lang=zh) | `?engine=js&compat=1&lite=1&lang=zh` | `touch.html` |
| [在线 Python 版](https://chaoshan-play.vercel.app/?engine=python&lang=zh) | `?engine=python&lang=zh` | `play.html` |

如果网址里没指定 `engine`，[入口页](landscape.html#L106-L110)会在 iOS 设备上默认使用 JavaScript，其他设备默认使用 Python。

## 导出与部署

部署到 Vercel 时，项目根目录要选同时包含 `vercel.json` 和 `public/` 的导出目录。按上面的命令操作，选 `_build/demo/` 即可。请沿用原来的域名，方便玩家在同一浏览器中继续读档。

导出脚本会校验仓库里的资源，沿用 Python 版的启动逻辑，再把角色模型打包。触屏设备请求一个角色包，内存充足的桌面浏览器会请求两个。如果浏览器无法按流解压，就改为逐个读取模型文件。解释器、角色包和场景资源都用内容哈希区分缓存版本。

修改运行环境或 Python 模块的导入语句后，用全新的浏览器配置测试游戏能否正常加载、对话和移动。只有解释器版本和游戏导入的模块都符合预期时，导出脚本才会精简标准库。桌面版始终使用完整的标准库。

## 手机上如何读档和恢复画面

首页试玩链接和二维码都带有 `spawn=1`。用这个入口继续游戏时，玩家会从村口出发，手帖和队伍都还在。想尝试恢复上次的位置，请在原浏览器、原站点去掉 `spawn=1` 后再进入游戏。

iPhone 和 iPad 默认采用单通道渲染。如果只看得到按钮，村庄始终不显示，游戏会先把镜头转回角色身上。必要时，游戏可以切换渲染方式重试一次。游玩过程中若无法保存进度，游戏会跳过自动重载。

部署后，用手机扫码，读完开场对白，确认摇杆后面能看到村庄。再转动手机、走几步，退出后重新打开游戏，检查能否继续读档。
