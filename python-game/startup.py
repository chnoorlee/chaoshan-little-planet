"""Prepare the Python edition without changing the supplied web game."""
import hashlib


RUNTIME_FILES = ("pyodide.mjs", "pyodide.asm.js", "pyodide.asm.wasm",
                 "pyodide-lock.json", "python_stdlib.zip")


def replace_once(data, anchor, replacement):
    if data.count(anchor) != 1:
        raise ValueError(f"Unexpected startup code near {anchor!r}")
    return data.replace(anchor, replacement)


def prepare_shaders(script: str) -> str:
    """Simplify the fully revealed scene and compile for its actual framebuffer."""
    # In this scene the entire planet is visible from the start. All sixteen
    # radii remain zero, so the reveal shader always yields (1, 0, 0).
    flags = ("lm.uForceAlive.value=1,lm.uGlobalLife.value=1",
             "uRevealRadius:{value:Array(16).fill(0)}", "uRevealGlow:{value:Array(16).fill(0)}")
    if (all(script.count(flag) == 1 for flag in flags)
            and script.count("uForceAlive") == 5
            and script.count("uRevealRadius") == script.count("uRevealGlow") == 3):
        start = script.index("vec3 revivalDetail(vec3 worldPosition) {")
        end = script.index("// x: aliveness", start)
        script = (script[:start] + "vec3 revivalDetail(vec3 worldPosition) { "
                  "return vec3(1.0, 0.0, 0.0); }\n  " + script[end:])

    # Three.js specializes programs for the active render target. Compile for
    # the scene's actual offscreen target so rendering doesn't link them twice.
    render = "return{refresh(){a(t)},setWaterWanted"
    compile_scene = "await i.compileAsync(r,c)"
    if script.count(render) != 1 or script.count(compile_scene) != 1:
        raise ValueError("Check the scene render target before updating the game build")
    # compileAsync submits the programs synchronously. Restore the previous
    # target before waiting, as the phone may resize during compilation.
    warm = ("return{warm(){const previous=e.getRenderTarget();"
            "try{e.setRenderTarget(o);return e.compileAsync(t,n)}"
            "finally{e.setRenderTarget(previous)}},refresh(){a(t)},setWaterWanted")
    return script.replace(render, warm).replace(compile_scene, "await P.warm()")


def prepare(files, bundle, runtime):
    # The player constructor calls motion.reset_player. Everything before it
    # (models, WebGL, terrain and ambience) can run while Python is starting.
    script = prepare_shaders(files[bundle].decode("utf8"))
    # A failed launch already offers a retry. Do not show a network warning later.
    script = replace_once(script, "e.querySelector(`.load-slow`)",
                          "e.querySelector(`.load-slow,.retry-load:not([hidden])`)")
    failure = "tB().catch(e=>{console.error(e)"
    script = replace_once(script, failure, failure + ",showStartupFailure()")
    player = "let g=new lN(d,d.spawnNormal.clone(),h);"
    files[bundle] = replace_once(script, player, "await connectPython();" + player).encode("utf8")

    # Keep the runtime together. Even a change to just the stdlib invalidates
    # the group, so the browser cannot mix versions of CPython and its modules.
    digest = hashlib.sha256()
    for name in RUNTIME_FILES:
        digest.update(hashlib.sha256(runtime[name]).digest())
    root = f"static/{digest.hexdigest()[:20]}/runtime/"
    for name in RUNTIME_FILES:
        files[root + name] = runtime[name]

    hints = f"""
    <link rel="modulepreload" id="python-runtime" href="/{root}pyodide.mjs">
    <link rel="preload" as="fetch" href="/{root}pyodide.asm.wasm" crossorigin>
    <link rel="preload" as="fetch" href="/{root}python_stdlib.zip" crossorigin>
    <link rel="modulepreload" href="/{root}pyodide.asm.js">
    <link rel="preload" as="fetch" href="/{root}pyodide-lock.json" crossorigin>
    <link rel="preload" as="fetch" href="./textures/world-atlas.webp" crossorigin>
    """
    entry = b'<script type="module" crossorigin src="./' + bundle.encode()
    files["index.html"] = replace_once(files["index.html"], entry, hints.encode() + entry)

    # The prologue sits above the loading screen. Crossfade them when the
    # first render completes, keeping the original session and skip settings.
    theme = "gamejam/theme.js"
    intro = replace_once(files[theme], b"setTimeout(reveal, 900);", b"reveal();")
    intro = replace_once(intro, b"setTimeout(reveal, 600);", b"reveal();")
    # Older verified archives expose a debug API at the end of the theme.
    intro, legacy, _ = intro.partition("  // 便于自动化测试 / 手动调试".encode())
    if legacy:
        intro = intro.rstrip() + b"\n})();\n"
    # Never cover a slow first frame or hide the retry button with the intro.
    files[theme] = replace_once(intro, b"setTimeout(reveal, 20000);", b"")
