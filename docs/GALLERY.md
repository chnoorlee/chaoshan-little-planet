# 《潮汕小星球》游戏截图

[在线试玩](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh) · [游玩指南](PLAY.md) · [项目首页](../README.md#游戏截图)

[跟阿鸿出门](#跟阿鸿出门) · [去找阿豪](#骑楼街找阿豪) · [帮阿海找鹅](#帮阿海找鹅)<br>
[分茶与对槌](#动手试试) · [收藏与换装](#沿街收藏) · [五站巡游（剧透）](#祠堂合影与五站巡游)

<p align="center">
  <a href="media/game/qilou-day.jpg"><img src="media/game/qilou-day.jpg" width="49%" alt="白天的骑楼街，队员从红灯笼和布摊之间走过"></a>
  <a href="media/game/qilou-night.jpg"><img src="media/game/qilou-night.jpg" width="49%" alt="入夜后的骑楼街，沿街的窗户和灯笼都亮了"></a>
</p>

白天，伙伴们从骑楼下的布摊前穿过。入了夜，沿街的灯笼一盏盏亮了起来。

点图片可以放大，点小标题可以收起或展开整组截图。想照着课堂演示走，先看[阿鸿入队](#跟阿鸿出门)，再看[阿海找鹅](#帮阿海找鹅)。想自己解谜，看到第一组就可以先去玩了。最后一组有结局剧透，默认收起。

## 跟阿鸿出门

<details open>
<summary>01　听阿鸿问一句「食未」</summary>

「食未」就是「吃了没」。对话框里还标着潮州话的读音。和阿鸿说完话，左上角的队伍人数就变成了 **1/6**。往前走几步，阿鸿也跟了上来。

<p align="center">
  <a href="media/game/greeting.jpg"><img src="media/game/greeting.jpg" width="49%" alt="阿鸿在阿嬷家门口打招呼，对话框列出「食未」和潮语读音"></a>
  <a href="media/game/first-steps.jpg"><img src="media/game/first-steps.jpg" width="49%" alt="对话结束后阿鸿入队，左上角显示队伍进度和下一位队员的距离"></a>
</p>

**过了浮桥，再拐个弯。** 走上窄窄的浮桥，伙伴们排成一列。你转过街角时，队尾的人还在上一条街上。等走到你拐弯的地方，他们才跟着转过来。

<p align="center">
  <a href="media/game/bridge.jpg"><img src="media/game/bridge.jpg" width="49%" alt="队员排成一列跟在主角身后，一起走过浮桥"></a>
  <a href="media/game/corner.jpg"><img src="media/game/corner.jpg" width="49%" alt="白墙红门前，阿鸿等四人沿主角转弯的路线跟上"></a>
</p>

[跟随算法](../python-game/field.py#L98-L112)会按入队顺序给每个人留出不同的距离，再沿你走过的路线往回找，算出各自该走到哪儿。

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

阿豪的阿嬷一探头，先冲你「嘘」了一声。等她说完，左上角的任务就变成「悄悄叫阿豪出来」。先去楼下粿条店问问阿叔，再看看旁边的晒衫竹能不能用来敲窗。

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

**阿海怎么不肯走？** 原来，他家的狮头鹅跑丢了。等他说完，左上角的箭头就指向了江边的蕉林。

<p align="center">
  <a href="media/game/harbor.jpg"><img src="media/game/harbor.jpg" width="49%" alt="渔港边的阿海说「……别喊啦，我在这儿。」"></a>
  <a href="media/game/search.jpg"><img src="media/game/search.jpg" width="49%" alt="对话结束，目标变成去江边蕉林找狮头鹅"></a>
</p>

**循着「嘎——嘎——」找过去。** 看到「抱起来」再按 **E**。抱住大头的那一刻，任务从「去江边蕉林找狮头鹅」变成「把大头抱回给阿海」。

<p align="center">
  <a href="media/game/grove.jpg"><img src="media/game/grove.jpg" width="49%" alt="在蕉林里靠近狮头鹅，画面出现「抱起来」"></a>
  <a href="media/game/carry.jpg"><img src="media/game/carry.jpg" width="49%" alt="抱起大头后，左上角目标换成「把大头抱回给阿海」"></a>
</p>

**回到渔港。** 走到阿海身边，选「还给他」。等他道完谢，左下角就多了一个「海」字。这组截图里，阿鸿跟你出门后，你先去了渔港，所以队伍里只有阿鸿和阿海。

<p align="center">
  <a href="media/game/return.jpg"><img src="media/game/return.jpg" width="49%" alt="渔港边，阿海见到狮头鹅后喊「大头！你吓死我了！」"></a>
  <a href="media/game/reunion.jpg"><img src="media/game/reunion.jpg" width="49%" alt="对话结束后阿海入队，左下方出现「鸿」「海」两个队员标记"></a>
</p>

为什么刚抱起鹅，箭头就掉头了？[游戏先检查手里拿着什么](../python-game/story.py#L71-L86)。阿海托你找鹅的记录还在，可一旦你抱起了大头，导航就会优先带你回去找阿海。

</details>

## 动手试试

<details open>
<summary>04　倒工夫茶、捶牛肉丸、练对槌和叠罗汉</summary>

**阿嬷家的茶要分得匀，阿炎家的牛肉丸要捶得准。** 倒茶时看壶嘴，先在三只杯子之间轮流倒九次，再把最后三滴浓茶分给三只杯子。到了牛肉丸店就要盯住白线，等它进入色块再按 **E**。

<p align="center">
  <a href="media/game/tea.jpg"><img src="media/game/tea.jpg" width="49%" alt="阿嬷家门口的工夫茶小游戏，壶嘴在三只杯子上方移动"></a>
  <a href="media/game/meatballs.jpg"><img src="media/game/meatballs.jpg" width="49%" alt="牛肉丸店里，进度条上的白线和色块提示落槌时机"></a>
</p>

**多叫上几个伙伴，才能练对槌、叠罗汉。** 有两名队员跟着你，就能去祠堂找阿娟，站进粉笔圈，跟着鼓点练对槌。凑够三名队员，再去老爷宫和阿蕊一起叠罗汉，够到榕树上的红绒球。

<p align="center">
  <a href="media/game/drum.jpg"><img src="media/game/drum.jpg" width="49%" alt="祠堂前练对槌，画面下方的圆点依次移向中间的圆圈"></a>
  <a href="media/game/tree.jpg"><img src="media/game/tree.jpg" width="49%" alt="榕树下队员叠罗汉，画面提示已经够到红绒球"></a>
</p>

同样是按 **E**，游戏怎么判断你做得好不好？[分茶](../python-game/festival.py#L139-L173)看三杯茶的水位差，[捶牛肉丸](../python-game/festival.py#L9-L26)看白线有没有落在色块里，[对槌](../python-game/festival.py#L64-L88)看你比鼓点早了或晚了多久。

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

**人齐了，拍张合影。** 回祠堂门口找阿公画脸。六名队员，加上把大伙儿喊来的你，合影里正好七个人。

<p align="center">
  <a href="media/game/hall.jpg"><img src="media/game/hall.jpg" width="49%" alt="六人到齐后，祠堂门口出现「画脸 · 合影」"></a>
  <a href="media/game/portrait.jpg"><img src="media/game/portrait.jpg" width="49%" alt="玩家和六名少年画好脸谱，在祠堂前举起双手合影"></a>
</p>

**锣鼓响了，跟着灯笼走。** 从老爷宫出发，经过牌坊、骑楼街和浮桥头，最后回到祠堂。下图刚走到第四站，前三站已经打完，所以进度是 **3/5**。等圆点进到中间的圈里，按 **E** 落槌。

<p align="center">
  <a href="media/game/parade.jpg"><img src="media/game/parade.jpg" width="100%" alt="傍晚的浮桥头，英歌队员跟着鼓点打槌，巡游已完成三站"></a>
</p>

**在侨批末尾留句话。** 第二天一早，阿鸿坐上了出门的车。读完写给阿鸿的信，你还可以在信末给家里人添上一句话。合上信，回到亮着灯的阿嬷家门前，沿着来时的路再走走。

<p align="center">
  <a href="media/game/letter.jpg"><img src="media/game/letter.jpg" width="49%" alt="结尾的侨批铺开，右侧可选收信人并在批尾添一句话"></a>
  <a href="media/game/home-night.jpg"><img src="media/game/home-night.jpg" width="49%" alt="巡游结束后，阿嬷家门前的灯还亮着"></a>
</p>

[巡游进度](../python-game/story.py#L24-L45)按路线从头数到第一处未完成的站点。五站都打完，剧情才会进入告别。[最后那封信](../python-game/story.py#L223-L237)还会按伙伴入队的先后顺序，写下你们一路上的经历。

</details>

<sub>截图取自 Python 试玩版，展示了几条不同的路线。手机横屏画面用 Edge 模拟，部分场景通过测试存档和场景定位进入。</sub>

[查看队员线索](PLAY.md#队员线索) · [回到项目首页](../README.md)
