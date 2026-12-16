// Shared by both bundles. Only the live WebGL canvas is sampled, never the HUD.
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
function hasScene(renderer, playing = false) {
  const gl = renderer.getContext();
  const width = gl.drawingBufferWidth;
  const height = gl.drawingBufferHeight;
  if (width < 32 || height < 32 || document.hidden || gl.isContextLost()) return true;
  const row = new Uint8Array(width * 4);
  let first;
  let variedRows = 0;
  try {
    for (const fraction of [0.5, 0.3, 0.7]) {
      gl.readPixels(0, Math.floor(height * fraction), width, 1, gl.RGBA, gl.UNSIGNED_BYTE, row);
      // This canvas is opaque. An untouched buffer can mean readback is blocked.
      if (!row[3]) return true;
      // Use an off-centre sky/ground sample. A marker in the corner or a
      // shadow near the centre shouldn't become the reference background.
      if (!first) {
        const offset = playing ? 4 * Math.floor(width / 5) : 0;
        first = row.slice(offset, offset + 3);
      }
      let varied = 0;
      for (let i = 0; i < row.length; i += 4) {
        if (Math.abs(row[i] - first[0]) > 20 || Math.abs(row[i+1] - first[1]) > 20 ||
            Math.abs(row[i+2] - first[2]) > 20) {
          // The distant title planet can be small. In play, a contact shadow
          // alone can span 6% of the width but only on the middle scan line.
          if (!playing) return true;
          varied++;
        }
      }
      if (varied >= width * 0.1 && ++variedRows >= 2) return true;
    }
  } catch {
    // Browser privacy settings can forbid readback even on a working canvas.
    return true;
  }
  // A close wall or a dark doorway may fill the camera. Only recover
  // featureless frames matching the game's paper, a cleared screen or white.
  if (!playing) return false;
  const near = rgb => first.every((v, i) => Math.abs(v - rgb[i]) < 25);
  return !(near([243, 234, 210]) || near([0, 0, 0]) || near([255, 255, 255]));
}

function recoverGraphics(resume, canReload = true, detail = "") {
  if (!canReload || graphicsParams.has("graphicsRetry")) {
    const failure = new Event("chaoshan:graphics-failed");
    failure.sceneInfo = detail;
    window.dispatchEvent(failure);
  } else {
    const next = new URL(location.href);
    // Start the retry from a known outdoor location, keeping the journal.
    // The JS mobile entry can also skip the heavier material shaders.
    const touchEntry = next.pathname === "/touch.html";
    next.searchParams.set("compat", touchEntry || !directMode ? "1" : "0");
    if (touchEntry) next.searchParams.set("lite", "1");
    next.searchParams.set("graphicsRetry", "1");
    if (resume) {
      next.searchParams.set("resume", "1");
      next.searchParams.set("spawn", "1");
    }
    location.replace(next);
  }
}

// Keep the last grounded pose in memory. A broken physics vector must be
// caught before Python steps the body or passes a bad position to navigation.
function watchVillage(renderer, player, camera, view, home, restore, save, rescue) {
  const position = player.position.clone();
  const forward = player.forward.clone();
  let checkpoint = false;
  let nextCheck = 0;
  let blanks = 0;
  let rescued = false;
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
    if (hasScene(renderer, true)) {
      blanks = 0;
      nextCheck = now + 3000;
      return;
    }
    nextCheck = now + 400;
    // Recenter first. Only switch renderers after persistent blank frames.
    if (++blanks === 3) {
      resetView();
      if (rescue && !rescued) {
        // Reuse this scene, renderer and WebGL context. Reloading another
        // world alongside the old one can exhaust the web view's memory.
        rescued = true;
        rescue();
        checkpoint = false;
        nextCheck = now + 900;
      }
    }
    if (blanks === 6) {
      nextCheck = Infinity;
      const coords = v => [v?.x, v?.y, v?.z].map(n => Number(n).toFixed(1)).join(",");
      recoverGraphics(true, !rescued && save(), "P " + coords(player.position) + " / C " + coords(camera.position));
    }
  }
  return {checkPose, afterFrame};
}

