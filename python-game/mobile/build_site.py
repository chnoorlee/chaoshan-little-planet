"""Build the touch-enabled Python demo from this checkout into DESTINATION/public."""
import argparse
import ast
import base64
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import zipfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import game
import music_patch
from startup import prepare_shaders, replace_once


def pack_characters(data):
    """Phones need all low-detail meshes and just the seven lead characters in full."""
    leads = {"player", "ahong", "ahao", "ayan", "ahai", "ajuan", "arui"}
    groups = [bytearray(), bytearray()]
    index = {}
    for name, content in sorted(data.items()):
        if not name.startswith("models/hero-") or not name.endswith(".bin.gz"):
            continue
        # Despite the original suffix, these are uncompressed PPL1 records.
        if not content.startswith(b"PPL1"):
            raise ValueError(f"Unexpected character format: {name}")
        hero = name[len("models/hero-"):-len(".bin.gz")]
        group = 0 if hero.endswith("-lo") or hero in leads else 1
        buf = groups[group]
        index["./" + name] = [group, len(buf), len(buf) + len(content)]
        buf.extend(content)
    urls = []
    for buf in groups:
        packed = gzip.compress(bytes(buf), compresslevel=6, mtime=0)
        path = f"static/{hashlib.sha256(packed).hexdigest()[:20]}/characters.bin.gz"
        data[path] = packed
        urls.append("/" + path)
    return urls, index


def prepare_scene(data, script, html):
    urls, index = pack_characters(data)
    loader = (HERE / "characters.js").read_text("utf8")
    loader = replace_once(loader, "PACK_URLS", json.dumps(urls))
    loader = replace_once(loader, "PACK_INDEX", json.dumps(index))
    script = replace_once(script, 'await th(e(`models/hero-', 'await readHero(e(`models/hero-')
    done = 'await Promise.all([ih(),Pp()])}finally{'
    script = replace_once(script, done, done + 'heroPacks.clear();')

    # Start the shared character pack before the main game module is parsed.
    # Older browsers use individual character files and must skip this download.
    entry = '<script type="module" crossorigin src="./' + game.BUNDLE
    preload = """<script>
    if (typeof DecompressionStream !== "undefined") {
      const pack = document.createElement("link");
      pack.rel = "preload";
      pack.as = "fetch";
      pack.crossOrigin = "anonymous";
      pack.href = %s;
      document.head.append(pack);
    }
    </script>
    """ % json.dumps(urls[0])
    html = replace_once(html, entry, preload + entry)

    # Start the gameplay modules and village models with the interpreter.
    models = sorted(k for k in data if k.startswith("models/hy/") and k.endswith(".glb"))
    models.append("models/dog.glb")
    early = [f"logic/{name}.py" for name in game.SOURCES if f"logic/{name}.py" in data] + models
    hints = ''.join(f'<link rel="preload" as="fetch" href="./{key}" crossorigin>\n' for key in early)
    html = replace_once(html, "</head>", hints + "</head>")

    # Fingerprint the assets referenced by both HTML preloads and the game's fetches.
    scene = models + sorted(k for k in data if k.startswith("ground/")) + ["textures/world-atlas.webp"]
    digest = hashlib.sha256()
    for name in scene:
        digest.update(name.encode())
        digest.update(hashlib.sha256(data[name]).digest())
    root = f"./static/{digest.hexdigest()[:20]}/"
    for key in scene:
        data[root[2:] + key] = data.pop(key)
    for prefix in ("ground/", "textures/world-atlas.webp", "models/hy/", "models/dog.glb"):
        html = html.replace("./" + prefix, root + prefix)
    script = replace_once(script, '${e.BASE_URL??`/`}ground/', root + "ground/")
    script = replace_once(script, './textures/world-atlas.webp', root + "textures/world-atlas.webp")
    script = replace_once(script, './models/hy/', root + "models/hy/")
    script = replace_once(script, 'e(`models/dog.glb`)', json.dumps(root + "models/dog.glb"))
    return loader + "\n" + script, html


