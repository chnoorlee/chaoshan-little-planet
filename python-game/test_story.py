"""Deterministic checks of the Game Jam story rules. No browser required."""
import json
import unittest
from types import SimpleNamespace

import story

# 用列表模拟一次游玩。每次修改队员或事件后调用 visit，检查主线是否按顺序推进。
class StoryTests(unittest.TestCase):
    def test_ordered_parade_and_endings(self):
        flags = []
        team = []
        stages = []

        def visit():
            snapshot = json.dumps([team, flags, len(team), None, False])
            state = json.loads(story.plan_json(snapshot))
            stages.append(state["phase"])
            return state

        visit()
        team.append("ahong")
        flags.append("intro")
        self.assertAlmostEqual(visit()["dayTarget"], 0.12)
        team[:] = list(story.DISTRICTS)
        visit()
        flags.append("photo")
        for index, stop in enumerate(story.STATIONS):
            state = visit()
            self.assertEqual(state["stationsDone"], index)
            self.assertEqual(state["objective"]["at"], "spot." + stop)
            self.assertEqual(state["actions"][0]["argument"], stop)
            flags.append("station." + stop)
        visit()
        flags.append("farewell")
        visit()
        flags.append("home")
        visit()
        self.assertEqual(stages, ["intro", "gather", "photo"] + ["parade"] * 5
                         + ["farewell", "calls", "done"])
        self.assertEqual(story.stations_done(["station.st_paifang"]), 0)
    # 同时有几条提示时，试着只换手里拿的东西，看看导航目标是否跟着变化。
    def test_held_item_takes_precedence_over_hints(self):
        flags = ["intro", "ahao.hushed", "ahai.asked"]
        for item, key, location in (("pole", "pole", "spot.under_ahao"),
                                    ("goose", "gooseBack", "ahai"),
                                    (None, "hushed", "noodleman")):
            goal = story.plan(["ahong"], flags, 1, item, False)["objective"]
            self.assertEqual((goal["key"], goal["at"]), (key, location))
        after = story.plan(["ahong", "ahao"], flags, 2, None, False)
        self.assertEqual(after["objective"]["at"], "spot.goose")
        self.assertIn("pickGoose", [a.get("run") for a in after["actions"]])
    # 两个人刚好能练对槌，叠罗汉还差一个人。
    def test_gang_size_thresholds_and_ties(self):
        flags = ["intro", "arui.asked", "ajuan.asked"]
        state = story.plan(["ahong", "ahao"], flags, 2, None, False)
        self.assertEqual(state["objective"]["candidates"], ["ayan", "ahai", "ajuan"])
        self.assertEqual(story.nearest([4.1, 2.0, 2.0]), 1)
        actions = {action["at"]: action for action in state["actions"]}
        self.assertTrue(actions["spot.stack"]["disabled"])
        self.assertEqual(actions["spot.stack"]["count"], 1)
        self.assertFalse(actions["spot.drill"]["disabled"])
        self.assertEqual(story.task_line("arui", True, 4), "arui.cry")
        self.assertEqual(story.task_line("arui", False, 3), "arui.ready")
        self.assertEqual(story.task_line("arui", False, 2), "arui.need")

    def test_calls_pause_while_busy_and_stop_after_three(self):
        events = []
        state = SimpleNamespace(callTimer=1, busy=True, callIndex=0, playerCalls=0,
                                playerCallTimer=0, callHome=events.append)

        def call_player():
            state.playerCalls += 1
            state.playerCallTimer = 32
            events.append("player")

        state.callPlayer = call_player
        story.update_calls(state, 2)
        self.assertEqual(state.callTimer, 1)
        state.busy = False
        for _ in range(200):
            story.update_calls(state, 1)
        self.assertEqual(events, list(story.CALL_ORDER) + ["player"] * 3)

    def test_letter_depends_on_play_order_and_scores(self):
        team = ["ahong", "ajuan", "ayan", "ahao", "arui", "ahai"]
        flags = ["met.guoaunt", "met.actor", "met.teafarmer"] + [f"ate.{i}" for i in range(10)]
        letter = json.loads(story.essay_json(json.dumps([team, flags, {"cards": 20, "band": 3}])))
        self.assertEqual((letter["first"], letter["last"]), ("ajuan", "ahai"))
        self.assertEqual(letter["memories"][:2], ["band.3", "cards.20"])
        self.assertEqual(letter["food"], "many")
        self.assertEqual(letter["people"], ["actor", "teafarmer"])


if __name__ == "__main__":
    unittest.main()
