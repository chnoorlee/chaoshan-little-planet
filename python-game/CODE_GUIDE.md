# 从阿鸿入队开始读 Python

先在游戏里跟阿鸿说完话，再带他去渔港找阿海。试着留意两个细节。开场结束，左上角的队伍人数变成 **1/6**。在蕉林抱起狮头鹅「大头」，导航箭头立刻转向渔港。下面就从这两处变化读起，再看角色怎么移动、队伍怎么拐弯。

[照着截图走一遍](../docs/PLAY.md#去渔港找阿海) · [对照游戏架构图](../docs/architecture/README.md#fig-1) · [返回 Python 版说明](README.md)

在 Cursor 或 VS Code 里按 `Ctrl+P`，输入文件名和行号，例如 `progress.py:130`。`def` 表示函数定义。先读 `#` 后面的中文注释，再看函数接收了哪些参数，最后看它返回了什么，或者改动了哪些变量。想找下一个函数，按 `Ctrl+F` 搜索函数名即可。

| 游戏里发生了什么 | 源码位置 | 读代码时留意什么 |
| --- | --- | --- |
| 阿鸿加入队伍 | [progress.py:130](progress.py#L130) | `recruit` 返回成功与否，`_add` 负责更新名单 |
| 按 W，人物向前走 | [motion.py:192](motion.py#L192) | `move` 读取方向，`advance` 推进时间，`sync` 更新画面上的角色 |
| 转弯时阿鸿跟了过来 | [field.py:98](field.py#L98) | `follow` 先找目标点，再让队员靠近它 |
| 抱起大头，箭头转向渔港 | [story.py:179](story.py#L179) | `plan` 返回一个字典，里面的 `objective` 决定箭头指向哪里 |
| 听着鼓点打英歌 | [festival.py:74](festival.py#L74) | `tap` 找到最近的一拍，`judge` 记录这一拍有没有敲中 |
| 关掉再打开，队伍还在 | [progress.py:63](progress.py#L63) | `read_journal` 检查存档，筛掉不认识的角色，保留入队顺序 |

## 1. 阿鸿已经入队，再招募他一次会怎样？

先看 [`recruit`](progress.py#L130)，再看它调用的 [`_add`](progress.py#L105)。这里的 `self` 指当前的进度对象。`self.state` 是保存游戏进度的字典，其中 `self.state["recruited"]` 就是已入队的角色名单。

在 `python-game/` 目录打开终端，输入 `python` 并回车。等屏幕上出现 `>>>`，再粘贴下面的代码。这份练习用的进度只保存在内存里，不会改动游戏存档。

```python
from progress import Progress
from story import plan

p = Progress()
print(p.recruit("ahong"))
print(p.recruit("ahong"))
print(p.state["recruited"])
```

你会依次看到 `True`、`False` 和 `['ahong']`。第一次调用时，名单里还没有阿鸿，程序用 `append` 把他加进去。第二次调用时，`if value in values` 已经成立，函数直接返回 `False`。名单没变，浏览器也就[跳过了这次保存](progress_patch.py#L69-L78)。

## 2. 鹅抱起来之后，箭头为什么转向了阿海？

继续用刚才的 `p`。先记下两件事，一件是开场结束了，另一件是已经和阿海说过话。逐行输入时，两次 `p.flag(...)` 会各显示一次 `True`。接下来两次调用 `plan`，只改变手里拿的东西，看看导航会怎么变。

```python
p.flag("intro")
p.flag("ahai.asked")
team = p.state["recruited"]
flags = p.state["flags"]
before = plan(team, flags, len(team), None, False)
after = plan(team, flags, len(team), "goose", False)
print(before["objective"])
print(after["objective"])
```

| 手里有什么 | 打印的目标 | 玩家看到的提示 |
| --- | --- | --- |
| `None`，空手 | `{'key': 'goose', 'at': 'spot.goose'}` | 去江边蕉林找狮头鹅 |
| `"goose"`，抱着鹅 | `{'key': 'gooseBack', 'at': 'ahai'}` | 把大头抱回给阿海 |

答案藏在 [`objective`](story.py#L71) 里几个 `if` 的先后顺序中。抱起大头后，`ahai.asked` 这条记录还在。程序先检查手里有没有鹅。如果有，就直接 `return`，后面那条去蕉林找鹅的判断便不会执行。`plan` 的最后一个参数为 `False`，表示阿母还没喊你回家。

回到渔港，为什么还得等阿海说完话才算入队？[`gather_actions`](story.py#L103-L142) 先给出「还给他」这个选项。[场景代码](story_bridge.js#L42-L81)检查玩家和阿海的距离。你按下 **E** 后，`giveGoose()` 让阿海道谢。等这段对白结束，程序才清空手持物，调用 `recruit` 把阿海加进名单。这条路线走到这里，队伍人数就从 **1/6** 变成了 **2/6**。

看完这两个例子，在 Python 窗口输入 `exit()` 回到终端。

## 3. 为什么同时按 W 和 D 不会走得更快？

看 [`move`](motion.py#L192) 里的两个变量。`amount` 表示输入强度，`direction` 表示移动方向。只按 W，输入向量是 `(0, 1)`，长度为 1。同时按 W 和 D，向量变成 `(1, 1)`，长度约为 1.41。代码用 `min(1, ...)` 把输入强度限制在 1 以内，再用 `normalize()` 把方向向量的长度调到 1。这样斜着走就不会额外加速。

再看 [`advance`](motion.py#L142)。`dt` 表示两帧之间经过的秒数。每次物理计算推进 1/60 秒。如果从零开始累计了 1/30 秒，就能连续算两步。最后，[`sync`](motion.py#L153) 在前后两次计算结果之间插值，更新画面中的人物模型。

## 4. 阿鸿怎么知道在哪儿转弯？

把地上的轨迹想成一串脚印。每个脚印除了位置，还记着主角走到这里时一共走了多远。

1. [`record`](field.py#L69) 先记下第一个点。此后，主角离上一个记录点至少 0.1 个单位，才会留下新的脚印。
2. [`sample`](field.py#L75) 从最新的脚印沿原路往回量。阿鸿排在第一位，往回量 1 个单位。阿海排在第二位，往回量 1.82 个单位。
3. [`follow`](field.py#L98) 算出队员这一帧能走多远，再更新位置。所以阿鸿可能还在朝目标点走，离目标点有一小段距离。

用一段直角路线试算，第三个坐标始终取 1。主角先向右走 2 个单位，再向上走 2 个单位，累计路程就是 4。沿原路往回量 1 个单位，阿鸿的目标点对应的累计路程是 3，坐标为 `(2, 1, 1)`。

```text
                (2, 2, 1) 主角，累计 4
                    │
                (2, 1, 1) 阿鸿的目标，累计 3
                    │
(0, 0, 1) ───── (2, 0, 1) 拐角，累计 2
```

实际轨迹里可能有很多点。因为累计路程从小到大排列，`sample` 可以用二分查找定位目标两侧的点。在上面的例子里，3 正好在 2 和 4 的中间，所以插值权重为 0.5。

## 三种容易混淆的结果

| 函数 | 调用后去哪里看结果 |
| --- | --- |
| `p.recruit("ahong")` | 返回布尔值。还可以查看 `p.state["recruited"]` 里的名单。 |
| `plan(...)` | 返回一个字典。取 `["phase"]` 看剧情阶段，取 `["objective"]` 看任务目标。 |
| `sample(team, back, position, normal)` | 返回 `None`。它把算好的坐标和方向写进传入的 `position` 和 `normal` 对象。 |

## 游戏运行时，Python 在哪里执行？

电脑上的 [`game.py`](game.py) 先用 [`resources.py`](resources.py) 检查游戏文件，再启动本机服务。浏览器通过 [`boot.js`](boot.js) 启动 Pyodide，加载五个 Python 模块。按住 W 时，JavaScript 把移动方向交给 Python，Python 更新角色的位置和朝向，Three.js 画出新的一帧。整个过程都在浏览器里完成，无须把每帧的坐标传回本机服务。

`*_patch.py` 负责把原作场景里的方法接到 Python 函数上。这类文件里有些用三引号包起来的代码，实际是交给浏览器执行的 JavaScript。想直接看队员如何跟着你走，可以从 [`field.py`](field.py#L75) 读起。