def mobile_stdlib(archive: bytes) -> bytes:
    """Keep Pyodide's bootstrap dependencies and the modules used by this game."""
    # This list was measured with the pinned 0.28.3 runtime. Keep the full
    # library if a new interpreter or additional gameplay imports need review.
    if hashlib.sha256(archive).hexdigest() != "71fee17f88a6260ec8c9c7c063533ee59c021fdc88a1ce76247378d3c4a35f4c":
        return archive
    for name in game.SOURCES:
        tree = ast.parse((game.HERE / f"{name}.py").read_bytes())
        for node in ast.walk(tree):
            if isinstance(node, ast.Import) and any(n.name not in {"math", "json"} for n in node.names):
                return archive
            if isinstance(node, ast.ImportFrom) and (node.level or node.module not in {"math", "json"}):
                return archive

    packages = set("""
        _pyodide asyncio collections concurrent importlib json logging pathlib
        pyodide re zipfile
    """.split())
    modules = set("""
        __future__ _collections_abc _colorize _compression _opcode_metadata
        _sitebuiltins _threading_local _weakrefset abc ast base64 bisect bz2
        codecs contextlib contextvars copy copyreg dataclasses dis enum fnmatch
        functools genericpath glob hashlib heapq inspect io keyword linecache
        locale opcode operator os posixpath pprint queue random reprlib selectors
        shutil signal site socket stat string struct subprocess tempfile textwrap
        threading token tokenize traceback types typing warnings weakref zipimport
        encodings/__init__ encodings/aliases encodings/ascii encodings/latin_1
        encodings/utf_8 encodings/utf_8_sig encodings/utf_16 encodings/utf_16_le
        encodings/utf_16_be encodings/unicode_escape encodings/cp437
    """.split())
    output = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(archive)) as source, zipfile.ZipFile(output, "w") as dest:
        for info in source.infolist():
            path = info.filename
            if path.partition("/")[0] in packages or path.removesuffix(".py") in modules:
                dest.writestr(info, source.read(info), compresslevel=9)
    return output.getvalue()


def opening_page(script):
    """Embed the game's two opening calls and four dialogue lines in the first response."""
    lines = {"zh": {}, "en": {}}
    for key in ("name.ahong", "name.mom", "intro.call", "intro.mom", "ahong.intro"):
        values = re.findall(r'"' + re.escape(key) + r'":`([^`]+)`', script)
        if len(values) != 2:
            raise ValueError(f"Check the two translations for {key}")
        for lang, value in zip(lines, values):
            lines[lang][key] = value
    subtitle = re.search(r'subtitle:\{zh:`([^`]+)`,en:`([^`]+)`\}', script)
    if not subtitle:
        raise ValueError("Missing opening subtitle")
    for lang, title in zip(lines, subtitle.groups()):
        source = lines[lang]
        call = source["intro.call"].replace("{nick}", "A-di" if lang == "en" else "阿弟")
        dialogue = source["ahong.intro"].split("|")
        word = re.match(r"〔(食未·[^〕]+)〕", dialogue[0])
        if not word or len(dialogue) != 4:
            raise ValueError("Check Ahong's greeting")
        dialogue[0] = dialogue[0][word.end():]
        lines[lang] = dict(subtitle=title, ahong=source["name.ahong"], mom=source["name.mom"],
                           word=word[1], text=[call, source["intro.mom"], *dialogue])
    text = json.dumps(lines, ensure_ascii=False).replace("<", r"\u003c")
    shell = (HERE / "landscape.html").read_text("utf8")
    js = replace_once((HERE / "opening.js").read_text("utf8"), "INTRO_LINES", text)
    shell = replace_once(shell, "/* OPENING_JS */", music_patch.PLAYER + js)
    shell = replace_once(shell, "/* OPENING_CSS */", (HERE / "opening.css").read_text("utf8"))
    for name in ("planet", "ahong"):
        image = base64.b64encode((HERE / f"{name}.webp").read_bytes()).decode("ascii")
        shell = replace_once(shell, name.upper() + "_WEBP", image)
    return shell.encode()


