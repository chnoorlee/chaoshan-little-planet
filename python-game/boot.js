// Load CPython from disk via the loopback host. Every game call is synchronous
// after this step, so even physics runs without frame-by-frame HTTP requests.
async function startPython() {
  const root = new URL("/runtime/", location.href).href;
  const names = ["motion", "progress", "story", "festival", "field"];
  const {loadPyodide} = await import(root + "pyodide.mjs");
  const [runtime, files] = await Promise.all([
    loadPyodide({indexURL:root}),
    Promise.all(names.map(async name => {
      const response = await fetch("/logic/" + name + ".py");
      if (!response.ok) throw new Error(name + ".py " + response.status);
      return [name, await response.text()];
    }))
  ]);
  const modules = {};
  for(const [name, source] of files) {
    runtime.FS.writeFile(name + ".py", source);
    modules[name] = runtime.pyimport(name);
  }
  document.documentElement.dataset.python = runtime.runPython("import sys; sys.version.split()[0]");
  return modules;
}

const PY = await startPython().catch(error => {
  const label = document.querySelector(".load-message");
  if (label) label.textContent = "Python 加载失败，请重新启动游戏。 " + error.message;
  throw error;
});
