"""Replace both save models at their original binding sites in the JS bundle."""
# 下面这段脚本负责在浏览器里读写存档。判断进度是否有效、能否重复入队，请看 progress.py。
_POSE = r"""
var xR="unspool:pose:v1";
function pyLocalStorage() {
  try { return globalThis.localStorage ?? null; } catch { return null; }
}

// One Python model per save slot for the lifetime of the page. The renderer
// reads a native snapshot; updating a frame needs no Python object traversal.
class SaveMirror {
  constructor(storage, key, Model, ...args) {
    this.storage = storage;
    this.key = key;
    this.persistenceAvailable = storage !== null;
    let raw = "";
    try { raw = storage?.getItem(key) ?? ""; }
    catch { this.persistenceAvailable = false; }
    this.model = Model(raw, ...args);
    this.state = JSON.parse(this.model.dumps());
  }
  persist() {
    const raw = this.model.dumps();
    this.state = JSON.parse(raw);
    if (!this.storage) return;
    try {
      this.storage.setItem(this.key, raw);
      this.persistenceAvailable = true;
    } catch { this.persistenceAvailable = false; }
  }
  restart() {
    this.model.restart();
    this.state = JSON.parse(this.model.dumps());
    try {
      this.storage?.removeItem(this.key);
      this.persistenceAvailable = this.storage !== null;
    } catch { this.persistenceAvailable = false; }
  }
}

var TR = class extends SaveMirror {
  constructor(storage = pyLocalStorage()) {
    super(storage, xR, PY.progress.Pose);
  }
  get introCompleted() { return this.state.introCompleted; }
  get hasProgress() { return this.introCompleted || this.state.pose !== null; }
  get pose() {
    const p = this.state.pose;
    return p ? {position: [...p.position], forward: [...p.forward]} : null;
  }
  completeIntro() { this.model.complete_intro(); this.persist(); }
  savePose(position, forward) { this.model.save_pose(position, forward); this.persist(); }
}"""

_JOURNAL = r""";
var vz = class extends SaveMirror {
  constructor(storage = pyLocalStorage()) {
    super(storage, fz, PY.progress.Progress, Zp);
    this.invalidSave = this.model.invalid_save;
  }
  get recruited() { return this.state.recruited; }
  get found() { return this.state.found; }
  get flagList() { return this.state.flags; }
  get scores() { return this.state.scores; }
  get nickname() { return this.state.nickname; }
  get fullname() { return this.state.fullname; }
  get things() { return this.state.things; }
  get badges() { return this.state.badges; }
  get visited() { return this.state.visited; }
  get hasProgress() { return this.flagList.length > 0 || this.recruited.length > 0; }
  hasThing(id) { return this.things.includes(id); }
  hasBadge(id) { return this.badges.includes(id); }
  isSeen(id) { return this.state.seen.includes(id); }
  has(id) { return this.flagList.includes(id); }
  commit(changed) {
    if (changed) this.persist();
    return changed;
  }
  collect(id) { return this.commit(this.model.collect(id)); }
  earn(id) { return this.commit(this.model.earn(id)); }
  visit(id) { return this.commit(this.model.visit(id)); }
  markSeen(ids) { this.commit(this.model.mark_seen(ids)); }
  flag(id) { this.commit(this.model.flag(id)); }
  unflag(id) { this.commit(this.model.unflag(id)); }
  recruit(id) { this.commit(this.model.recruit(id)); }
  find(id) { this.commit(this.model.find(id)); }
  score(key, value) { this.model.score(key, value); this.persist(); }
  setNames(nick, full) { this.model.set_names(nick, full); this.persist(); }
  restart() { super.restart(); this.persist(); }
  snapshot() { return JSON.parse(this.model.dumps()); }
}"""


def _replace(source, start, end, replacement):
    if source.count(start) != 1 or source.count(end) != 1:
        raise ValueError("Save model not found in the expected Game Jam build")
    left = source.index(start)
    right = source.index(end, left)
    return source[:left] + replacement + source[right:]

# 分两次替换。第一处接入角色位置，第二处接入任务和收集进度。
def patch(source: str) -> str:
    source = _replace(source, "var xR=`unspool:pose:v1`", ",ER=[[.55,.4,.07,0]", _POSE)
    return _replace(source, ",pz=(e,t=200)=>", ",yz=e=>e<.5?", _JOURNAL)
