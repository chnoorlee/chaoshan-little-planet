# Building the Python demo

From the repository root, run the tests and export to a fresh directory.

```powershell
python -B -X utf8 -m unittest discover -s python-game
python -B -X utf8 python-game/mobile/build_site.py _build/demo
python -m http.server 8080 --bind 127.0.0.1 --directory _build/demo/public
```

Open `http://127.0.0.1:8080/?lang=zh` or `/?lang=en`. Use the export directory containing `vercel.json` and `public/` as the Vercel project root. Keep the existing domain so browser saves remain available.

The exporter verifies the checkout, applies the shared Python startup changes and bundles the characters. Touch devices request one character pack. Higher-memory desktop browsers request both. The individual files provide a fallback if streaming decompression fails. The interpreter, packs and scene assets use content hashes for caching.

After changing the runtime or gameplay imports, verify loading, dialogue and movement in a fresh browser. The web export uses a reduced standard library for the pinned interpreter and recognized gameplay imports. The desktop launcher uses the complete library.
