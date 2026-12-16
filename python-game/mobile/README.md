# Building the Python demo

From the repository root, export the demo to a fresh directory and start a local server.

```powershell
python -B -X utf8 python-game/mobile/build_site.py _build/demo
python serve.py 8080 _build/demo/public
```

Open `http://127.0.0.1:8080/?lang=zh` or `/?lang=en`. Use the export directory containing `vercel.json` and `public/` as the Vercel project root. Keep the existing domain so browser saves remain available.

The exporter verifies the checkout, applies the shared Python startup changes and bundles the characters. Touch devices request one character pack. Higher-memory desktop browsers request both. The individual files provide a fallback if streaming decompression fails. The interpreter, packs and scene assets use content hashes for caching.

After changing the runtime or gameplay imports, verify loading, dialogue and movement in a fresh browser. The web export uses a reduced standard library for the pinned interpreter and recognized gameplay imports. The desktop launcher uses the complete library.

### Mobile graphics recovery

iPhones and iPads start in single-pass mode. The normal QR URL keeps the existing save. If the controls appear over a blank scene, the game recenters the camera and can retry once with the other renderer. It skips automatic gameplay reloads when it cannot persist the session. For manual recovery on the same browser, open `/?compat=1&spawn=1` and continue. This starts the player at the village entrance with the saved journal and team. Use the normal URL again on subsequent visits.

After deploying, scan the QR code on a phone. Advance the dialogue, check that the village is visible behind the joystick, rotate the phone, walk, and reopen the save.