// Emergency fragment program for the game's shared village and actor material.
// Only the fully revealed classroom world uses it. Three.js adds cameraPosition.
const simpleVillageShader = `
  varying vec3 vWorldPosition;
  varying vec3 vNormal;
  varying vec3 vColor;
  uniform vec3 uColor;
  uniform vec3 uLightPosition;
  uniform float uEmissive;
  uniform float uFlatten;
  uniform float uNight;
  uniform float uDusk;
  #ifdef USE_SIGNMAP
    uniform sampler2D uSignMap;
    varying vec2 vSignUv;
  #endif
  #ifdef USE_ATLAS
    uniform sampler2D uAtlas;
    varying vec2 vAtlasUv;
  #endif
  #ifdef USE_GROUNDPAINT
    uniform samplerCube uGroundPaint;
  #endif
  #ifdef USE_NEARFADE
    uniform float uNearFade;
    uniform vec3 uFocus;
  #endif
  void main() {
    float gray = dot(vColor, vec3(0.299, 0.587, 0.114));
    vec3 base = uColor * mix(vColor, vec3(gray * 1.25), uFlatten);
    #ifdef USE_NEARFADE
      vec3 ray = uFocus - cameraPosition;
      vec3 p = vWorldPosition - cameraPosition;
      float t = dot(p, ray) / max(dot(ray, ray), 0.0001);
      if (length(p) < 0.6 * uNearFade ||
          (t > 0.0 && t < 0.92 && length(p - t * ray) < 1.0)) discard;
    #endif
    #ifdef USE_ATLAS
      vec4 texel = texture2D(uAtlas, vAtlasUv);
      if (texel.a < 0.5) discard;
      base *= texel.rgb;
    #endif
    #ifdef USE_SIGNMAP
      base *= texture2D(uSignMap, vSignUv).rgb;
    #endif
    #ifdef USE_GROUNDPAINT
      vec4 paint = textureCube(uGroundPaint, normalize(vWorldPosition));
      base = base * (1.0 - paint.a) + paint.rgb;
    #endif
    vec3 normalDir = normalize(gl_FrontFacing ? vNormal : -vNormal);
    float sun = dot(normalDir, normalize(uLightPosition - vWorldPosition));
    float light = smoothstep(0.02, 0.1, sun);
    vec3 color = base * mix(0.54, 1.04, light);
    color *= mix(vec3(1.0), vec3(1.0, 0.8, 0.7), uDusk * light);
    color *= mix(vec3(1.0), vec3(0.34, 0.38, 0.62), uNight);
    gl_FragColor = vec4(color + base * uEmissive, 1.0);
  }
`;

// No offscreen attachments, shadow pass or screen-space ink in this mode.
// The game's custom materials normally get their sRGB conversion in the last
// pass. Apply it in their own shader instead. _R inserts code at the end of main.
function directScene(renderer, scene, camera) {
  renderer.shadowMap.enabled = false;
  const seen = new WeakSet();
  let simple = graphicsParams.get("lite") === "1";
  function prepare(material) {
    if (!material?.isShaderMaterial || seen.has(material)) return;
    seen.add(material);
    if (material.fragmentShader.includes("texture2D(tSceneDepth, uv)")) {
      // This full-screen effect has no depth image in direct mode.
      material.visible = false;
      return;
    }
    if (simple && material.userData.planetShadowReceiver) {
      // Keep the original GPU skinning, UVs and instancing. This second path
      // doesn't use shadow samplers, procedural fields or pencil hatching.
      material.fragmentShader = simpleVillageShader;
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
    simplify() {
      if (simple) return;
      simple = true;
      // Leave other materials alone to avoid applying sRGB conversion twice.
      scene.traverse(({material}) => {
        for (const m of Array.isArray(material) ? material : [material]) {
          if (m?.userData?.planetShadowReceiver) seen.delete(m);
        }
      });
      refresh();
    },
    warm() { return renderer.compileAsync(scene, camera); },
    render() {
      refresh();
      renderer.setRenderTarget(null);
      renderer.render(scene, camera);
    }
  };
}
