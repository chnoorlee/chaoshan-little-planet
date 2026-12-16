"""Story and interaction rules for the uploaded Chaoshan Little Planet build.

Python chooses the quest, available actions, dialogue branches and progression.
The renderer binds these decisions to the original actors, locations and text.
"""
import json


# 角色名对应所在街区。两个人离玩家一样近时，导航优先选排在前面的那位。
DISTRICTS = {
    "ahong": "laocuo", "ahao": "qilou", "ayan": "qilou",
    "ahai": "harbor", "ajuan": "citang", "arui": "temple",
}
NEEDED = {"ajuan": 2, "arui": 3}  # 阿娟练对槌至少要 2 名队员，阿蕊叠罗汉至少要 3 名。
STATIONS = ("st_temple", "st_paifang", "st_qilou", "st_bridge", "st_citang")
CALL_ORDER = ("ahao", "arui", "ayan", "ahai", "ajuan", "ahong")
VILLAGERS = (
    "caoguo", "beefman", "noodleman", "gooseaunt", "tangcong", "oyster",
    "guoaunt", "oliveaunt", "actor", "fanke", "pijiao", "teafarmer",
    "captain", "douhua",
)

# 例如跳过第一站直接去了第二站，巡游进度仍是 0。
def stations_done(flags):
    """Only count consecutive stops along the route."""
    for index, name in enumerate(STATIONS):
        if f"station.{name}" not in flags:
            return index
    return len(STATIONS)

# 从上往下找第一个还没完成的阶段，返回一对值（剧情阶段，一天推进到哪里）。
def phase_and_day(flags, count, stations):
    if "intro" not in flags:
        return "intro", 0.02
    if count < len(DISTRICTS):
        return "gather", 0.04 + count * 0.08
    if "photo" not in flags:
        return "photo", 0.52
    if stations < len(STATIONS):
        return "parade", 0.58 + stations * 0.05
    if "farewell" not in flags:
        return "farewell", 0.84
    if "home" not in flags:
        return "calls", 0.9
    return "done", 1

# 打开手册时，已入队的人显示完成。其余人能否解锁取决于当前队伍人数。
def journal(team, size):
    entries = []
    for name, district in DISTRICTS.items():
        status = "available"
        if name in team:
            status = "done"
        elif size < NEEDED.get(name, 0):  # 没写人数要求的角色，默认门槛是 0。
            status = "locked"
        entries.append(dict(id=name, district=district, status=status))
    return entries


def news(phase, team, flags):
    if phase == "farewell":
        return ["ahong"]
    if phase != "gather":
        return []
    contacts = [name for name in DISTRICTS if name not in team]
    if "ahao" in contacts and "ahao.hushed" in flags and "noodle.hint" not in flags:
        contacts.append("noodleman")
    return contacts

# 导航只显示一个目标。key 决定提示文字，at 决定箭头指向谁或哪里。
def objective(phase, team, flags, size, carrying, called, stations):
    """'spot.*' denotes a map anchor. Other names refer to moving residents."""
    if phase == "intro":
        return dict(key="ahao")
    if phase == "gather":
        if carrying == "pole":
            return dict(key="pole", at="spot.under_ahao", subject="ahao")
        if carrying == "goose":  # 抱起鹅后，接任务的标记还在，所以要先判断手里有没有鹅。
            return dict(key="gooseBack", at="ahai")
        if "ahao.hushed" in flags and "ahao" not in team:
            return dict(key="hushed", at="noodleman")
        if "ahai.asked" in flags and "ahai" not in team:  # 和阿海说完话，才会有这个标记。
            return dict(key="goose", at="spot.goose")
        missing = [name for name in DISTRICTS if name not in team]
        ready = [name for name in missing if size >= NEEDED.get(name, 0)]
        return dict(key="gather", candidates=ready or missing, count=len(team))
    if phase == "parade":
        return dict(key="parade", at="spot." + STATIONS[stations],
                    count=stations, total=len(STATIONS))
    if phase in ("photo", "farewell"):
        return dict(key=phase, at="spot." + phase)
    if phase == "calls" and called:
        return dict(key="home", at="spot.home_door")
    return dict(key=phase)

