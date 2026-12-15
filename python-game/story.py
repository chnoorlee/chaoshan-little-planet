"""Story and interaction rules for the uploaded Chaoshan Little Planet build.

Python chooses the quest, available actions, dialogue branches and progression.
The renderer binds these decisions to the original actors, locations and text.
"""
import json


# Insertion order also breaks ties when two accessible friends are equally close.
DISTRICTS = {
    "ahong": "laocuo", "ahao": "qilou", "ayan": "qilou",
    "ahai": "harbor", "ajuan": "citang", "arui": "temple",
}
NEEDED = {"ajuan": 2, "arui": 3}
STATIONS = ("st_temple", "st_paifang", "st_qilou", "st_bridge", "st_citang")
CALL_ORDER = ("ahao", "arui", "ayan", "ahai", "ajuan", "ahong")
VILLAGERS = (
    "caoguo", "beefman", "noodleman", "gooseaunt", "tangcong", "oyster",
    "guoaunt", "oliveaunt", "actor", "fanke", "pijiao", "teafarmer",
    "captain", "douhua",
)


def stations_done(flags):
    """Only count consecutive stops along the route."""
    for index, name in enumerate(STATIONS):
        if f"station.{name}" not in flags:
            return index
    return len(STATIONS)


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


def journal(team, size):
    entries = []
    for name, district in DISTRICTS.items():
        status = "available"
        if name in team:
            status = "done"
        elif size < NEEDED.get(name, 0):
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


def objective(phase, team, flags, size, carrying, called, stations):
    """'spot.*' denotes a map anchor. Other names refer to moving residents."""
    if phase == "intro":
        return dict(key="ahao")
    if phase == "gather":
        if carrying == "pole":
            return dict(key="pole", at="spot.under_ahao", subject="ahao")
        if carrying == "goose":
            return dict(key="gooseBack", at="ahai")
        if "ahao.hushed" in flags and "ahao" not in team:
            return dict(key="hushed", at="noodleman")
        if "ahai.asked" in flags and "ahai" not in team:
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


def nearest(distances):
    """Index among available candidates, evaluated as the player moves."""
    values = list(distances)
    return min(range(len(values)), key=values.__getitem__)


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
            shortage = max(0, NEEDED[who] - size)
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


def plan(recruited, flags, size, carrying, called):
    """Compute once when the save, team size, held item or home call changes."""
    stations = stations_done(flags)
    phase, day = phase_and_day(flags, len(recruited), stations)
    args = phase, recruited, flags, size, carrying, called, stations
    return dict(phase=phase, stationsDone=stations, dayTarget=day,
                objective=objective(*args), actions=list(actions(*args)),
                journal=journal(recruited, size), news=news(phase, recruited, flags))


def plan_json(snapshot):
    # JSON keeps the action recipes independent of the lifetime of Python proxies.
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
