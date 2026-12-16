"""Rules of the three festival activities. The view owns the DOM and audio hooks.

Adapted from Maker Jackie's Game Jam build supplied with this project.
The functions take the live game object. No network round trip is needed.
"""
from math import ceil, cos, floor, pi

# 代码里沿用 cards 这个名字。画面上是和阿炎捶牛肉丸，白线进入红格时按 E。
def slap(game):
    """Ayan ignores the first successful flip. The next two win the game."""
    if game.state != "aim":  # 出结果时再点也不计分。
        return
    hit = getattr(game.zone, "from") <= game.needle <= game.zone.to  # 白线压在边上也算中。
    game.showSlap(hit)
    game.misses = 0 if hit else game.misses + 1
    game.state = "result"
    if hit and not game.cheated and game.me == 0:
        game.cheated = True  # 第一次捶中时阿炎要求重来。下面的 return 让这次不加分。
        game.wait = 1.3
        game.showCheat()
        return
    if hit:
        game.me += 1
    else:
        game.him += 1
    game.wait = 1.4
    game.layout()

# dt 是上一帧到现在经过的秒数。白线走到任意一端就掉头。
def cards_tick(game, dt):
    if game.done:
        return
    if game.state == "aim":
        game.needle += game.dir * game.speed * dt
        if game.needle > 1:
            game.needle, game.dir = 1, -1
        elif game.needle < 0:
            game.needle, game.dir = 0, 1
        game.needleEl.style.left = f"{game.needle * 100}%"
        return
    game.wait -= dt
    if game.wait > 0:
        return
    if game.me >= 2:  # 玩家先得两分就过关，对手先得两分就重开。
        game.done = True
        game.finishCards()
        return
    if game.him >= 2:
        game.sayLose()
        game.me = game.him = 0
        game.round = 1
        game.setZone(.6, min(.95, .82 + game.misses * .04))
    else:
        if not (game.cheated and game.round == 1 and game.me == game.him == 0):
            game.round += 1
        width = min(.45, max(.12, .2 - (game.round - 1) * .03) + game.misses * .06)
        left = .3 + game.round * .37 % .45
        game.setZone(left, min(.95, left + width))
        game.speed = .9 + game.round * .12
        game.hint()
    game.newRound()
    game.state = "aim"
    game.layout()


BEATS = 8  # 练对槌和巡游共用一组八拍，编号从 0 到 7。
WINDOW = .16  # 早按或晚按最多 0.16 秒都算命中。

# 返回相邻两拍的间隔，单位是秒。关卡从 1 开始，元组下标从 0 开始。
def period(level, speed):
    return (.62, .56, .50)[level - 1] * speed

# 先找离按键时刻最近的那一拍，再看时间差。例如每半秒一拍，0.94 秒对应第 3 拍（下标 2）。
def tap(game):
    if game.done or game.resting > 0:
        return
    seconds = period(game.level, game.speed)
    nearest = floor(game.time / seconds + .5)
    if 0 <= nearest < BEATS and not game.judged.has(nearest):
        judge(game, nearest, abs(game.time - nearest * seconds) <= WINDOW)

# judged 是浏览器传来的集合。命中和失误都记下编号，同一拍不能补按或重复得分。
def judge(game, index, hit):
    game.judged.add(index)
    if hit:
        game.hits += 1
    game.dots[index].classList.add("hit" if hit else "miss")
    game.hooks.beat(hit, game.level)


def rhythm_tick(game, dt):
    """Both the band practice and the parade use the same eight-beat track."""
    if game.done:
        return
    if game.resting > 0:
        game.resting -= dt
        if game.resting <= 0:
            game.time, game.hits = -1, 0
            game.judged.clear()
            game.layoutLevel()
            game.message("hint")
        return
    interval = period(game.level, game.speed)
    previous = floor(game.time / interval)
    game.time += dt
    current = floor(game.time / interval)
    if current > previous and 0 <= current < BEATS:
        game.hooks.tick(current)
        count = ceil((current + 1) * len(game.syllables) / BEATS)
        game.showRhyme(count)
    for i in range(BEATS):  # 一直没按的拍子，超过允许时间后也要记一次失误。
        if not game.judged.has(i) and game.time > i * interval + WINDOW:
            judge(game, i, False)
    game.renderTrack(interval)
    if game.time <= BEATS * interval + .4:
        return
    # 八拍中至少打中六拍就过关。同一关连续两次没过，游戏会帮玩家继续。
    passed = game.hits >= 6
    if not passed:
        game.fails += 1
    assisted = not passed and game.fails >= 2
    game.hooks.level(game.level, passed or assisted)
    if passed or assisted:
        game.fails = 0
        game.message("easy" if assisted else "pass")
        if game.level >= game.levels:
            game.done = True
            game.hooks.finish(2 if assisted else 3)
            return
        game.level += 1
    else:
        game.message("fail")
    game.resting = 1.6


CUPS = (.2, .5, .8)  # 三只茶杯的中心分别在横向 20%、50%、80% 的位置。

# 从左往右找壶嘴对准的第一只杯子，返回下标 0、1 或 2，没对准就返回 -1。
def cup_under(spout):
    return next((i for i, x in enumerate(CUPS) if abs(spout - x) < .085), -1)

# 先倒九次茶，再点三滴浓茶。次数在更新水位前就记下了，洒出来也算一次。
def pour(game):
    if game.done or game.finishing >= 0:
        return
    cup = cup_under(game.spout)
    last_drops = game.pours >= 9
    if last_drops:
        game.drops += 1
    else:
        game.pours += 1
    if cup >= 0:  # 先排除 -1，否则 Python 会把它当作最后一只杯子的下标。
        game.level[cup] = min(1, game.level[cup] + (.08 if last_drops else .27))
        game.strength[cup] += 1 if last_drops else .2
        game.hooks.pour(cup, last_drops)
    else:
        game.message("spill")
    if game.pours == 9 and game.drops == 0:
        game.message("hint2")
    if game.drops >= 3:
        game.finishing = 1.4
    game.render()

# 倒完后比较三杯的水位，把最高和最低的差值交给剧情。越接近 0，分茶越均匀。
def tea_tick(game, dt):
    if game.done:
        return
    if game.finishing >= 0:
        game.finishing -= dt
        if game.finishing < 0:
            game.done = True
            game.hooks.finish(max(game.level) - min(game.level))
    else:
        game.t += dt * (.7 if game.pours >= 9 else .55)
        game.spout = .12 + .76 * (.5 - .5 * cos(game.t * pi))
        game.render()