# 距离 [4, 2, 2] 会返回下标 1，场景再用它取出第二个人的名字。
def nearest(distances):
    """Index among available candidates, evaluated as the player moves."""
    values = list(distances)
    return min(range(len(values)), key=values.__getitem__)

# 每次 yield 给出一种可能的互动。场景还会检查玩家是否走得足够近。
def gather_actions(team, flags, size, carrying):
    """Generate actions in their original tie-breaking order."""
    if "ahao" not in team:
        if carrying == "pole":
            yield dict(at="spot.under_ahao", prompt="knock", run="knock", radius=1.8, priority=2)
        else:
            yield dict(at="spot.under_ahao", subject="ahao", prompt="shout",
                       run="callAhao", radius=1.8, priority=int("ahao.hushed" not in flags))
    if carrying is None and "ahao" not in team:
        yield dict(at="spot.pole", prompt="take", run="takePole", radius=1.3,
                   priority=2 if "ahao.hushed" in flags else 0)
    elif carrying == "pole":
        yield dict(at="spot.pole", prompt="drop", run="dropPole", radius=1.3)
    # 同样靠近阿海，空手时能喊他或聊天，抱着鹅时会出现交还的选项。
    for who, radius in (("ayan", 2.2), ("ahai", 2.2), ("ajuan", 2), ("arui", 2)):
        if who in team:
            continue
        asked = f"{who}.asked" in flags
        returning = who == "ahai" and carrying == "goose"
        yield dict(at=who, radius=radius, priority=1,
                   run="giveGoose" if returning else "call" + who.capitalize(),
                   prompt="give" if returning else "talk" if asked else "shout")
        if not asked:
            continue
        if who == "ahai" and carrying in (None, "food") and "goose:found" not in flags:
            yield dict(at="spot.goose", prompt="pick", run="pickGoose", radius=1.4)
        if who in NEEDED:
            shortage = max(0, NEEDED[who] - size)  # 人数够了，差额为 0，按钮就会启用。
            if who == "ajuan":
                spot, command, prompt, reach = "spot.drill", "playBand", "band", 1.3
            else:
                spot, command, prompt, reach = "spot.stack", "stackUp", "stack", 1.4
            yield dict(at=spot, run=command, radius=reach, disabled=bool(shortage),
                       priority=0 if shortage else 1.5, count=shortage,
                       prompt="needMore" if shortage else prompt)
    if "ahao.hushed" in flags and "ahao" not in team:
        key = "noodleman.pole" if carrying == "pole" else "noodleman.hint"
        yield dict(at="noodleman", line=key, flag="noodle.hint")
    else:
        yield dict(at="noodleman", line="noodleman.default", taste=True)

# yield from 逐个转交招募相关的互动，随后还能继续添加喝茶、聊天等选项。
def actions(phase, team, flags, size, carrying, called, stations):
    if phase == "gather":
        yield from gather_actions(team, flags, size, carrying)
    elif phase == "photo":
        yield dict(at="spot.photo", prompt="photo", run="groupPhoto", radius=2, priority=1)
    elif phase == "parade":
        station = STATIONS[stations]
        yield dict(at="spot." + station, prompt="yingge", run="paradeStation",
                   argument=station, radius=2.4, priority=2)
    elif phase == "farewell":
        yield dict(at="ahong", prompt="talk", run="farewell", radius=2, priority=2)

    if phase not in ("calls", "done", "intro"):
        yield dict(at="granny", line="granny.default", evening=0.8, taste=True)
        yield dict(at="spot.tea", prompt="tea", radius=1.1, speaker="granny", after="playTea",
                   line="granny.default" if "tea.brewed" in flags else "granny.tea")
        line = "grandpa.gather" if phase == "gather" else "grandpa.default"
        yield dict(at="grandpa", line=line, taste=True)
    if phase == "calls" and called:
        yield dict(at="spot.home_door", prompt="home", run="goHome", radius=1.5, priority=1)
    if phase not in ("calls", "done"):
        yield dict(at="uncleA", line="uncleA.default", flag="met.uncleA")
        yield dict(at="uncleB", line="uncleB.default", flag="met.uncleB", taste=True)
        if phase != "intro":
            yield dict(at="mom", line="mom.default", taste=True)
    else:
        yield dict(at="granny", line="granny.evening")
    for who in VILLAGERS:
        if who == "noodleman" and phase == "gather":
            continue
        yield dict(at=who, line=who + ".default", evening=0.72, flag="met." + who, taste=True)
    yield dict(at="dog", radius=1.3, run="greetDog")

