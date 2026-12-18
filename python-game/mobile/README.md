# Building the Python demo

From the repository root, export the demo to a fresh directory and start a local server.

```powershell
python -B -X utf8 python-game/mobile/build_site.py _build/demo
python serve.py 8080 _build/demo/public
```

Open `http://127.0.0.1:8080/` with one of these query strings. Use `lang=en` for English.

| Entry | Query string | Game page |
| --- | --- | --- |
| [README and QR code](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&spawn=1&lang=zh) | `?engine=js&compat=1&lite=1&spawn=1&lang=zh` | `touch.html` |
| [Resume at saved position](https://chaoshan-play.vercel.app/?engine=js&compat=1&lite=1&lang=zh) | `?engine=js&compat=1&lite=1&lang=zh` | `touch.html` |
| [Python demo](https://chaoshan-play.vercel.app/?engine=python&lang=zh) | `?engine=python&lang=zh` | `play.html` |

Without an explicit engine, the [entry page](landscape.html#L106-L110) selects JavaScript on iOS and Python elsewhere. Use the export directory containing `vercel.json` and `public/` as the Vercel project root. Keep the existing domain so browser saves remain available.

The exporter verifies the checkout, applies the shared Python startup changes and bundles the characters. Touch devices request one character pack. Higher-memory desktop browsers request both. The individual files provide a fallback if streaming decompression fails. The interpreter, packs and scene assets use content hashes for caching.

After changing the runtime or gameplay imports, verify loading, dialogue and movement in a fresh browser. The web export uses a reduced standard library for the pinned interpreter and recognized gameplay imports. The desktop launcher uses the complete library.

### Mobile graphics recovery

The README and QR code already include `spawn=1`. Continuing with this parameter starts at the village entrance with the saved journal and team. To try restoring the saved position, omit `spawn=1` before starting the game in the same browser on the same site.

iPhones and iPads start in single-pass mode. If the controls appear over a blank scene, the game recenters the camera and can retry once with the other renderer. It skips automatic gameplay reloads when it cannot persist the session.

After deploying, scan the QR code on a phone. Advance the dialogue, check that the village is visible behind the joystick, rotate the phone, walk, and reopen the save.
