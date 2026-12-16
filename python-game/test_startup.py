"""Check the startup patch independently of a player's ZIP and cache."""
import re
import unittest
from urllib.request import urlopen

import game
import startup


class StartupTests(unittest.TestCase):
    def setUp(self):
        self.runtime = {key: key.encode() for key in startup.RUNTIME_FILES}
        self.original = {
            "index.html": b'<script type="module" crossorigin src="./game.js"></script>',
            "gamejam/theme.js": b"setTimeout(reveal, 600);setTimeout(reveal, 900);setTimeout(reveal, 20000);",
            "game.js": (b"e.querySelector(`.load-slow`);"
                        b"tB().catch(e=>{console.error(e)});return{refresh(){a(t)},setWaterWanted;await Promise.all([ih(),Pp()]);"
                        b"let g=new lN(d,d.spawnNormal.clone(),h);"
                        b"await i.compileAsync(r,c),P.render(0),i.getContext().finish()"),
        }

    def prepare(self):
        files = self.original.copy()
        startup.prepare(files, "game.js", self.runtime)
        return files

    def test_player_waits_for_python_and_first_frame_still_renders(self):
        files = self.prepare()
        script = files["game.js"]
        self.assertLess(script.index(b"ih()"), script.index(b"await connectPython();let g=new lN"))
        self.assertIn(b"await P.warm(),P.render(0),i.getContext().finish()", script)
        self.assertIn(b"finally{e.setRenderTarget(previous)}", script)
        self.assertNotIn(b"setTimeout(reveal", files["gamejam/theme.js"])

    def test_runtime_preloads_track_the_entire_version(self):
        before = self.prepare()
        self.runtime["python_stdlib.zip"] = b"changed"
        after = self.prepare()
        paths = set(re.findall(r'href="/(static/[^"]+)"', after["index.html"].decode()))
        self.assertEqual({p.split("/")[-1] for p in paths}, set(self.runtime))
        self.assertTrue(paths.isdisjoint(before))
        for path in paths:
            self.assertEqual(after[path], self.runtime[path.split("/")[-1]])

    def test_only_versioned_resources_can_be_reused(self):
        files = self.prepare()
        wasm = next(k for k in files if k.endswith(".wasm"))
        with game.Host("html", port=0, assets=files) as host:
            host.start()
            try:
                with urlopen(host.url, timeout=5) as page:
                    self.assertEqual(page.headers["Cache-Control"], "no-store")
                with urlopen(f"http://127.0.0.1:{host.server_port}/{wasm}", timeout=5) as asset:
                    self.assertIn("immutable", asset.headers["Cache-Control"])
                    self.assertEqual(asset.headers["Content-Type"], "application/wasm")
            finally:
                host.shutdown()

    def test_unsupported_player_anchor_is_rejected(self):
        self.original["game.js"] += b"let g=new lN(d,d.spawnNormal.clone(),h);"
        with self.assertRaisesRegex(ValueError, "spawnNormal"):
            self.prepare()


if __name__ == "__main__":
    unittest.main()