# 从这里读起。队员、事件、人数、手持物或回家呼唤有变化时，重新生成一份任务字典。
def plan(recruited, flags, size, carrying, called):
    """Compute once when the save, team size, held item or home call changes."""
    stations = stations_done(flags)
    phase, day = phase_and_day(flags, len(recruited), stations)
    args = phase, recruited, flags, size, carrying, called, stations  # *args 按顺序传入各个参数。
    return dict(phase=phase, stationsDone=stations, dayTarget=day,
                objective=objective(*args), actions=list(actions(*args)),  # list 收集所有候选互动。
                journal=journal(recruited, size), news=news(phase, recruited, flags))


def plan_json(snapshot):
    # 浏览器发来 JSON 字符串。loads 还原参数，plan 算出任务，dumps 把结果转回字符串。
    return json.dumps(plan(*json.loads(snapshot)), separators=(",", ":"))


def task_line(who, first, size):
    if who == "ayan":
        return "ayan.challenge" if first else "ayan.again"
    if who == "ahai":
        return "ahai.lost" if first else "ahai.waiting"
    if who == "arui" and first:
        return "arui.cry"
    return who + (".ready" if size >= NEEDED[who] else ".need")


def update_calls(story, dt):
    """At dusk each friend leaves in order. Mom calls up to three times."""
    if story.busy:
        return
    story.callTimer -= dt
    if story.callTimer <= 0:
        if story.callIndex < len(CALL_ORDER):
            who = CALL_ORDER[story.callIndex]
            story.callIndex += 1
            story.callHome(who)
            story.callTimer = 9 if story.callIndex < len(CALL_ORDER) else 8
        elif not story.playerCalls:
            story.callPlayer()
    if 0 < story.playerCalls < 3:
        story.playerCallTimer -= dt
        if story.playerCallTimer <= 0:
            story.callPlayer()

# 结尾按入队顺序回忆伙伴。cards 记录捶牛肉丸的成绩，band 记录练对槌的成绩。
def essay_json(snapshot):
    """Choose the memories for the final letter in the player's actual order."""
    team, flags, scores = json.loads(snapshot)
    memories = {
        "ahao": "ahao", "ahai": "ahai", "arui": "arui",
        "ayan": "cards.20" if scores.get("cards") == 20 else "cards.21",
        "ajuan": "band.3" if (scores.get("band") or 2) >= 3 else "band.2",
    }
    people = ("caoguo", "actor", "fanke", "captain", "teafarmer", "pijiao", "oliveaunt", "guoaunt")
    keys = {"oliveaunt": "olive", "guoaunt": "guo"}
    met = [keys.get(who, who) for who in people if f"met.{who}" in flags]
    count = sum(flag.startswith("ate.") for flag in flags)
    return json.dumps(dict(first=team[1] if len(team) > 1 else "ahao",
                           last=team[-1] if team else "arui",
                           memories=[memories[name] for name in team if name in memories],
                           count=count, food="many" if count >= 10 else "some" if count >= 4 else "few",
                           people=met[:2]))
