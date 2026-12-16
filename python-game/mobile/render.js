// Inserted into the game module at build time. Use the same renderer and assets
// in both paths so switching graphics settings leaves the Python rules intact.
const phonePlay = matchMedia("(pointer: coarse)").matches;
const graphicsParams = new URLSearchParams(location.search);
const appleTouch = /iPhone|iPad|iPod/i.test(navigator.userAgent) ||
                   (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
// Prefer the single-pass path on iOS, including embedded WeChat browsers.
const directMode = graphicsParams.has("compat") ?
  graphicsParams.get("compat") === "1" : appleTouch;

function scenePixelType(renderer) {
  const floatColor = renderer.extensions.has("EXT_color_buffer_float") ||
                     renderer.extensions.has("EXT_color_buffer_half_float");
  return phonePlay || !floatColor ? d : v;
}

// Read the canvas immediately after rendering, without the HTML controls.
// The paper effect adds a little noise even when the entire village is missing.
function hasScene(renderer) {
  const gl = renderer.getContext();
  const width = gl.drawingBufferWidth;
  const height = gl.drawingBufferHeight;
  if (width < 32 || height < 32 || document.hidden || gl.isContextLost()) return true;
  const row = new Uint8Array(width * 4);
  let first;
  try {
    for (const fraction of [0.5, 0.3, 0.7]) {
      gl.readPixels(0, Math.floor(height * fraction), width, 1, gl.RGBA, gl.UNSIGNED_BYTE, row);
      // This canvas is opaque. An untouched buffer can mean readback is blocked.
      if (!row[3]) return true;
      first ??= row.slice(0, 3);
      for (let i = 0; i < row.length; i += 4) {
        if (Math.abs(row[i] - first[0]) > 20 || Math.abs(row[i+1] - first[1]) > 20 ||
            Math.abs(row[i+2] - first[2]) > 20) return true;
      }
    }
  } catch {
    // Browser privacy settings can forbid readback even on a working canvas.
    return true;
  }
  return false;
}

function recoverGraphics(resume, canReload = true) {
  if (!canReload || graphicsParams.has("graphicsRetry")) {
    window.dispatchEvent(new Event("chaoshan:graphics-failed"));
  } else {
    const next = new URL(location.href);
    next.searchParams.set("compat", directMode ? "0" : "1");
    next.searchParams.set("graphicsRetry", "1");
    if (resume) next.searchParams.set("resume", "1");
    location.replace(next);
  }
}

// Keep the last grounded pose in memory. A broken physics vector must be
// caught before Python steps the body or passes a bad position to navigation.
function watchVillage(renderer, player, camera, view, home, restore, save) {
  const position = player.position.clone();
  const forward = player.forward.clone();
  let checkpoint = false;
  let nextCheck = 0;
  let blanks = 0;
  const unit = v => Math.abs(v.lengthSq() - 1) < 0.01;
  function inWorld(v) {
    const r2 = v.lengthSq();
    if (r2 > 8 * 8 && r2 < 36 * 36) return true;
    // The house is a separate scene far from the planet. Only its exit
    // is stored on disk, but indoor positions are valid while playing.
    const house = home();
    return house?.inside(v) && v.distanceToSquared(house.entry.position) < 36 * 36;
  }
  function resetView() {
    if (!Number.isFinite(view.distance)) view.distance = 4.9;
    if (!Number.isFinite(view.wantedElevation)) view.wantedElevation = Math.atan2(1, 2.9);
    camera.clearViewOffset();
    view.reset(player);
  }
  function checkPose() {
    const body = player.physics;
    if (!inWorld(body.position) || !inWorld(player.renderPosition) || !unit(player.normal) ||
        !unit(body.up) || !unit(player.forward) || !Number.isFinite(body.velocity.lengthSq())) {
      restore(checkpoint ? position : null, forward);
    }
    if (!unit(view.forward) || !Number.isFinite(camera.position.lengthSq()) ||
        !unit(camera.quaternion)) resetView();
    if (player.grounded && inWorld(player.position) && unit(player.forward)) {
      position.copy(player.position);
      forward.copy(player.forward);
      checkpoint = true;
    }
  }
  function afterFrame(active) {
    if (!active) {
      blanks = 0;
      return;
    }
    const now = performance.now();
    if (now < nextCheck) return;
    if (hasScene(renderer)) {
      blanks = 0;
      nextCheck = now + 3000;
      return;
    }
    nextCheck = now + 400;
    // Recenter first. Only switch renderers after persistent blank frames.
    if (++blanks === 3) resetView();
    if (blanks === 6) {
      nextCheck = Infinity;
      recoverGraphics(true, save());
    }
  }
  return {checkPose, afterFrame};
}

// No offscreen attachments, shadow pass or screen-space ink in this mode.
// The game's custom materials normally get their sRGB conversion in the last
// pass. Apply it in their own shader instead. _R inserts code at the end of main.
function directScene(renderer, scene, camera) {
  renderer.shadowMap.enabled = false;
  const seen = new WeakSet();
  function prepare(material) {
    if (!material?.isShaderMaterial || seen.has(material)) return;
    seen.add(material);
    if (material.fragmentShader.includes("texture2D(tSceneDepth, uv)")) {
      // This full-screen effect has no depth image in direct mode.
      material.visible = false;
      return;
    }
    if (!material.fragmentShader.includes("<colorspace_fragment>")) {
      material.fragmentShader = _R(material.fragmentShader,
        "\n gl_FragColor = linearToOutputTexel(gl_FragColor);\n");
      material.needsUpdate = true;
    }
  }
  function refresh() {
    scene.traverse(({material}) => {
      if (Array.isArray(material)) material.forEach(prepare);
      else prepare(material);
    });
  }
  return {
    refresh, resize() {}, setWaterWanted() {},
    warm() { return renderer.compileAsync(scene, camera); },
    render() {
      refresh();
      renderer.setRenderTarget(null);
      renderer.render(scene, camera);
    }
  };
}