def connect_opening(script):
    """Use the original recruitment callback once both the story and scene are ready."""
    ready = 'dispatchEvent(new Event(`chaoshan:ready`))'
    script = replace_once(script, ready, ready + """,
        window.frameElement?.opening?.ready(jF, () => {
            if (!$.ready || $.started || E.hasProgress || E.invalidSave || le.phase !== "intro") return;
            // A different tab may have started a game since the journal was read.
            try {
                if (E.storage?.getItem("chaoshan:story:v1")) return location.reload();
            } catch { /* Storage blocked. Continue without persistence. */ }
            le.readOpening = true;
            $.onStart();
        })""")
    script = replace_once(script, "eB=new aR;", """eB=new aR({
        createContext: () => window.frameElement?.opening?.audioContext() ??
            new (zL())({latencyHint:"interactive"})
    });""")
    # Move the opening bus only once the game's master gain actually exists.
    script = replace_once(script, "eB.start();", """eB.start();
    const mixer = eB.engine.graph;
    if (mixer && window.frameElement?.opening?.transferMusic(mixer, eB.cues)) {
        // The context belongs to the outer document and survives a frame reload.
        addEventListener("pagehide", event => {
            if (!event.persisted) mixer.ctx.close().catch(() => {});
        });
    }""")
    script = replace_once(script, "_.arrive(),d.setView(", "_.arrive(le.readOpening ? .2 : 2.5),d.setView(")
    callback = "()=>{this.progress.flag(`intro`),this.recruit(`ahong`),this.after(4,()=>t.vanish())}"
    script = replace_once(script, "this.say(`ahong`,`ahong.intro`," + callback + ")",
                          "this.say(`ahong`,`ahong.intro`,completeIntro)")
    intro = "playIntro(){this.busy=!0;let e=this.r(`ahong`),t=this.r(`mom`);"
    return replace_once(script, intro, intro + "const completeIntro=" + callback + """;
        if (this.readOpening) {
            this.readOpening = false;
            this.busy = false;
            const {word} = qp($F("ahong.intro")[0]);
            if (word) Jp(word);
            this.progress.flag("seen:ahong.intro");
            completeIntro();
            return;
        }
    """)


