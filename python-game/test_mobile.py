"""Check the exported demo using only the assets from this checkout."""
import gzip
from io import BytesIO
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.parse import urljoin, urlsplit
from zipfile import ZipFile

import game
from mobile import build_site


class MobileExportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with TemporaryDirectory() as empty, patch.object(game.resources, "CACHE", Path(empty)):
            cls.files = dict(build_site.export_files())

    def test_first_response_includes_the_playable_opening(self):
        shell = self.files["index.html"]
        self.assertLess(len(gzip.compress(shell)), 64 * 1024)
        html = shell.decode()
        self.assertEqual(html.count("data:image/webp;base64,"), 2)
        self.assertLess(html.index("start.onclick"), html.index("data:image/webp;base64,"))
        lines = json.loads(re.search(r"const lines = (.+);", html)[1])
        for lang, nick in (("zh", "阿弟"), ("en", "A-di")):
            with self.subTest(lang=lang):
                opening = lines[lang]
                self.assertIn(nick, opening["text"][0])
                self.assertEqual(len(opening["text"]), 6)
                self.assertEqual(opening["word"], "食未·ziah8 bhuê7")
                original = "〔" + opening["word"] + "〕" + "|".join(opening["text"][2:])
                self.assertIn(original, self.files[game.BUNDLE].decode())
        self.assertIn("audio/words/ziahbhue.mp3", self.files)

    def test_opening_requires_both_translations(self):
        source = self.files[game.BUNDLE].decode().replace('"intro.mom":', '"removed":', 1)
        with self.assertRaisesRegex(ValueError, "intro.mom"):
            build_site.opening_page(source)

    def test_mobile_stdlib_keeps_original_modules(self):
        original = game.resources.local_files("runtime")["python_stdlib.zip"]
        (packed,) = [data for key, data in self.files.items() if key.endswith("/python_stdlib.zip")]
        self.assertLess(len(packed), len(original) // 2)
        with ZipFile(BytesIO(original)) as full, ZipFile(BytesIO(packed)) as small:
            for name in ("_pyodide/__init__.py", "pyodide/webloop.py", "encodings/utf_8.py",
                         "asyncio/__init__.py", "json/__init__.py"):
                self.assertIn(name, small.namelist())
            for name in small.namelist():
                self.assertEqual(small.read(name), full.read(name), name)

    def test_mobile_stdlib_falls_back_for_runtime_or_import_changes(self):
        self.assertEqual(build_site.mobile_stdlib(b"new runtime"), b"new runtime")
        original = game.resources.local_files("runtime")["python_stdlib.zip"]
        with TemporaryDirectory() as tmp, patch.object(game, "HERE", Path(tmp)), \
                patch.object(game, "SOURCES", ("motion",)):
            for statement in ("import fractions", "from fractions import Fraction"):
                with self.subTest(statement=statement):
                    (game.HERE / "motion.py").write_text(statement, encoding="utf8")
                    self.assertEqual(build_site.mobile_stdlib(original), original)

    def test_character_packs_round_trip(self):
        # Read the actual offsets sent to the browser, including the phone split.
        script = self.files[game.BUNDLE].decode()
        fields = dict(re.findall(r"^const hero(Urls|Index) = (.+);$", script, re.MULTILINE))
        urls = json.loads(fields["Urls"])
        index = json.loads(fields["Index"])
        self.assertEqual(len(set(urls)), 2)
        packs = [gzip.decompress(self.files[url.lstrip("/")]) for url in urls]
        models = {f"./models/{p.name}": p for p in (game.HERE.parent / "models").glob("hero-*.bin.gz")}
        self.assertEqual(len(index), 64)
        self.assertEqual(index.keys(), models.keys())
        phone = {key for key, (group, _, _) in index.items() if group == 0}
        self.assertEqual(len(phone), 39)
        leads = {"player", "ahong", "ahao", "ayan", "ahai", "ajuan", "arui"}
        self.assertEqual(phone, {key for key in models if key.endswith("-lo.bin.gz")}
                         | {f"./models/hero-{name}.bin.gz" for name in leads})
        for key, (group, start, end) in index.items():
            with self.subTest(model=key):
                original = models[key].read_bytes()
                self.assertEqual(packs[group][start:end], original)
                self.assertEqual(self.files[key[2:]], original)

    def test_local_preloads_scripts_and_credits_resolve(self):
        paths = set()
        for page, data in self.files.items():
            if not page.endswith(".html"):
                continue
            for ref in re.findall(r'\b(?:src|href)="([^"]+)"', data.decode()):
                url = urlsplit(urljoin("/" + page, ref))
                if not url.netloc and not url.scheme:
                    paths.add(url.path.lstrip("/") or "index.html")
        required = {game.BUNDLE, "phone.js", "phone.css", "NOTICE.md",
                    "runtime/CPython-LICENSE.txt", "runtime/Pyodide-LICENSE.txt"}
        self.assertFalse(required - paths)
        self.assertFalse(paths - self.files.keys())
        for name in ("pyodide.mjs", "pyodide.asm.wasm", "python_stdlib.zip", "world-atlas.webp"):
            self.assertTrue(any(path.endswith("/" + name) for path in paths), name)


if __name__ == "__main__":
    unittest.main()
