"""Load only files pinned to the supported build. Never extract the supplied ZIP."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
from urllib.request import urlopen
import zipfile

HERE = Path(__file__).resolve().parent
FROZEN = getattr(sys, "frozen", False)
APP = Path(sys.executable).resolve().parent if FROZEN else HERE
CACHE = Path(os.environ.get("LOCALAPPDATA") or Path.home() / ".cache") / "ChaoshanPlanet" / "v1"
REV = "da438c5f8b275d547d62e0dabb843e4be344f698"
REPO = "chnoorlee/chaoshan-little-planet"
URLS = {
    "game": f"https://codeload.github.com/{REPO}/zip/{REV}",
    "runtime": f"https://github.com/{REPO}/releases/download/python-v1.0.0/Planet-Python-Runtime-1.0.0.zip",
}
LIMIT = 64 * 1024 * 1024
MANIFEST = json.loads((HERE / "resources.json").read_text("utf-8"))


def checked(name, data, allowed):
    """A few text assets have separate known Git LF and Windows CRLF hashes."""
    digest = hashlib.sha256(data).hexdigest()
    if (len(data), digest) not in zip(allowed[::2], allowed[1::2]):
        raise ValueError(f"资源版本不匹配 / Unexpected file: {name}")
    return data


def read_archive(path, kind):
    if path.stat().st_size > LIMIT:
        raise ValueError("请选择小于 64 MiB 的原始 ZIP。")
    with zipfile.ZipFile(path) as archive:
        first = "index.html" if kind == "game" else "pyodide.mjs"
        roots = [n[:-len(first)] for n in archive.namelist()
                 if n == first or (n.endswith("/" + first) and n.count("/") == 1)]
        if len(roots) != 1:
            raise ValueError("未找到对应版本的资源入口，请选择原始 ZIP。")
        result = {}
        for name, allowed in MANIFEST[kind].items():
            try:
                item = archive.getinfo(roots[0] + name)
            except KeyError as err:
                raise ValueError(f"缺少资源 / Missing file: {name}") from err
            if item.file_size not in allowed[::2]:
                raise ValueError(f"资源版本不匹配 / Unexpected size: {name}")
            result[name] = checked(name, archive.read(item), allowed)
    return result


def _bundled(kind):
    if kind == "game":
        paths = [APP / "test_local.zip"]
        if not FROZEN:
            paths += [HERE.parent / "test_local.zip", HERE.parent / "chaoshan-little-planet" / "test_local.zip"]
        for path in paths:
            if path.is_file():
                return read_archive(path, kind)
        root = HERE.parent
        in_tree = not FROZEN and (root / "index.html").is_file() and (root / "gamejam").is_dir()
    else:
        root = HERE / "runtime"
        in_tree = (root / "pyodide.asm.wasm").is_file()
    if in_tree:
        return {name: checked(name, (root / name).read_bytes(), allowed)
                for name, allowed in MANIFEST[kind].items()}
    raise FileNotFoundError(kind)


def local_files(kind):
    """A rejected local file must not hide a verified import."""
    try:
        return _bundled(kind)
    except (OSError, ValueError, zipfile.BadZipFile) as problem:
        cached = CACHE / (kind + ".zip")
        if cached.is_file():
            try:
                return read_archive(cached, kind)
            except (OSError, ValueError, zipfile.BadZipFile) as cached_problem:
                problem = cached_problem
        raise FileNotFoundError(
            f"没有可用的 {kind} 资源 ({problem})。请启动 launcher.pyw 或运行 python game.py --prepare。"
        ) from problem


def install(kind, source=None):
    """Verify a local import or download first, then replace only this app's cache."""
    CACHE.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=CACHE) as work:
        file = Path(work) / "download.zip"
        if source:
            if Path(source).stat().st_size > LIMIT:
                raise ValueError("文件太大，请选择原始 ZIP。")
            shutil.copyfile(source, file)
        else:
            with urlopen(URLS[kind], timeout=45) as response, file.open("wb") as out:
                while chunk := response.read(256 * 1024):
                    if out.tell() + len(chunk) > LIMIT:
                        raise ValueError("下载文件超过 64 MiB。")
                    out.write(chunk)
        data = read_archive(file, kind)
        file.replace(CACHE / (kind + ".zip"))
        return data


def resolve(kind, download=False):
    try:
        return local_files(kind)
    except FileNotFoundError:
        if not download:
            raise
        return install(kind)