def mobile_bundle(script):
    # Keep keyboard prompts when a classmate opens the same link on a laptop.
    pixel = "||0,s=o||Math.min(devicePixelRatio,"
    if script.count(pixel) != 1:
        raise ValueError("Check the renderer for this version")
    script = script.replace(pixel, "||(phonePlay?1:0),s=o||Math.min(devicePixelRatio,")
    # Both the ink pass and EffectComposer must use a renderable pixel format.
    # The pinned Three.js bundle aliases UnsignedByteType as d and HalfFloatType as v.
    if "d=1009," not in script or "v=1016," not in script:
        raise ValueError("Check Three.js texture constants")
    for anchor in ("count:2,depthBuffer:!0,type:v,samples:0",
                   "this._height*this._pixelRatio,{type:v}"):
        script = replace_once(script, anchor, anchor.replace("type:v", "type:scenePixelType(e)"))
    script = replace_once(script, "P=await yR(i,r,c)",
                          "P=directMode?directScene(i,r,c):await yR(i,r,c)")
    # Keep the last complete frame available to the rotated iOS web view.
    script = replace_once(script, "powerPreference:`high-performance`,preserveDrawingBuffer:!1",
                          "powerPreference:`high-performance`,preserveDrawingBuffer:appleTouch&&directMode")
    # Leave space for the title card on the left. This is the title camera
    # only. The third-person view clears the offset when the player starts.
    script = replace_once(script, "c.aspect>=1&&e>760?c.setViewOffset(e,t,-Math.min(e*.16,240)",
                          "phonePlay&&c.aspect>=1.4?c.setViewOffset(e,t,-e*.22,0,e,t):"
                          "c.aspect>=1&&e>760?c.setViewOffset(e,t,-Math.min(e*.16,240)")
    script = replace_once(script, "c.aspect<.8?4.3:c.aspect>=1&&e>760?",
                          "phonePlay&&c.aspect>=1.4?Math.max(3.55,6.45/c.aspect):"
                          "c.aspect<.8?4.3:c.aspect>=1&&e>760?")
    script = replace_once(script, "P.render(0),i.getContext().finish(),",
                          "P.render(0),i.getContext().finish();if(!hasScene(i))return recoverGraphics(false);")
    # A manual recovery link may bypass a bad saved position. The journal
    # (quests, team and collectibles) is restored by We in both cases.
    script = replace_once(script, "c.clearViewOffset(),We(!0),$.setStarted()",
                          'c.clearViewOffset(),We(graphicsParams.get("spawn")!=="1"),$.setStarted()')
    # Reuse the exact outdoor spawn and collision checks without replaying
    # quest restoration or recruiting characters for a second time.
    script = replace_once(script, "function We(e){g.reset(d.spawnNormal);",
                          "function placePlayer(e){g.reset(d.spawnNormal);")
    team = "w.reset(g.position,g.normal,g.forward),le.restore(),_.reset(g)"
    script = replace_once(script, team, "}function We(e){placePlayer(e);" + team)
    # The title and the village use different cameras. Check actual gameplay
    # after the camera handoff and exclude cutscenes, menus and the map.
    frame = "function Wt(e){if(i.getContext().isContextLost())"
    script = replace_once(script, frame, """
        function recoverPlayer(pos, forward) {
            if (!pos) {
                placePlayer(false);
                _.setInterior(false, undefined, true);
                _.reset(g);
                f.reset(g.renderNormal, g.renderForward);
                Ne.reset(g.renderPosition, g.renderNormal, Fe);
            } else He(pos, forward, !!pD()?.inside(pos));
            w.reset(g.position, g.normal, g.forward);
        }
        const village = phonePlay || appleTouch ? watchVillage(i, g, c, _, pD, recoverPlayer, () => {
            Re();
            return E.persistenceAvailable && D.persistenceAvailable && E.hasProgress;
        }, P.simplify ? () => {
            P.simplify();
            recoverPlayer(null);
        } : null) : null;
        if (graphicsParams.has("graphicsRetry") && graphicsParams.get("resume") === "1" &&
            E.hasProgress && !E.invalidSave && !$.started) $.onStart();
    """ + frame)
    move = "g.update(n,a?Ut:{...$.input,jump:!1},_.forward)"
    # A touch can arrive while layout is changing during rotation.
    stick = "this.joystick.getBoundingClientRect(),n=t.width*.3"
    script = replace_once(script, stick, "this.joystick.getBoundingClientRect(),n=Math.max(1,t.width*.3)")
    script = replace_once(script, move, "(!Number.isFinite($.input.x)||!Number.isFinite($.input.y))"
                          "&&$.clearInput(),village?.checkPose()," + move + ",village?.checkPose()")
    render = "Pe.refresh(),P.render(n),"
    script = replace_once(script, render, render + "village?.afterFrame(j===`playing`&&"
                          "qe===`closed`&&!x.active&&!v&&!$.blocked&&!ze),")
    script = replace_once(script, "console.error(e),showStartupFailure()",
                          "console.error(e),/creating WebGL context/i.test(e.message)"
                          "?window.dispatchEvent(new Event('chaoshan:graphics-failed'))"
                          ":showStartupFailure()")
    # Some village props supply vertex colours but no normals for the toon shader.
    anchor = "let n=t;if(n&&!n.getAttribute(`color`))"
    script = replace_once(script, anchor, "let n=t;if(n&&!n.getAttribute(`normal`))"
                          "n.computeVertexNormals();if(n&&!n.getAttribute(`color`))")
    prompts = [
        ("走到他们跟前，按 E 喊一声。", "靠近伙伴，点「互动」打招呼。"),
        ("Walk up to them and press E to call.", "Get close and tap Interact."),
        ("站到他家窗户底下，按 E。", "站到他家窗下，点「互动」。"),
        ("Stand under his window and press E.", "Tap Interact under his window."),
        ("跟着灯笼走，到落鼓点按 E。", "跟着灯笼走，到落鼓点后轻触「互动」。"),
        ("Follow the lanterns, press E at each station.", "Follow the lanterns and tap Interact at each stop."),
    ]
    for original, replacement in prompts:
        value = f"`{original}`"
        if script.count(value) != 1:
            raise ValueError("Check touch prompt: " + original)
        script = script.replace(value, "(phonePlay?" + json.dumps(replacement, ensure_ascii=False) + ":" + value + ")")
    # Mini-games listen for pointerdown anywhere on their panel.
    def touch_hint(match):
        keyboard = match[0]
        touch = keyboard.replace("按 E ", "点屏幕").replace("按 E", "点屏幕")
        touch = touch.replace("红色那格", "目标区").replace("red square", "target zone")
        touch = touch.replace("press E", "tap the screen").replace("Press E", "Tap the screen")
        return "(phonePlay?" + touch + ":" + keyboard + ")"
    script = re.sub(r'(?<=\.hint":)\x60[^\x60\r\n]*(?:按 E|[Pp]ress E)[^\x60\r\n]*\x60', touch_hint, script)
    return (HERE / "render.js").read_text("utf8") + "\n" + connect_opening(script)


