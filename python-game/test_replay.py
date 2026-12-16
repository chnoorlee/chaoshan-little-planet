"""Tests use only local numeric samples and Python's standard library."""
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import field
import replay

# 每个 test_ 开头的方法都是一个独立例子。assertEqual(实际值, 期望值) 检查结果是否符合预期。
class ReplayTests(unittest.TestCase):
    def test_default_route_produces_the_printed_report_on_disk(self):
        with TemporaryDirectory() as tmp, redirect_stdout(StringIO()) as stream:
            output = Path(tmp) / "result.json"
            replay.main(["--output", str(output)])
            saved = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(saved, json.loads(stream.getvalue()))
            self.assertEqual(saved["queries"], 540)
            self.assertEqual(len(saved["last_targets"]), 6)
            self.assertLess(saved["binary_reads"], saved["linear_reads"])
            self.assertEqual(saved["max_position_error"], 0)
    # 先沿 x 走 2，再沿 y 走 2。队员沿原路退 1，目标就是 (2, 1, 1)，可以直接手算。
    def test_corner_has_an_independent_expected_target(self):
        route = [replay.Vector(point) for point in [(0, 0, 1), (2, 0, 1), (2, 2, 1)]]
        result = replay.compare(route, 1)
        self.assertEqual(result["last_targets"], [[2, 1, 1]])
        self.assertEqual(result["max_position_error"], 0)
    # 主角连续三帧没动，轨迹里应该只有一个点。
    def test_stationary_player_keeps_the_first_point(self):
        result = replay.compare([replay.Vector((1, 2, 3))] * 3, 6)
        self.assertEqual(result["trail_points"], 1)
        self.assertEqual(result["last_targets"], [[1, 2, 3]] * 6)
        self.assertEqual(result["linear_reads"], result["binary_reads"])

    def test_route_longer_than_history(self):
        route = [replay.Vector((i, 0, 1)) for i in range(field.HISTORY + 1)]
        result = replay.compare(route, 1)
        self.assertEqual(result["trail_points"], field.HISTORY)
        self.assertEqual(result["last_targets"], [[field.HISTORY - 1, 0, 1]])
    # 故意读错数据，检查程序能否指出出错的是第 2 帧。
    def test_bad_route_reports_the_frame(self):
        with self.assertRaisesRegex(ValueError, "frame 2"):
            replay.load_route(replay.DEFAULT_ROUTE.with_name("invalid.json"))

    def test_cli_refuses_bad_member_count_or_overwriting_input(self):
        with TemporaryDirectory() as tmp:
            sample = Path(tmp) / "input.json"
            sample.write_text("[[0,0,1]]", encoding="utf-8")
            for option in (["--members", "7"], ["--output", str(sample)]):
                with self.subTest(option=option), redirect_stderr(StringIO()):
                    with self.assertRaises(SystemExit) as exc:
                        replay.main(["--route", str(sample), *option])
                    self.assertEqual(exc.exception.code, 2)
                    self.assertEqual(sample.read_text(encoding="utf-8"), "[[0,0,1]]")


if __name__ == "__main__":
    unittest.main()
