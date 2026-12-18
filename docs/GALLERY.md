# 潮汕小星球 · 游戏截图

[在线试玩](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh) · [游玩指南](PLAY.md) · [项目首页](../README.md#游戏截图)

[跟阿鸿出门](#跟阿鸿出门) · [去找阿豪](#骑楼街找阿豪) · [帮阿海找鹅](#帮阿海找鹅)<br>
[分茶与对槌](#动手试试) · [收藏与换装](#沿街收藏) · [五站巡游（剧透）](#祠堂合影与五站巡游)

<p align="center">
  <a href="media/game/qilou-day.jpg"><img src="media/game/qilou-day.jpg" width="49%" alt="白天的骑楼街，队员从红灯笼和布摊之间走过"></a>
  <a href="media/game/qilou-night.jpg"><img src="media/game/qilou-night.jpg" width="49%" alt="入夜后的骑楼街，沿街的窗户和灯笼都亮了"></a>
</p>

同一条骑楼街，白天跟着伙伴穿过布摊，夜里再走一遍，沿街的灯笼已经亮了。

点图看大图，点每组的小标题收起或展开。想自己解谜，可以先看第一组。最后一组含结局，默认收起。

## 跟阿鸿出门

<details open>
<summary>01　听潮语，看伙伴跟着拐弯</summary>

阿鸿开口就问「食未」，意思是「吃了没」。对话框里还标了潮语读音。读完开场对话，看看左上角的队伍人数，再试着带他走几步。

<p align="center">
  <a href="media/game/greeting.jpg"><img src="media/game/greeting.jpg" width="49%" alt="阿鸿在阿嬷家门口打招呼，对话框列出「食未」和潮语读音"></a>
  <a href="media/game/first-steps.jpg"><img src="media/game/first-steps.jpg" width="49%" alt="对话结束后阿鸿入队，左上角显示队伍进度和下一位队员的距离"></a>
</p>

**走过浮桥，再拐个弯。** 在窄路上，伙伴们排成一列。走到街角时，队尾还在上一段路上，等走到你刚才转弯的地方才跟着转向。

<p align="center">
  <a href="media/game/bridge.jpg"><img src="media/game/bridge.jpg" width="49%" alt="队员排成一列跟在主角身后，一起走过浮桥"></a>
  <a href="media/game/corner.jpg"><img src="media/game/corner.jpg" width="49%" alt="白墙红门前，阿鸿等四人沿主角转弯的路线跟上"></a>
</p>

[跟队代码](../python-game/field.py#L98-L112)按入队顺序给每个人分配不同的跟随距离，再沿玩家走过的路线往回找目标点。

</details>

## 骑楼街找阿豪

<details open>
<summary>02　地图导航与手机操作</summary>

按 **M** 打开星球全览。「地点」可以看整个街区，「人物」能直接找人。在阿豪那一行点「去」，就能到他家楼下。

<p align="center">
  <a href="media/game/map.jpg"><img src="media/game/map.jpg" width="49%" alt="星球全览里左侧列出地点，球面标出街区和玩家的位置"></a>
  <a href="media/game/people.jpg"><img src="media/game/people.jpg" width="49%" alt="切到人物页，列表显示阿豪所在的骑楼街和「去」按钮"></a>
</p>

**手机上有两个红按钮，该点哪个？** 左手拖摇杆走到窗口附近，等身旁出现「阿豪 · 喊人」，再点右下角的「互动」。旁边的「喊」可以随时喊一声。

<p align="center">
  <a href="media/game/touch.jpg"><img src="media/game/touch.jpg" width="49%" alt="横屏触控界面，左下是摇杆，右下是「喊」和「互动」"></a>
  <a href="media/game/window.jpg"><img src="media/game/window.jpg" width="49%" alt="到了骑楼街，角色身前出现「阿豪 · 喊人」"></a>
</p>

阿豪的阿嬷探出头来喊「嘘」。读完她的两段话，左上角的任务变成「悄悄叫阿豪出来」。留意楼下的粿条店和旁边的晒衫竹，试试能不能轻轻敲窗。

<p align="center">
  <a href="media/game/hush.jpg"><img src="media/game/hush.jpg" width="49%" alt="镜头移到二楼，阿豪的阿嬷从栏杆后探身喊「嘘」"></a>
  <a href="media/game/pole.jpg"><img src="media/game/pole.jpg" width="49%" alt="窗下的粿条店旁出现「晒衫竹 · 拿起来」提示"></a>
</p>

拿起晒衫竹，回到窗下。等「喊人」换成「敲敲窗」，再点一次「互动」。这回探头出来的终于是阿豪了。

<p align="center">
  <a href="media/game/knock.jpg"><img src="media/game/knock.jpg" width="49%" alt="拿起晒衫竹后，手机画面下方出现「阿豪家窗口 · 敲敲窗」"></a>
  <a href="media/game/answer.jpg"><img src="media/game/answer.jpg" width="49%" alt="晒衫竹伸向二楼，阿豪从窗口探出头来"></a>
</p>

</details>

## 帮阿海找鹅

<details open>
<summary>03　循声找到「大头」再送回渔港</summary>

**在渔港接下委托。** 阿海没心思出门，他的狮头鹅不见了。聊完再看左上角，箭头已经指向江边的蕉林。

<p align="center">
  <a href="media/game/harbor.jpg"><img src="media/game/harbor.jpg" width="49%" alt="渔港边的阿海说「……别喊啦，我在这儿。」"></a>
  <a href="media/game/search.jpg"><img src="media/game/search.jpg" width="49%" alt="对话结束，目标变成去江边蕉林找狮头鹅"></a>
</p>

**循着「嘎——嘎——」找过去。** 看到「抱起来」再按 **E**。抱住大头的那一刻，任务从「去江边蕉林找狮头鹅」变成「把大头抱回给阿海」。

<p align="center">
  <a href="media/game/grove.jpg"><img src="media/game/grove.jpg" width="49%" alt="在蕉林里靠近狮头鹅，画面出现「抱起来」"></a>
  <a href="media/game/carry.jpg"><img src="media/game/carry.jpg" width="49%" alt="抱起大头后，左上角目标换成「把大头抱回给阿海」"></a>
</p>

**回到渔港。** 靠近阿海，选「还给他」。等他说完话，左下角就多了一个「海」字。这里先找了阿海，所以跟在身后的是阿鸿和阿海。

<p align="center">
  <a href="media/game/return.jpg"><img src="media/game/return.jpg" width="49%" alt="渔港边，阿海见到狮头鹅后喊「大头！你吓死我了！」"></a>
  <a href="media/game/reunion.jpg"><img src="media/game/reunion.jpg" width="49%" alt="对话结束后阿海入队，左下方出现「鸿」「海」两个队员标记"></a>
</p>

[任务代码](../python-game/story.py#L71-L86)先检查手里抱着什么。抱起鹅以后，接任务的标记仍然存在，但此时导航会优先指向阿海，避免玩家在蕉林里兜圈。

</details>

## 动手试试

<details open>
<summary>04　倒工夫茶、捶牛肉丸、练对槌和叠罗汉</summary>

**阿嬷家的茶要分得匀，阿炎家的牛肉丸要捶得准。** 倒茶时看壶嘴，先在三只杯子之间轮流倒九次，再把最后三滴浓茶分给三只杯子。到了牛肉丸店就要盯住白线，等它进入色块再按 **E**。

<p align="center">
  <a href="media/game/tea.jpg"><img src="media/game/tea.jpg" width="49%" alt="阿嬷家门口的工夫茶小游戏，壶嘴在三只杯子上方移动"></a>
  <a href="media/game/meatballs.jpg"><img src="media/game/meatballs.jpg" width="49%" alt="牛肉丸店里，进度条上的白线和色块提示落槌时机"></a>
</p>

**人多了才能一起做的事。** 带上两名队员就能到祠堂找阿娟，在粉笔圈里跟着鼓点练对槌。凑够三名再去老爷宫，帮阿蕊叠罗汉，取回榕树上的红绒球。

<p align="center">
  <a href="media/game/drum.jpg"><img src="media/game/drum.jpg" width="49%" alt="祠堂前练对槌，画面下方的圆点依次移向中间的圆圈"></a>
  <a href="media/game/tree.jpg"><img src="media/game/tree.jpg" width="49%" alt="榕树下队员叠罗汉，画面提示已经够到红绒球"></a>
</p>

同样按 **E**，游戏怎么判断你做得好不好？[分茶](../python-game/festival.py#L139-L173)比较三杯的水位差，[捶牛肉丸](../python-game/festival.py#L9-L26)检查白线的位置，[对槌](../python-game/festival.py#L64-L88)计算按键时间离最近一拍有多远。

</details>

## 沿街收藏

<details open>
<summary>05　红头船、换装、拍照和存档</summary>

在水边遇到一团金光，靠近按 **E** 捡起来。再按 **J** 打开收藏夹，切到「物件」，就能翻到刚解锁的红头船模型，读到从前人们坐这种船下南洋的故事。

<p align="center">
  <a href="media/game/find.jpg"><img src="media/game/find.jpg" width="49%" alt="水边的红头船旁有一团金光，走近出现「捡起来」"></a>
  <a href="media/game/model.jpg"><img src="media/game/model.jpg" width="49%" alt="收藏夹的物件页解锁红头船模型，展示插画和下南洋的往事"></a>
</p>

点右上角的衣服图标，换个发型，挑一件喜欢的上衣。再点相机，眼前的场景就成了一张可以保存的明信片。

<p align="center">
  <a href="media/game/wardrobe.jpg"><img src="media/game/wardrobe.jpg" width="49%" alt="衣柜里可以预览发型和衣服，身后是阿嬷家的院子"></a>
  <a href="media/game/postcard.jpg"><img src="media/game/postcard.jpg" width="49%" alt="相机生成一张带白边的竖版明信片，下方可保存照片或接着玩"></a>
</p>

**下次从哪里继续？** 「手帖」记着谁已经来了、谁还没叫。用原来的设备和浏览器回到同一个站点，点「接着玩」。想恢复上次的位置，先看[读档说明](PLAY.md#继续上次的游戏)。

<p align="center">
  <a href="media/game/journal.jpg"><img src="media/game/journal.jpg" width="49%" alt="潮汕收藏夹的手帖页列出六名队员的地点和入队情况"></a>
  <a href="media/game/resume.jpg"><img src="media/game/resume.jpg" width="49%" alt="有存档时标题页显示已有进度和「接着玩」按钮"></a>
</p>

</details>

## 祠堂合影与五站巡游

<details>
<summary>06　含结局剧透</summary>

**六名队员都到了。** 回祠堂门口找阿公画脸。合影里一共七个人，站在队伍里的是你和一路喊来的六位伙伴。

<p align="center">
  <a href="media/game/hall.jpg"><img src="media/game/hall.jpg" width="49%" alt="六人到齐后，祠堂门口出现「画脸 · 合影」"></a>
  <a href="media/game/portrait.jpg"><img src="media/game/portrait.jpg" width="49%" alt="玩家和六名少年画好脸谱，在祠堂前举起双手合影"></a>
</p>

**锣鼓响了，跟着灯笼走。** 从老爷宫出发，经过牌坊、骑楼街和浮桥头，最后回到祠堂。下图刚走到第四站，前三站已经打完，所以进度是 **3/5**。等圆点进到中间的圈里，按 **E** 落槌。

<p align="center">
  <a href="media/game/parade.jpg"><img src="media/game/parade.jpg" width="100%" alt="傍晚的浮桥头，英歌队员跟着鼓点打槌，巡游已完成三站"></a>
</p>

**留一句话给家里。** 故事写到第二天阿鸿出门时，你可以在侨批末尾添上一句话。合上信，还能回到亮着灯的阿嬷家门前，沿着来时的路再走走。

<p align="center">
  <a href="media/game/letter.jpg"><img src="media/game/letter.jpg" width="49%" alt="结尾的侨批铺开，右侧可选收信人并在批尾添一句话"></a>
  <a href="media/game/home-night.jpg"><img src="media/game/home-night.jpg" width="49%" alt="巡游结束后，阿嬷家门前的灯还亮着"></a>
</p>

[巡游进度](../python-game/story.py#L24-L45)按路线从头数到第一处未完成的站点。五站都打完，剧情才会进入告别。[最后那封信](../python-game/story.py#L223-L237)还会按伙伴入队的先后顺序，写下你们一路上的经历。

</details>

<sub>截图来自 Python 试玩版。横屏触控画面由 Edge 模拟，部分场景通过测试存档和场景定位进入。各组展示不同的游玩路线。</sub>

[查看队员线索](PLAY.md#队员线索) · [回到项目首页](../README.md)