def checkout_files():
    """Use the checked-in credits even when an older test_local.zip is present."""
    root = game.HERE.parent
    return {
        name: game.resources.checked(name, (root / name).read_bytes(), allowed)
        for name, allowed in game.resources.MANIFEST["game"].items()
    }


def build_entry(data, bundle, edition):
    """Prepare the same models and controls for both game engines."""
    script = data[game.BUNDLE].decode()
    html = data["index.html"].decode()
    if bundle != game.BUNDLE:
        # Use the supplied JS rules on iOS. No Pyodide download or Python
        # proxies in the physics, navigation and camera update loop.
        script = prepare_shaders(music_patch.patch(script))
        html = replace_once(html, "</head>", '<link rel="preload" as="fetch" '
                            'href="./textures/world-atlas.webp" crossorigin>\n</head>')
        script = replace_once(script, "e.querySelector(`.load-slow`)",
                              "e.querySelector(`.load-slow,.retry-load:not([hidden])`)")
        failure = "tB().catch(e=>{console.error(e)"
        script = replace_once(script, failure, failure + ",showStartupFailure()")
        script += "\nfunction showStartupFailure(){ dispatchEvent(new Event('chaoshan:startup-failed')); }"
    script, html = prepare_scene(data, mobile_bundle(script), html)
    data[bundle] = script.encode()
    version = hashlib.sha256(data[bundle]).hexdigest()[:12]
    entry = re.escape(game.BUNDLE) + r'(?:\?v=[a-f0-9]+)?(?=")'
    html, count = re.subn(entry, f"{bundle}?v={version}", html)
    if count != 1:
        raise ValueError("Expected one game module in index.html")
    html = re.sub(r' +<[^\n]+gamejam/theme\.[^\n]+', '', html)
    html = html.replace('Game Jam Edition', edition).replace('</head>', """
    <meta name="robots" content="noindex,nofollow">
    <link rel="stylesheet" href="/phone.css">
    </head>""")
    html = html.replace('</body>', '<script src="/phone.js"></script></body>')
    for name in ("phone.css", "phone.js"):
        digest = hashlib.sha256(data[name]).hexdigest()[:12]
        html = replace_once(html, f'"/{name}"', f'"/{name}?v={digest}"')
    return html.encode()


def export_files():
    runtime = game.resources.local_files("runtime")
    runtime["python_stdlib.zip"] = mobile_stdlib(runtime["python_stdlib.zip"])
    source = checkout_files()
    for name in ("phone.css", "phone.js", "credits.html"):
        source[name] = (HERE / name).read_bytes()
    data = game.python_files(source, runtime=runtime)
    for name in ("CPython-LICENSE.txt", "Pyodide-LICENSE.txt"):
        data["runtime/" + name] = runtime[name]
    data['play.html'] = build_entry(data, game.BUNDLE, 'Python')
    touch_bundle = 'assets/index-touch.js'
    data['touch.html'] = build_entry(source, touch_bundle, 'Mobile')
    data[touch_bundle] = source[touch_bundle]
    data['index.html'] = opening_page(data[game.BUNDLE].decode())
    for name, content in data.items():
        if name.startswith('gamejam/') or name in {'sw.js', 'asset_manifest.txt'}:
            continue
        if name.startswith('assets/') and name.endswith('.css'):
            css = re.sub(r"\((width|height|aspect-ratio)([<>])=([^)]+)\)",
                         lambda m: "(" + ("max-" if m[2] == "<" else "min-") + m[1] + ":" + m[3] + ")",
                         content.decode())
            content = css.encode()
        yield name, content


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    root = parser.parse_args().destination.resolve()
    public = root / "public"
    contents = dict(export_files())
    extras = [p for p in public.rglob("*") if p.is_file() and p.relative_to(public).as_posix() not in contents]
    if extras:
        raise ValueError("Use a dedicated export directory without extra files")
    for name, content in contents.items():
        path = (public / name).resolve()
        if not path.is_relative_to(public):
            raise ValueError(name)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    (root / 'vercel.json').write_bytes((HERE / 'vercel.json').read_bytes())
    print(f"Exported {len(contents)} public files to {public}")


if __name__ == "__main__":
    main()
