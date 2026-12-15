"""Rules of the three festival activities. The view owns the DOM and audio hooks.

Adapted from Maker Jackie's Game Jam build supplied with this project.
The functions take the live game object. No network round trip is needed.
"""
from math import ceil, cos, floor, pi


def slap(game):
    """Ayan ignores the first successful flip. The next two win the game."""
    if game.state != "aim":
        return
    hit = getattr(game.zone, "from") <= game.needle <= game.zone.to
    game.showSlap(hit)
    game.misses = 0 if hit else game.misses + 1
    game.state = "result"
    if hit and not game.cheated and game.me == 0:
        game.cheated = True
        game.wait = 1.3
        game.showCheat()
        return
    if hit:
        game.me += 1
    else:
        game.him += 1
    game.wait = 1.4
    game.layout()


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
    if game.me >= 2:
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


BEATS = 8
WINDOW = .16


def period(level, speed):
    return (.62, .56, .50)[level - 1] * speed


def tap(game):
    if game.done or game.resting > 0:
        return
    seconds = period(game.level, game.speed)
    nearest = floor(game.time / seconds + .5)
    if 0 <= nearest < BEATS and not game.judged.has(nearest):
        judge(game, nearest, abs(game.time - nearest * seconds) <= WINDOW)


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
    for i in range(BEATS):
        if not game.judged.has(i) and game.time > i * interval + WINDOW:
            judge(game, i, False)
    game.renderTrack(interval)
    if game.time <= BEATS * interval + .4:
        return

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


CUPS = (.2, .5, .8)


def cup_under(spout):
    return next((i for i, x in enumerate(CUPS) if abs(spout - x) < .085), -1)


def pour(game):
    if game.done or game.finishing >= 0:
        return
    cup = cup_under(game.spout)
    last_drops = game.pours >= 9
    if last_drops:
        game.drops += 1
    else:
        game.pours += 1
    if cup >= 0:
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
