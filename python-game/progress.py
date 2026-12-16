"""Story journal and spherical player pose for Chaoshan Little Planet.

Port of the uploaded Game Jam build's two save models. They share a version
number but use different keys and reset rules. This module has no browser
dependency, so the same rules can be tested with ordinary CPython.
"""
import json
import math

# 存档是 JSON 文本。先尝试把它读成字典，再由各自的读档函数检查内容。
def _json_object(raw):
    def reject_constant(value):
        raise ValueError(value)  # 浏览器的 JSON.parse 不接受 NaN 和 Infinity，这里也拒绝它们。

    if not raw:
        return {}
    try:
        data = json.loads(raw, parse_constant=reject_constant)
    except (ValueError, RecursionError):
        return {}
    return data if isinstance(data, dict) else {}


def _finite(n):
    # bool 是 int 的子类。这里严格检查类型，避免把 True 当成 1 分。
    try:
        return type(n) in (int, float) and math.isfinite(n)
    except OverflowError:
        return False


def _utf16(text):
    # 和浏览器一样用 UTF-16 量名字的长度。一个常用汉字占 2 字节，有些字占 4 字节。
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
            result[value] = None  # 让物品名当字典的键，重复出现也只留一份。
            if len(result) == limit:
                break
    return list(result)


def _empty_journal():
    return {
        "version": 2, "recruited": [], "found": [], "flags": [], "scores": {},
        "nickname": "", "fullname": "", "things": [], "badges": [],
        "visited": [], "seen": [],
    }

# 先检查版本和必需的列表。格式不对就返回 None，让 Progress 决定如何开局。
def read_journal(raw, members):
    data = _json_object(raw)
    if (data.get("version") != 2 or not isinstance(data.get("recruited"), list)
            or not isinstance(data.get("flags"), list)):
        return None
    # 只保留游戏里有的角色。dict.fromkeys 用角色名去重，并保留第一次出现的顺序。
    state = _empty_journal()
    for key in ("recruited", "found"):
        values = data.get(key)
        if isinstance(values, list):
            state[key] = list(dict.fromkeys(v for v in values if v in members))
    state["flags"] = [v for v in data["flags"] if isinstance(v, str)]
    # 成绩要检查数字，最早和最后找到的人则要对照角色名单。个别字段出错时保留其余进度。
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

# 两份存档共用 dumps。Python 返回 JSON 字符串，浏览器端负责写入 localStorage。
class SaveModel:
    def dumps(self):
        # 名字截断时可能只留下半个 UTF-16 字符对，默认的转义方式仍能把它写进 JSON。
        return json.dumps(self.state, separators=(",", ":"), allow_nan=False)

# Progress 记录完成了哪些事，Pose 单独记录玩家站在哪里、面朝哪里。
class Progress(SaveModel):
    """Each mutation reports whether the host needs to save a new snapshot."""
    def __init__(self, raw="", members=()):
        loaded = read_journal(raw, tuple(members))
        self.invalid_save = bool(raw) and loaded is None  # 首次游玩没有存档，不算读档失败。
        self.state = loaded or _empty_journal()

    def _add(self, key, value):
        values = self.state[key]  # 这里拿到的是原来的列表，append 会直接更新游戏进度。
        if value in values:
            return False  # 已经记录过，浏览器可以跳过这次保存。
        values.append(value)
        return True  # 新增成功，通知浏览器保存。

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
        return self._add("flags", event)  # 例如聊完后记下 ahai.asked，story.py 据此提示找鹅。

    def unflag(self, event):
        flags = self.state["flags"]
        if event not in flags:
            return False
        flags.remove(event)
        return True

    def recruit(self, member):
        return self._add("recruited", member)  # 阿鸿首次入队返回 True，重复招募返回 False。

    def find(self, member):
        if not self._add("found", member):
            return False
        scores = self.state["scores"]
        scores.setdefault("firstFound", member)  # 只有第一次找到伙伴时才写这个键。
        scores["lastFound"] = member
        return True

    def score(self, key, value):
        self.state["scores"][key] = value

    def set_names(self, nickname, fullname):
        self.state.update(nickname=_name(nickname), fullname=_name(fullname))

    def restart(self):
        old = self.state
        self.state = _empty_journal()
        self.set_names(old["nickname"], old["fullname"])  # 重新开始时保留玩家的名字。

# 位置和朝向都要有 x、y、z 三个分量，all 要求每个分量都是有限的数。
def _vector(value):
    return isinstance(value, list) and len(value) == 3 and all(map(_finite, value))


def read_pose(raw):
    data = _json_object(raw)
    version = data.get("version")
    if type(version) is bool:
        return None
    if version == 1:
        # 旧版把位置和朝向放在最外层。读取后统一整理成下方的第 2 版格式。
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
            self.state = read_pose(raw) or self.state  # 位置存档损坏时沿用初始状态。

    def complete_intro(self):
        self.state["introCompleted"] = True

    def save_pose(self, position, forward):  # 复制这一刻的坐标和朝向，避免后续移动改变存档。
        self.state["pose"] = {"position": list(position), "forward": list(forward)}

    def restart(self):
        self.state = {"version": 2, "introCompleted": False, "pose": None}
