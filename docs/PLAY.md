# 《潮汕小星球》游玩指南

**[开始游戏](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh)** · [Play in English](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=en) · [队员线索](#队员线索) · [继续上次的游戏](#继续上次的游戏) · [分场景看截图](GALLERY.md) · [返回项目首页](../README.md)

第一次玩，建议先跟阿鸿出门，再去[渔港帮阿海找鹅](#去渔港找阿海)。这是课堂演示选的路线。想顺着开场对白走，也可以先去[骑楼街找阿豪](#去骑楼街找阿豪)。

## 阿鸿什么时候开始跟着我走？

点「出门去」，阿鸿会用潮州话问你「食未」，也就是「吃了没」。电脑上按 <kbd>E</kbd> 读完开场对白。手机上建议横屏，点「继续」读到最后一句，再点「去找阿豪」或「好」。

左上角出现 **把英歌队员喊齐（1/6）**，说明阿鸿已经入队。往前走几步，再拐个弯，看看他怎么跟上来。[看跟队截图](GALLERY.md#跟阿鸿出门)

<p align="center">
  <a href="media/game/greeting.jpg"><img src="media/game/greeting.jpg" width="49%" alt="阿鸿在阿嬷家门口打招呼，对话框列出「食未」和潮语读音"></a>
  <a href="media/game/first-steps.jpg"><img src="media/game/first-steps.jpg" width="49%" alt="对话结束后阿鸿入队，左上角显示队伍进度和下一位队员的距离"></a>
</p>

如果先看到「缘起」，点一次「出门去」合上序章，再点标题画面里的「出门去」。和阿鸿说完话后，才能打开地图「星球全览」。

## 去渔港找阿海

按 <kbd>M</kbd> 或点地球图标，切到「人物」。如果只看到地图，先展开「地点列表」。往下翻到「阿海」，在他名字右边点「去」。

1. **问问阿海。** 走到他身边，按 <kbd>E</kbd> 或点右下角的「互动」。原来，他家的狮头鹅「大头」跑丢了。等左上角出现「去江边蕉林找狮头鹅」，再跟着箭头走。
2. **听声找鹅。** 进了蕉林，顺着「嘎——嘎——」的声音往里找。看见「抱起来」就按 <kbd>E</kbd> 或点「互动」。这时左上角会改成「把大头抱回给阿海」，箭头也会转向渔港。
3. **把大头送回去。** 回到阿海身边，等提示变成「还给他」，再按 <kbd>E</kbd> 或点「互动」。听完阿海道谢，看看左下角，队伍里已经有了「鸿」和「海」。

<p align="center">
  <a href="media/game/search.jpg"><img src="media/game/search.jpg" width="49%" alt="阿海说完话，左上角提示去江边蕉林找狮头鹅"></a>
  <a href="media/game/reunion.jpg"><img src="media/game/reunion.jpg" width="49%" alt="送回大头后队伍进度变成 2/6，左下角出现鸿、海两个标记"></a>
</p>

[看找鹅全过程的截图](GALLERY.md#帮阿海找鹅) · [看代码里导航为什么会转向](../python-game/CODE_GUIDE.md)

## 去骑楼街找阿豪

按 <kbd>M</kbd> 或点地球图标打开「星球全览」。展开「地点列表」，切到「人物」。找到名字下方写着「骑楼街」的阿豪，点右边的「去」。

也可以自己走过去。左上角显示「阿豪」时，跟着箭头找挂红灯笼的窗户。途中要是离别的队员更近，箭头可能会转向他们。

![星球全览的「人物」列表，左侧阿豪这一行最右边有一个绿色的「去」按钮。](media/play-people.jpg)

到窗下，等身旁出现「阿豪 · 喊人」，按 <kbd>E</kbd> 或点右下角的「互动」。要是显示了别人的名字，挪几步再试。听见阿嬷一声「嘘」，你就找对地方了。接下来，去楼下粿条店问问阿叔。

![手机横屏画面。角色头顶提示「阿豪 喊人」，最右下角是「互动」，旁边的「喊」只用于自由喊话。](media/play-interact.jpg)

## 常用操作

手机右下角有两个红按钮。做任务时点「互动」。旁边的「喊」和电脑上的空格键一样，可以随时喊一声。

| 想做什么 | 电脑 | 手机 |
| --- | --- | --- |
| 走动 | WASD 或方向键，按住 Shift 跑 | 拖左下摇杆 |
| 转动视角 | 拖动鼠标 | 在右侧滑动 |
| 对话、拿东西、喊队员 | E | 点「互动」，对话里点「继续」或「好」 |
| 看星球全览 | M | 点地球图标 |
| 看队员和收藏 | J | 点书本图标 |
| 查看操作帮助 | H | 点问号图标 |

## 队员线索

除了开场就跟你出门的阿鸿，还有五名队员。阿豪、阿炎和阿海可以任选一位先去找。阿娟和阿蕊的任务有人数要求。卡在哪一步，就点开对应的名字看提示。

<details>
<summary>阿豪 · 阿嬷不让他下来怎么办？</summary>

找楼下粿条店的阿叔说话。拿起晒衫竹，回到阿豪窗下，等提示变成「敲敲窗」再互动。

<p align="center">
  <a href="media/game/knock.jpg"><img src="media/game/knock.jpg" width="49%" alt="拿起晒衫竹后，手机画面下方出现「阿豪家窗口 · 敲敲窗」"></a>
  <a href="media/game/answer.jpg"><img src="media/game/answer.jpg" width="49%" alt="晒衫竹伸向二楼，阿豪从窗口探出头来"></a>
</p>

</details>

<details>
<summary>阿炎 · 捶牛肉丸怎么得分？</summary>

等白线移进色块，按 <kbd>E</kbd> 或点屏幕。第一次捶中，阿炎会让你重来，这一下不算分。接下来，抢在他前面拿到两分就赢了。

<p align="center">
  <a href="media/game/meatballs.jpg"><img src="media/game/meatballs.jpg" width="100%" alt="牛肉丸店里，进度条上的白线和色块提示落槌时机"></a>
</p>

</details>

<details>
<summary>阿海 · 怎样找回狮头鹅「大头」？</summary>

先去渔港和阿海说话，再去江边的蕉林。手里还拿着晒衫竹的话，先用它敲窗，或者放回原处。等「抱起来」出现后，按 <kbd>E</kbd> 或点「互动」，再把大头送回渔港。[查看详细步骤](#去渔港找阿海)

<p align="center">
  <a href="media/game/grove.jpg"><img src="media/game/grove.jpg" width="49%" alt="在蕉林里靠近狮头鹅，画面出现「抱起来」"></a>
  <a href="media/game/carry.jpg"><img src="media/game/carry.jpg" width="49%" alt="抱起大头后，左上角目标换成「把大头抱回给阿海」"></a>
</p>

</details>

<details>
<summary>阿娟 · 祠堂里为什么不能练对槌？</summary>

队伍里至少要有两名队员。和阿娟说过话后，站进粉笔圈，听准鼓点，等圆点移到中间再打槌。

<p align="center">
  <a href="media/game/drum.jpg"><img src="media/game/drum.jpg" width="100%" alt="祠堂前练对槌，画面下方的圆点依次移向中间的圆圈"></a>
</p>

</details>

<details>
<summary>阿蕊 · 怎样够到榕树上的红绒球？</summary>

带上至少三名队员去老爷宫找阿蕊。听她说完，走到榕树下，看到「叠罗汉」就能一起取下红绒球。

<p align="center">
  <a href="media/game/tree.jpg"><img src="media/game/tree.jpg" width="100%" alt="榕树下队员叠罗汉，画面提示已经够到红绒球"></a>
</p>

</details>

看到 **6/6** 后，去祠堂门口画脸、合影，再跟着灯笼参加巡游。[查看巡游路线与结局（含剧透）](GALLERY.md#祠堂合影与五站巡游)

## 继续上次的游戏

请用上次的设备和浏览器打开游戏。上次在微信里玩，就从微信里打开。标题页显示已有进度时，点「接着玩」。

- **想回到上次的位置**，先用[继续游戏入口](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&lang=zh)。游戏会尝试恢复保存的位置。
- **想从村口重新出发**，用[首页试玩入口](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh)或扫首页二维码，已有队伍和任务进度会保留。
- **看不到存档**，先确认上次是从哪里打开的游戏。Vercel 在线试玩、[GitHub Pages 网页版](https://chnoorlee.github.io/chaoshan-little-planet/?lang=zh)、本机 Python 版和本机网页版各有各的存档。

<p align="center">
  <a href="media/game/journal.jpg"><img src="media/game/journal.jpg" width="49%" alt="潮汕收藏夹的手帖页列出六名队员的地点和入队情况"></a>
  <a href="media/game/resume.jpg"><img src="media/game/resume.jpg" width="49%" alt="有存档时标题页显示已有进度和「接着玩」按钮"></a>
</p>

## 加载问题

**对白读完了，为什么还停在「正在进入村庄」？** 手机上读开场对白时，游戏还在后台下载村庄素材。如果出现「加载较慢，点此重试」，等网络恢复后点一下。仍然进不去，可以用支持 WebGL 的系统浏览器打开[兼容版](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh)。换浏览器后可能看不到原来的存档。

**想试 Python 版？** [在线 Python 版](https://chaoshan-play.vercel.app/?engine=python&lang=zh)还要加载 Pyodide 运行环境。首页和二维码使用 JavaScript 兼容版。桌面版的启动和资源问题见[常见问题](../python-game/README.md#常见问题)。
