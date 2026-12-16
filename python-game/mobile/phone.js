(() => {
  const doc = document.documentElement;
  const en = () => doc.lang.startsWith("en");
  const loader = document.getElementById("first-load");
  const label = loader.querySelector(".load-message");
  const touch = matchMedia("(pointer:coarse)").matches;
  label.textContent = en() ? "Loading the village…" : "正在加载村庄…";
  const again = document.createElement("button");
  again.className = "retry-load";
  again.textContent = en() ? "Reload" : "重新加载";
  again.hidden = true;
  again.onclick = () => location.reload();
  loader.querySelector(".load-scene").append(again);
  function retry(failure) {
    if (loader.classList.contains("done") || loader.dataset.failed) return;
    if (failure) window.frameElement?.opening?.dismiss();
    if (failure) {
      label.textContent = en() ? "Couldn’t start. Try your phone’s main browser." : "启动失败，试试用手机自带浏览器打开。";
    } else if (again.hidden) {
      label.textContent = en() ? "Still loading. Check Wi-Fi or wait a little longer." : "还在加载，请检查网络或再等一会。";
    }
    again.hidden = false;
  }
  const timeout = setTimeout(() => retry(false), 40000);
  function onFailure() { retry(true); }
  window.addEventListener("unhandledrejection", onFailure);
  window.addEventListener("error", onFailure);
  window.addEventListener("chaoshan:startup-failed", onFailure, {once: true});
  window.addEventListener("chaoshan:graphics-failed", event => {
    window.frameElement?.opening?.dismiss();
    clearTimeout(timeout);
    // The loading screen has already been removed if the village failed later.
    loader.classList.remove("done");
    if (!loader.isConnected) document.body.append(loader);
    loader.dataset.failed = "graphics";
    label.textContent = en() ? "3D graphics unavailable. Open this link in Safari or Chrome." :
      "当前浏览器无法显示 3D 画面，请用 Safari 或 Chrome 打开。";
    if (event.sceneInfo) {
      const report = document.createElement("small");
      report.textContent = event.sceneInfo;
      label.append(document.createElement("br"), report);
    }
    again.hidden = false;
    const copy = document.createElement("button");
    copy.className = "retry-load";
    copy.textContent = en() ? "Copy game link" : "复制游戏链接";
    copy.onclick = async () => {
      const address = location.origin + "/?engine=js&compat=1&lite=1&spawn=1";
      try {
        await navigator.clipboard.writeText(address);
        copy.textContent = en() ? "Copied" : "已复制";
      } catch {
        window.prompt(en() ? "Copy game link" : "复制游戏链接", address);
      }
    };
    again.after(copy);
  }, {once: true});
  window.addEventListener("chaoshan:ready", () => {
    if (window.frameElement?.opening) loader.style.transition = "none";
    clearTimeout(timeout);
    window.removeEventListener("unhandledrejection", onFailure);
    window.removeEventListener("error", onFailure);
    again.hidden = true;
  }, {once: true});
  window.addEventListener("webglcontextlost", () => window.frameElement?.opening?.dismiss(), true);
  const link = document.createElement("a");
  link.className = "credit-link";
  link.href = "/credits.html";
  link.textContent = "© Maker Jackie";
  link.target = "_blank";
  link.rel = "noopener";
  const tips = document.createElement("aside");
  tips.className = "phone-tips";
  function localize() {
    tips.textContent = en() ? "Try landscape · Left thumb to move, right thumb to look" :
      "横屏视野更宽 · 左手摇杆移动，右手滑动转向";
    link.title = en() ? "Original game and credits" : "游戏原作与素材来源";
  }
  localize();
  const ui = document.querySelector("#ui");
  function addTips() {
    const intro = ui.querySelector(".intro-screen");
    if (!intro) return;
    intro.append(link);
    if (touch) intro.append(tips);
    localize();
    observer.disconnect();
    new MutationObserver(localize).observe(doc, {attributes: true, attributeFilter: ["lang"]});
  }
  const observer = new MutationObserver(addTips);
  observer.observe(ui, {childList: true, subtree: true});
  addTips();
})();
