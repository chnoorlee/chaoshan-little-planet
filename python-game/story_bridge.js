// Bind Python's decisions to the original scene objects and translated strings.
const storyPort = (() => {
  const cache = new WeakMap();
  function plan(story) {
    const {progress, gang, carrying, playerCalls} = story;
    const signature = JSON.stringify([
      progress.recruited, progress.flagList, gang.size, carrying, playerCalls > 0
    ]);
    const previous = cache.get(story);
    if (previous?.signature === signature) return previous.plan;
    const plan = JSON.parse(PY.story.plan_json(signature));
    cache.set(story, {signature, plan});
    return plan;
  }
  const label = (story, id) => id.startsWith("spot.") ? Q(id) : story.name(id);
  const anchor = (story, id) => id.startsWith("spot.") ? story.spot(id.slice(5)) : story.r(id);

  function objective(story, player) {
    const quest = plan(story).objective;
    let at = quest.at;
    if (quest.candidates?.length) {
      const distances = quest.candidates.map(id => story.r(id).position.distanceTo(player));
      at = quest.candidates[PY.story.nearest(distances)];
    }
    return {
      title: Q("obj." + quest.key, {count:quest.count, total:quest.total}),
      detail: Q("obj." + quest.key + ".detail"),
      target: at ? anchor(story, at).position : null,
      targetName: at ? label(story, quest.subject ?? at) : null
    };
  }
  function journal(story) {
    return plan(story).journal.map(({id,district,status}) => ({
      id, district: Q("place." + district), title: story.name(id), color: em[id], status
    }));
  }
  function hasNews(story, id) {
    const state = plan(story);
    return state.news.includes(id) &&
      (state.phase !== "gather" || id === "noodleman" || !story.gang.has(id));
  }
  function run(story, item) {
    if (item.run === "greetDog") {
      const dog = story.r("dog");
      story.host.sound.cue("bark", dog.position);
      dog.perform("cheer", 1.5);
      story.host.bubble(() => Q("dog.default"), story.head(dog), 1.4, "say");
      return;
    }
    if (item.run) return story[item.run](item.argument);
    const who = item.speaker ?? item.at;
    const evening = who + ".evening";
    const line = story.day > item.evening && (who === "granny" || oz(evening))
      ? evening : item.line;
    story.say(who, line, () => {
      if (item.flag) story.progress.flag(item.flag);
      if (item.taste) story.taste(who);
      if (item.after) story[item.after]();
    });
  }
  function actions(story, player) {
    if (story.busy) return [];
    const nearby = [];
    for (const item of plan(story).actions) {
      const place = anchor(story, item.at);
      const position = place.position;
      const radius = item.radius ?? place.talkDistance;
      if (!(position.distanceTo(player) < radius + 1e-4)) continue;
      const resident = story.residentAction({position});
      if (resident && !resident.present) continue;
      const action = {
        subject: label(story, item.subject ?? item.at),
        action: Q("prompt." + (item.prompt ?? "talk"), {count: item.count}),
        position, radius, run: () => run(story, item)
      };
      if (item.disabled !== undefined) action.disabled = item.disabled;
      if (item.priority !== undefined) action.priority = item.priority;
      nearby.push(action);
    }
    return nearby;
  }
  function invite(story, who) {
    const first = !story.progress.has(who + ".asked");
    if (first) story.shoutAt(story.name(who));
    const line = PY.story.task_line(who, first, story.gang.size);
    story.after(first ? 1.2 : 0, () => story.say(who, line, () => {
      story.progress.flag(who + ".asked");
      if (who === "ayan") story.playCards();
    }));
  }
  function essay(story) {
    const p = story.progress;
    const choices = JSON.parse(PY.story.essay_json(JSON.stringify([p.recruited,p.flagList,p.scores])));
    const sentence = key => Q("essay." + key);
    const join = keys => keys.map(sentence).filter(Boolean).join(AF() === "zh" ? "" : " ");
    const lines = [
      sentence("open"), sentence("move"),
      Q("essay.order", {first:story.name(choices.first),last:story.name(choices.last)}),
      join(choices.memories),
      Q("essay.food." + choices.food, {count:choices.count})
    ];
    if (choices.people.length) lines.push(join(choices.people));
    return lines.concat(["parade","ahong","close"].map(sentence));
  }
  return {plan, objective, journal, hasNews, actions, invite, essay};
})();
