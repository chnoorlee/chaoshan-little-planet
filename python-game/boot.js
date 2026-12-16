// Start CPython alongside the scene. After connection all gameplay calls are synchronous.
async function startPython() {
  const root = new URL(".", document.getElementById("python-runtime").href).href;
  const names = ["motion", "progress", "story", "festival", "field"];
  const [runtime, files] = await Promise.all([
    import(root + "pyodide.mjs").then(({loadPyodide}) => loadPyodide({indexURL: root})),
    Promise.all(names.map(async name => {
      const response = await fetch("/logic/" + name + ".py");
      if (!response.ok) throw new Error(name + ".py " + response.status);
      return [name, await response.text()];
    }))
  ]);
  const modules = {};
  for (const [name, source] of files) {
    runtime.FS.writeFile(name + ".py", source);
    modules[name] = runtime.pyimport(name);
  }
  document.documentElement.dataset.python = runtime.runPython("import sys; sys.version.split()[0]");
  return modules;
}

// Observe early failures immediately, even if the renderer is still loading.
let PY;
const pythonReady = startPython().then(modules => ({modules}), error => ({error}));

async function connectPython() {
  const result = await pythonReady;
  if (!result.modules) throw result.error;
  PY = result.modules;
}

// WebGL can fail before connectPython. Keep recovery above the loading layer.
function showStartupFailure() {
  document.querySelector("#first-load .load-slow")?.remove();
  window.dispatchEvent(new Event("chaoshan:startup-failed"));
  const label = document.querySelector("#first-load .load-message");
  if (!label || document.querySelector(".retry-load")) return;
  const english = document.documentElement.lang.startsWith("en");
  label.textContent = english ? "The game could not start." : "游戏启动失败。";
  const retry = document.createElement("button");
  retry.type = "button";
  retry.className = "retry-load";
  retry.textContent = english ? "Reload" : "重新加载";
  retry.onclick = () => location.reload();
  label.after(retry);
}
