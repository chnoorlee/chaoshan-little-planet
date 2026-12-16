"""Regression checks for the two independent saves used by the game."""
import json
import unittest

from progress import Pose, Progress


MEMBERS = ("ahong", "ahao", "ayan", "ahai", "ajuan", "arui")

# 新玩家和坏存档都从空进度开始，但只有坏存档会触发 invalid_save。
class JournalTests(unittest.TestCase):
    def test_empty_and_invalid_are_distinct(self):
        self.assertFalse(Progress().invalid_save)
        for raw in ("{", "null", "[]", '{"version":2,"recruited":[]}', '{"version":1}'):
            with self.subTest(raw=raw):
                game = Progress(raw, MEMBERS)
                self.assertTrue(game.invalid_save)
                self.assertEqual(game.state, Progress().state)

    def test_load_filters_unknown_people_and_bad_scores(self):
        raw = json.dumps({
            "version": 2, "recruited": ["ahong", "ahao", "ahong", {}, "visitor"],
            "found": ["arui", None, "ayan"], "flags": ["intro", 2, "intro"],
            "scores": {"cards": 21, "seekSeconds": 1.2, "band": True,
                       "firstFound": "arui", "lastFound": "visitor"},
            "nickname": "123456𠮷89", "fullname": False,
        })
        data = Progress(raw, MEMBERS).state
        self.assertEqual(data["recruited"], ["ahong", "ahao"])
        self.assertEqual(data["found"], ["arui", "ayan"])
        self.assertEqual(data["flags"], ["intro", "intro"])
        self.assertEqual(data["scores"], {"cards": 21, "seekSeconds": 1.2, "firstFound": "arui"})
        self.assertEqual(data["nickname"], "123456𠮷")
        self.assertEqual(data["fullname"], "")

    def test_journal_entry_caps_after_deduplication(self):
        values = ["", None, 3, "x" * 64, "A", "A", "B"] + list(map(str, range(500)))
        data = Progress(json.dumps({"version": 2, "flags": [], "recruited": [],
                                    "things": values, "seen": values}), MEMBERS).state
        self.assertEqual(data["things"][:2], ["A", "B"])
        self.assertEqual(len(data["things"]), 200)
        self.assertEqual(len(data["seen"]), 400)
    # 先招募再重复招募，随后把进度存成字符串、重新读取，检查名单和成绩有没有变。
    def test_full_party_and_discovery_order_survive_reload(self):
        game = Progress()
        self.assertTrue(game.flag("intro"))
        self.assertFalse(game.flag("intro"))
        self.assertFalse(game.unflag("home"))
        self.assertTrue(game.unflag("intro"))
        for member in MEMBERS:
            self.assertTrue(game.recruit(member))
            self.assertFalse(game.recruit(member))
        for member in reversed(MEMBERS):
            self.assertTrue(game.find(member))
        self.assertFalse(game.find(MEMBERS[-1]))
        game.score("cards", 20)
        game.score("band", 3)
        for add in (game.visit, game.earn, game.collect):
            self.assertTrue(add("tea"))
            self.assertFalse(add("tea"))
        self.assertTrue(game.mark_seen(["thing:tea", "badge:tea"]))
        self.assertFalse(game.mark_seen(["thing:tea"]))
        saved = Progress(game.dumps(), MEMBERS).state
        self.assertEqual(saved, game.state)
        self.assertEqual(saved["scores"]["firstFound"], MEMBERS[-1])
        self.assertEqual(saved["scores"]["lastFound"], MEMBERS[0])

    def test_restart_only_keeps_names(self):
        game = Progress()
        game.set_names("阿弟", "一二三四五六七八九")
        game.recruit("ahong")
        game.flag("intro")
        game.collect("tea")
        game.restart()
        self.assertEqual(game.state, dict(Progress().state, nickname="阿弟", fullname="一二三四五六七八"))


class PoseTests(unittest.TestCase):
    def test_version_one_upgrade(self):
        vectors = {"position": [0, 25.5, 0], "forward": [0, 0, 1]}
        pose = Pose(json.dumps(dict(vectors, version=1)))
        self.assertEqual(pose.state, {"version": 2, "introCompleted": True, "pose": vectors})

    def test_invalid_pose_starts_fresh(self):
        for forward in ([0, 0, 0], [1, 1], [11, 0, 0], [True, 0, 0], [None, 0, 1]):
            raw = json.dumps({"version": 2, "introCompleted": True,
                              "pose": {"position": [0, 0, 1], "forward": forward}})
            with self.subTest(forward=forward):
                self.assertEqual(Pose(raw).state, Pose().state)
        self.assertEqual(Pose('{"version":2,"introCompleted":true}').state, Pose().state)
    # 存档后改动原来的坐标列表，已经保存的位置应该保持不变。
    def test_pose_is_copied_saved_and_reset(self):
        position = [3.5, 1.2, 0]
        game = Pose()
        game.complete_intro()
        self.assertEqual(Pose(game.dumps()).state, game.state)
        game.save_pose(position, [0, 0, -1])
        position[0] = 0
        self.assertEqual(Pose(game.dumps()).state["pose"]["position"][0], 3.5)
        game.restart()
        self.assertEqual(game.state, Pose().state)


if __name__ == "__main__":
    unittest.main()
