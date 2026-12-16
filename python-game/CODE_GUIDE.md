# 从阿鸿入队开始读 Python

先在游戏里做三件事。按 **E** 和阿鸿说完话，按 **W** 往前走，再按 **A** 拐弯。接下来看看程序分别记住了谁、算出了什么、改了谁的位置。

在 Cursor 或 VS Code 里按 `Ctrl+P`，输入表里的文件名和行号。看到 `def` 就到了函数开头。先读 `#` 后面的中文注释，再看括号里传进了什么，最后找 `return` 或者被改动的变量。想追到下一个函数，可以按 `Ctrl+F` 搜索它的名字。

| 画面里的事 | 直接跳到 | 先关注什么 |
| --- | --- | --- |
| 阿鸿加入队伍 | [progress.py:137](progress.py#L137) | `recruit` 返回成功与否，`_add` 负责更新名单 |
| 按 W，人物向前走 | [motion.py:218](motion.py#L218) | `move` 读取方向，`advance` 推进时间，`sync` 更新画面上的角色 |
| 转弯时阿鸿跟了过来 | [field.py:98](field.py#L98) | `follow` 先找目标点，再让队员靠近它 |
| 接到任务去找鹅 | [story.py:179](story.py#L179) | `plan` 返回任务字典，里面的 `objective` 决定箭头指向哪里 |
| 敲击英歌鼓点 | [festival.py:74](festival.py#L74) | `tap` 找最近的一拍，`judge` 记录这一拍有没有敲中 |
| 关掉再打开，队伍还在 | [progress.py:63](progress.py#L63) | `read_journal` 检查存档，筛掉不认识的角色，保留入队顺序 |

## 1. 阿鸿已经入队，再招募他一次会怎样？

先看 [recruit](progress.py#L137)，再看它调用的 [_add](progress.py#L105)。把 `self` 理解为「当前这份进度」。`self.state` 是一本用字典做的手帖，`"recruited"` 是其中一页的名字，这页上写着已经入队的角色列表。

在本目录的终端输入 `python`，按回车。把下面的代码粘贴到出现 `>>>` 的窗口里试试。这只会在内存中建一份练习进度，不会碰到游戏存档。

```python
from progress import Progress
from story import plan

p = Progress()
print(p.recruit("ahong"))
print(p.recruit("ahong"))
print(p.state["recruited"])
```

依次看到 `True`、`False`、`['ahong']`。第一次，列表里还没有阿鸿，程序执行 `append` 把他加进去。第二次，`if value in values` 成立，程序提前返回，根本走不到 `append`。这也告诉浏览器，这次不用为招募重写存档。

## 2. 鹅抱起来之后，箭头为什么转向了阿海？

接着用刚才的 `p`。先记下「开场结束」和「跟阿海谈过」。在交互窗口逐行输入时，两个 `p.flag(...)` 会各显示一次 `True`，表示新事件已经记下了。在这个例子里，只改变手里拿的东西，看看导航怎么变。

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

看 [objective](story.py#L71) 里几个 `if` 的顺序。抱起鹅后，`ahai.asked` 这条记录还在。程序先检查手里有没有鹅，一旦命中就 `return`，后面的找鹅条件便不会再执行。最后一个参数 `False` 表示还没听到妈妈喊你回家。

## 3. 为什么同时按 W 和 D 不会走得更快？

读 [move](motion.py#L218) 时，先看 `amount` 和 `direction`。一个管用多大力，一个管往哪儿走。如果只按 W，输入可以写成 `(0, 1)`，长度是 1。同时按 W 和 D，输入变成 `(1, 1)`，长度约为 1.41。代码用 `min(1, ...)` 把输入强度限制在 1 以内，再用 `normalize()` 把斜向的方向向量长度也调到 1。这样同时按两个键只会改变方向。

接着看 [advance](motion.py#L165)。`dt` 表示这帧过去了多少秒。物理计算每次只推进 1/60 秒。如果从零开始攒了 1/30 秒，就可以连续算两步。最后 [sync](motion.py#L178) 把算出的结果用在屏幕上的人物模型上。

## 4. 阿鸿怎么知道在哪儿转弯？

把地上的轨迹想成一串脚印。每个脚印除了位置，还记着主角走到这里时一共走了多远。

1. [record](field.py#L69) 检查主角离上个脚印有多远。达到 0.1 个单位才记下一个点。
2. [sample](field.py#L75) 沿原路从最新记录点往回量。阿鸿排第一，往回量 1 个单位。第二名往回量 1.82 个单位。
3. [follow](field.py#L98) 算出队员这一步能走多远，再更新位置。**目标点和队员当前站的位置可以不同。**

举个能手算的例子。向右走 2，再向上走 2，累计路程就是 4。阿鸿的目标在累计路程 3 的地方，所以他应该沿第二段退回 1，落在 `(2, 1, 1)`。这里第三个坐标一直是 1，方便只看前两个坐标。

```text
                (2, 2, 1) 主角，累计 4
                    │
                (2, 1, 1) 阿鸿的目标，累计 3
                    │
(0, 0, 1) ───── (2, 0, 1) 拐角，累计 2
```

这就是 [转弯测试](test_replay.py#L25) 使用的路线。实际轨迹可能有很多点，`sample` 利用累计路程从小到大的顺序做二分查找，直到找到夹住目标的两个点。3 正好在 2 和 4 的中间，所以插值权重是 0.5。

## 三种容易混淆的结果

| 函数 | 调用后去哪里看结果 |
| --- | --- |
| `p.recruit("ahong")` | 返回布尔值。还可以查看 `p.state["recruited"]` 里的名单。 |
| `plan(...)` | 返回一个字典。取 `["phase"]` 看剧情阶段，取 `["objective"]` 看任务目标。 |
| `sample(team, back, position, normal)` | 返回 `None`。它把算好的坐标和方向写进传入的 `position` 和 `normal` 对象。 |

## 老师问到系统架构时

电脑上的 [game.py](game.py) 先用 [resources.py](resources.py) 检查游戏文件，再启动本机服务。浏览器用 [boot.js](boot.js) 启动 Pyodide，让五个 Python 玩法模块在浏览器里运行。按住 W 时，JavaScript 把方向交给 Python，Python 更新角色的位置和朝向，Three.js 把人物画在新的位置。每走一步都能在窗口里算完，无须把每帧坐标传回本机服务。

文件名以 `_patch.py` 结尾的文件负责把场景里的方法接到 Python。里面三引号包起来的那段是要交给浏览器的 JavaScript。想看跟队算法，直接读 [field.py](field.py#L75) 就行。

## 自己验证

在上面的 Python 窗口输入 `exit()` 回到终端，再在本目录运行以下命令。

```text
python -m unittest -v test_replay.ReplayTests.test_corner_has_an_independent_expected_target
python replay.py
python -m unittest discover
```

第一行只检查上面的拐角。第二行让两种查找方法在同一条路上各找 540 次目标。默认样本中，顺序查找读了 9,449 次累计路程，二分查找读了 3,838 次，目标坐标最大差值为 0。这说明这条路上查找所需的读取次数减少了，帧率还得另测。第三行运行当前目录的全部测试。
