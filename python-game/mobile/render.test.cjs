const {test} = require("node:test");
const assert = require("node:assert/strict");
const {readFileSync} = require("node:fs");
const {join} = require("node:path");
const {runInNewContext} = require("node:vm");

const source = readFileSync(join(__dirname, "render.js"), "utf8");

function mockGame(search = "", writable = true) {
  let now = 0;
  const events = [];
  const context = {
    document: {hidden: false}, navigator: {userAgent: "iPhone MicroMessenger"},
    location: {search, href: "https://example.org/play.html" + search,
               replace: url => events.push(url)},
    window: {dispatchEvent: e => events.push(e.type)},
    matchMedia: () => ({matches: true}), performance: {now: () => now},
    Event, URL, URLSearchParams
  };
  const api = runInNewContext(source + "\n({watchVillage, hasScene, directMode})", context);
  const gl = {
    drawingBufferWidth: 720, drawingBufferHeight: 390, isContextLost: () => false,
    readPixels(x, y, w, h, format, type, row) {
      for (let i = 0; i < row.length; i += 4) {
        row.set([240 + (i % 7), 232, 208, 255], i);
      }
    }
  };
  const renderer = {getContext: () => gl};
  const camera = {clearViewOffset() {}};
  const view = {reset: () => events.push("reset")};
  const vector = {clone: () => ({})};
  const guard = api.watchVillage(renderer, {position: vector, forward: vector}, camera,
    view, () => null, assert.fail, () => writable);
  function frames(count, active = true) {
    for (let i = 0; i < count; i++) {
      guard.afterFrame(active);
      now += 500;
    }
  }
  return {frames, events, gl, direct: api.directMode, visible: () => api.hasScene(renderer)};
}

test("the paper background is blank but scenery outside the center row counts", () => {
  const game = mockGame();
  assert.equal(game.visible(), false);
  const paper = game.gl.readPixels;
  game.gl.readPixels = (...args) => {
    paper(...args);
    if (args[1] < 150) args.at(-1)[40] = 60;
  };
  assert.equal(game.visible(), true);
});

test("blocked reads and a hidden canvas cannot trigger recovery", () => {
  const game = mockGame();
  for (const read of [() => {}, () => {throw Error("blocked");}]) {
    game.gl.readPixels = read;
    game.frames(20);
  }
  game.gl.drawingBufferHeight = 0;
  assert.equal(game.visible(), true);
  assert.deepEqual(game.events, []);
});

test("iPhone recenters first and switches renderer once, preserving language", () => {
  const game = mockGame("?lang=zh");
  assert.equal(game.direct, true);
  game.frames(2);
  game.frames(3, false);
  game.frames(2);
  assert.deepEqual(game.events, []);
  game.frames(1);
  assert.deepEqual(game.events, ["reset"]);
  game.frames(12);
  assert.equal(game.events.length, 2);
  const retry = game.events[1];
  assert.equal(retry.searchParams.get("lang"), "zh");
  assert.equal(retry.searchParams.get("resume"), "1");
  const second = mockGame(retry.search);
  assert.equal(second.direct, false);
  second.frames(10);
  assert.deepEqual(second.events, ["reset", "chaoshan:graphics-failed"]);
});

test("when storage is unavailable, the live game stays in memory", () => {
  const game = mockGame("?compat=0", false);
  game.frames(12);
  assert.deepEqual(game.events, ["reset", "chaoshan:graphics-failed"]);
});
