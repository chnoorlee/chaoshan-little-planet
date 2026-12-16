"""Use one looping copy of the supplied guzheng recording across the opening and game."""

# The early phone dialogue runs before the scene bundle is ready. Its gain node
# can be moved to the game's master bus even while the MP3 is still downloading.
PLAYER = r"""
function playRoaming(ctx, output, url) {
    const bus = ctx.createGain();
    bus.gain.value = .20;
    bus.connect(output);
    let pendingOrPlaying = false;
    async function load() {
        if (pendingOrPlaying || ctx.state === "closed") return;
        pendingOrPlaying = true;
        for (const delay of [0, 1000, 3000]) {
            if (delay) await new Promise(resolve => setTimeout(resolve, delay));
            if (ctx.state === "closed") return;
            const controller = new AbortController();
            const timeout = setTimeout(() => controller.abort(), 20000);
            try {
                const response = await fetch(url, {signal: controller.signal});
                if (!response.ok) throw new Error("HTTP " + response.status);
                const buffer = await ctx.decodeAudioData(await response.arrayBuffer());
                if (ctx.state === "closed") return;
                const source = ctx.createBufferSource();
                source.buffer = buffer;
                source.loop = true;
                source.connect(bus);
                source.start();
                return;
            } catch (error) {
                console.warn("Roaming soundtrack unavailable", error);
            } finally {
                clearTimeout(timeout);
            }
        }
        pendingOrPlaying = false;
    }
    load();
    return {bus, retry: load};
}
"""

_MIX = r"""
afternoonTrack(graph, dt, active) {
    if (!this.trackOut) {
        this.trackOut = playRoaming(graph.ctx, graph.master, this.trackUrl);
    }
    // Leave space for local musicians, dialogue and night ambience.
    const level = .40 * (active ? 1 : .68) * (1 - .55 * SL(this.musicDuck * 1.5));
    const volume = this.day > .85 ? level * .6 : level;
    this.trackOut.bus.gain.setTargetAtTime(volume, graph.ctx.currentTime, .35);
}
"""

_START = r"""
function retryMusic() {
    if (eB.enabled && !eB.engine.paused) eB.cues.trackOut?.retry();
}
window.addEventListener("online", retryMusic);

function startGameAudio() {
    eB.start();
    retryMusic();
    const graph = eB.engine.live();
    if (graph) eB.cues.afternoonTrack(graph, 0, false);
}

// The desktop Game Jam prologue has its own button before the title screen.
document.addEventListener("click", event => {
    if (!event.target.closest?.(".gj-begin") || !$.soundEnabled) return;
    startGameAudio();
});
"""


def patch(script: str) -> str:
    """Change only the music path, retaining the original master, FX and save settings."""
    start = script.index("afternoonTrack(e,t,n,r){")
    end = script.index("bicycleBell(e,t,n){", start)
    script = script[:start] + _MIX + script[end:]
    changes = (
        ("var OL=[110,170],kL=8,AL=.1,jL=", "var jL="),
        ("track=null;trackOut=null;trackRest=kL;", "trackOut=null;trackUrl;"),
        # Keep preloadSamples from fetching a second copy of the soundtrack.
        ("eB.registerSample(`music.summer`,e(`audio/guzheng-roaming.mp3`))",
         "eB.cues.trackUrl=e(`audio/guzheng-roaming.mp3`)"),
        ("eB.start(),eB.ui(`start`)", "startGameAudio(),eB.ui(`start`)"),
        ("$.onSound=e=>eB.setEnabled(e)", "$.onSound=e=>{eB.setEnabled(e);if(e)retryMusic()}"),
        ("()=>eB.setPaused(document.hidden)",
         "()=>{eB.setPaused(document.hidden);if(!document.hidden)retryMusic()}"),
        ("tB().catch(", _START + "\ntB().catch("),
    )
    for anchor, replacement in changes:
        if script.count(anchor) != 1:
            raise ValueError(f"Unexpected soundtrack code near {anchor!r}")
        script = script.replace(anchor, replacement)
    return PLAYER + script
