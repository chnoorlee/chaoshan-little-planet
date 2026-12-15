"""Story journal and spherical player pose for Chaoshan Little Planet.

Port of the uploaded Game Jam build's two save models. They share a version
number but use different keys and reset rules. This module has no browser
dependency, so the same rules can be tested with ordinary CPython.
"""
import json
import math


def _json_object(raw):
    def reject_constant(value):
        raise ValueError(value)  # JSON.parse rejects NaN and Infinity.

    if not raw:
        return {}
    try:
        data = json.loads(raw, parse_constant=reject_constant)
    except (ValueError, RecursionError):
        return {}
    return data if isinstance(data, dict) else {}


def _finite(n):
    # True and False are integers in Python, but not numbers in JSON.
    try:
        return type(n) in (int, float) and math.isfinite(n)
    except OverflowError:
        return False


def _utf16(text):
    # The original UI measures strings in UTF-16 code units.
    return text.encode("utf-16-le", "surrogatepass")


def _name(value):
    if not isinstance(value, str):
        return ""
    return _utf16(value)[:16].decode("utf-16-le", "surrogatepass")


def _entries(values, limit=200):
    if not isinstance(values, list):
        return []
    result = {}
    for value in values:
        if isinstance(value, str) and 0 < len(_utf16(value)) < 128:
            result[value] = None
            if len(result) == limit:
                break
    return list(result)


def _empty_journal():
    return {
        "version": 2, "recruited": [], "found": [], "flags": [], "scores": {},
        "nickname": "", "fullname": "", "things": [], "badges": [],
        "visited": [], "seen": [],
    }


def read_journal(raw, members):
    data = _json_object(raw)
    if (data.get("version") != 2 or not isinstance(data.get("recruited"), list)
            or not isinstance(data.get("flags"), list)):
        return None

    state = _empty_journal()
    for key in ("recruited", "found"):
        values = data.get(key)
        if isinstance(values, list):
            state[key] = list(dict.fromkeys(v for v in values if v in members))
    state["flags"] = [v for v in data["flags"] if isinstance(v, str)]

    scores = data.get("scores")
    if isinstance(scores, dict):
        for key in ("cards", "band", "seekSeconds"):
            if _finite(scores.get(key)):
                state["scores"][key] = scores[key]
        for key in ("firstFound", "lastFound"):
            if scores.get(key) in members:
                state["scores"][key] = scores[key]

    for key in ("nickname", "fullname"):
        state[key] = _name(data.get(key))
    for key in ("things", "badges", "visited", "seen"):
        state[key] = _entries(data.get(key), 400 if key == "seen" else 200)
    return state


class SaveModel:
    def dumps(self):
        # Escaping non-ASCII also preserves a split UTF-16 pair in a short name.
        return json.dumps(self.state, separators=(",", ":"), allow_nan=False)


class Progress(SaveModel):
    """Each mutation reports whether the host needs to save a new snapshot."""
    def __init__(self, raw="", members=()):
        loaded = read_journal(raw, tuple(members))
        self.invalid_save = bool(raw) and loaded is None
        self.state = loaded or _empty_journal()

    def _add(self, key, value):
        values = self.state[key]
        if value in values:
            return False
        values.append(value)
        return True

    def collect(self, item):
        return self._add("things", item)

    def earn(self, badge):
        return self._add("badges", badge)

    def visit(self, place):
        return self._add("visited", place)

    def mark_seen(self, entries):
        seen = self.state["seen"]
        new = [entry for entry in entries if entry not in seen]
        seen.extend(new)
        return bool(new)

    def flag(self, event):
        return self._add("flags", event)

    def unflag(self, event):
        flags = self.state["flags"]
        if event not in flags:
            return False
        flags.remove(event)
        return True

    def recruit(self, member):
        return self._add("recruited", member)

    def find(self, member):
        if not self._add("found", member):
            return False
        scores = self.state["scores"]
        scores.setdefault("firstFound", member)
        scores["lastFound"] = member
        return True

    def score(self, key, value):
        self.state["scores"][key] = value

    def set_names(self, nickname, fullname):
        self.state.update(nickname=_name(nickname), fullname=_name(fullname))

    def restart(self):
        old = self.state
        self.state = _empty_journal()
        self.set_names(old["nickname"], old["fullname"])


def _vector(value):
    return isinstance(value, list) and len(value) == 3 and all(map(_finite, value))


def read_pose(raw):
    data = _json_object(raw)
    version = data.get("version")
    if type(version) is bool:
        return None
    if version == 1:
        # Before v2 the pose vectors lived at the top level.
        pose = data
        completed = True
    elif (version == 2 and isinstance(data.get("introCompleted"), bool)
          and "pose" in data):
        pose = data["pose"]
        completed = data["introCompleted"]
    else:
        return None
    if pose is not None:
        if not isinstance(pose, dict):
            return None
        position, forward = pose.get("position"), pose.get("forward")
        if not (_vector(position) and _vector(forward)
                and math.isfinite(math.hypot(*position))
                and 0.1 <= math.hypot(*forward) <= 10):
            return None
        pose = {"position": position, "forward": forward}
    return {"version": 2, "introCompleted": completed, "pose": pose}


class Pose(SaveModel):
    def __init__(self, raw=""):
        self.restart()
        if raw:
            self.state = read_pose(raw) or self.state

    def complete_intro(self):
        self.state["introCompleted"] = True

    def save_pose(self, position, forward):
        self.state["pose"] = {"position": list(position), "forward": list(forward)}

    def restart(self):
        self.state = {"version": 2, "introCompleted": False, "pose": None}
