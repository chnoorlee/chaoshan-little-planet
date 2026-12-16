"""Local host for the Python gameplay port and the unmodified HTML edition."""
import argparse
import hashlib
import mimetypes
import os
from pathlib import Path
import shutil
import subprocess
import threading
import webbrowser
import sys
from zipfile import BadZipFile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, unquote

import field_patch
import motion_patch
import progress_patch
import story_patch
import resources

HERE = Path(__file__).resolve().parent
BUNDLE = "assets/index-pgfQKboG.js"
KNOWN_BUILDS = {
    "752a33b70eee577b47dc76974198849f3490536c17094ecd67af2105331222b8",  # Original archive
    "2fc71db07aff18fd506f517ffec585b2b46024e32137aec4bd5a12445e568641",  # Updated web credits
}
SOURCES = ("motion", "progress", "story", "festival", "field")
PORT = {"html": 18762, "python": 18763}
TYPES = {".js": "text/javascript", ".mjs": "text/javascript", ".wasm": "application/wasm",
         ".py": "text/plain", ".glb": "model/gltf-binary", ".gz": "application/octet-stream",
         ".webp": "image/webp", ".css": "text/css", ".json": "application/json"}


def original_files():
    return resources.local_files("game")


def python_files(original):
    files = original.copy()
    if hashlib.sha256(files.get(BUNDLE, b"")).hexdigest() not in KNOWN_BUILDS:
        raise ValueError("游戏构建与移植版本不匹配。请使用原始 test_local.zip。")
    source = files[BUNDLE].decode("utf8")
    for module in (motion_patch, story_patch, progress_patch, field_patch):
        source = module.patch(source)
    boot = (HERE / "boot.js").read_text("utf8")
    bridge = "\n".join((HERE / f"{key}_bridge.js").read_text("utf8") for key in ("motion", "story"))
    entry = "tB().catch"
    if source.count(entry) != 1:
        raise ValueError("找不到游戏入口。")
    # Injection is in memory only. No change to the assets in the ZIP or the checkout.
    source = source.replace(entry, "\n" + bridge + "\n" + entry)
    files[BUNDLE] = (boot + "\n" + source).encode("utf8")
    for name in SOURCES:
        files[f"logic/{name}.py"] = (HERE / f"{name}.py").read_bytes()
    runtime = resources.local_files("runtime")
    for name in ["pyodide.mjs", "pyodide.asm.js", "pyodide.asm.wasm",
                 "pyodide-lock.json", "python_stdlib.zip"]:
        files["runtime/" + name] = runtime[name]
    return files


class GameRequest(BaseHTTPRequestHandler):
    """Only the fixed asset dictionary is visible to the embedded browser."""
    def serve(self, body):
        key = unquote(urlsplit(self.path).path).lstrip("/") or "index.html"
        data = self.server.files.get(key)
        if data is None:
            self.send_error(404)
            return
        suffix = Path(key).suffix.lower()
        mime = TYPES.get(suffix) or mimetypes.guess_type(key)[0] or "application/octet-stream"
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if body:
            try:
                self.wfile.write(data)
            except (ConnectionError, TimeoutError):
                pass  # A browser can cancel requests when a scene is closed.

    def do_GET(self):
        self.serve(True)

    def do_HEAD(self):
        self.serve(False)

    def log_message(self, fmt, *args):
        pass


class Host(ThreadingHTTPServer):
    request_queue_size = 96
    allow_reuse_address = os.name != "nt"

    def __init__(self, edition="python", port=None, assets=None):
        if assets is None:
            assets = original_files()
        self.files = python_files(assets) if edition == "python" else assets
        super().__init__(("127.0.0.1", PORT[edition] if port is None else port), GameRequest)
        self.url = f"http://127.0.0.1:{self.server_port}/index.html?lang=zh"

    def start(self):
        threading.Thread(target=self.serve_forever, daemon=True).start()

    def stop(self):
        self.shutdown()
        self.server_close()


def open_window(url, desktop=True):
    if desktop and os.name == "nt":
        roots = [Path(os.environ[k]) for k in ("ProgramFiles(x86)", "ProgramFiles", "LOCALAPPDATA")
                 if k in os.environ]
        edge = next((p for p in (r / "Microsoft/Edge/Application/msedge.exe" for r in roots)
                     if p.is_file()), None)
        browser = edge or shutil.which("msedge.exe") or shutil.which("chrome.exe")
        if browser:
            subprocess.Popen([str(browser), "--app=" + url, "--window-size=1280,820", "--no-first-run"])
            return
    if not webbrowser.open_new_tab(url):
        raise OSError("请在浏览器打开 " + url)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", action="store_true", help="Run the original web build")
    parser.add_argument("--serve", action="store_true", help="Only start the local server")
    parser.add_argument("--port", type=int)
    parser.add_argument("--prepare", action="store_true", help="Fetch and verify missing game files and runtime, then exit")
    parser.add_argument("--import-zip", type=Path, help="Verify and cache a local copy of the original game ZIP")
    args = parser.parse_args()
    try:
        if args.import_zip:
            resources.install("game", args.import_zip)
        if args.prepare:
            for key in ("game", "runtime"):
                data = resources.resolve(key, download=True)
                print(f"Verified {len(data)} {key} files", flush=True)
            return
        host = Host("html" if args.html else "python", args.port)
    except (OSError, ValueError, BadZipFile) as exc:
        parser.error(str(exc))
    with host as server:
        if sys.stdout is not None:
            print(server.url, flush=True)
        if not args.serve:
            open_window(server.url, not args.html)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
