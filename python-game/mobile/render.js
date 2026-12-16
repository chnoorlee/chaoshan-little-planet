// Inserted into the game module at build time. Use the same renderer and assets
// in both paths so switching graphics settings leaves the Python rules intact.
const phonePlay = matchMedia("(pointer: coarse)").matches;
const directMode = new URLSearchParams(location.search).get("compat") === "1";

function scenePixelType(renderer) {
  const floatColor = renderer.extensions.has("EXT_color_buffer_float") ||
                     renderer.extensions.has("EXT_color_buffer_half_float");
  return phonePlay || !floatColor ? d : v;
}

// The title always shows the planet across the middle of the canvas. Check one
// row before the browser discards it, never per frame or behind the DOM overlay.
function verifyScene(renderer) {
  const gl = renderer.getContext();
  const width = gl.drawingBufferWidth;
  const height = gl.drawingBufferHeight;
  if (width < 32 || height < 32 || document.hidden) return true;
  const row = new Uint8Array(width * 4);
  try {
    gl.readPixels(0, Math.floor(height / 2), width, 1, gl.RGBA, gl.UNSIGNED_BYTE, row);
  } catch {
    // Browser privacy settings can forbid readback even on a working canvas.
    return true;
  }
  for (let i = 4; i < row.length; i += 4) {
    if (Math.abs(row[i] - row[0]) > 8 || Math.abs(row[i+1] - row[1]) > 8 ||
        Math.abs(row[i+2] - row[2]) > 8) return true;
  }
  if (directMode) {
    window.dispatchEvent(new Event("chaoshan:graphics-failed"));
  } else {
    const next = new URL(location.href);
    next.searchParams.set("compat", "1");
    location.replace(next);
  }
  return false;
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
