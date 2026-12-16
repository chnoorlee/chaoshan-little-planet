"""The small tests exercise the same loader as the optional full game."""
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import zipfile

import resources

# 用临时目录和很小的测试文件模拟导入，避免影响玩家已有的资源。
class ResourceTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name)
        self.data = b'demo'
        manifest = {"game": {"index.html": [4, hashlib.sha256(self.data).hexdigest()]}}
        for name, value in [("MANIFEST", manifest), ("CACHE", self.path / "cache")]:
            change = patch.object(resources, name, value)
            change.start()
            self.addCleanup(change.stop)

    def make(self, name, value):
        path = self.path / "input.zip"
        with zipfile.ZipFile(path, "w") as stream:
            stream.writestr(name, value)
            stream.writestr("other.txt", "ignore")
        return path

    def test_flat_and_repository_zip(self):
        for name in ("index.html", "project-1/index.html"):
            data = resources.read_archive(self.make(name, self.data), "game")
            self.assertEqual(data, {"index.html": self.data})
    # 先导入正确的包，再导入长度一样但内容错误的包，检查上一个包能否继续使用。
    def test_failed_import_keeps_previous_copy(self):
        resources.install("game", self.make("index.html", self.data))
        with self.assertRaisesRegex(ValueError, "Unexpected file"):
            resources.install("game", self.make("index.html", b"nope"))
        result = resources.read_archive(resources.CACHE / "game.zip", "game")
        self.assertEqual(result["index.html"], self.data)

    def test_missing_entry(self):
        with self.assertRaises(ValueError):
            resources.read_archive(self.make("missing", self.data), "game")

    def test_good_import_survives_stale_local_copy(self):
        resources.install("game", self.make("index.html", self.data))
        self.make("index.html", b"nope").rename(self.path / "test_local.zip")
        with patch.object(resources, "APP", self.path):
            self.assertEqual(resources.local_files("game")["index.html"], self.data)


if __name__ == "__main__":
    unittest.main()
