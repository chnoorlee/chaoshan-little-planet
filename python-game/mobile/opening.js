// A new visitor can play the original six lines while the world loads.
// Keep this state in the outer page so the graphics fallback can reload the frame.
function showOpening() {
  if (!touch.matches) return;
  const languageKey = "chaoshan:language:v1";
  function read(key) {
    try { return localStorage.getItem(key); } catch { return null; }
  }
  if (read("chaoshan:story:v1")) return;
  const byId = id => document.getElementById(id);
  const start = opening.querySelector(".begin-button");
  const next = byId("next");
  const word = byId("word");
  const retry = byId("retry");
  const lines = INTRO_LINES;
  let language = new URLSearchParams(location.search).get("lang");
  let index = -1;
  let enter;
  let audio;
  let music;
  let voice;
  let sound = true;
  try { sound = JSON.parse(read("chaoshan:ui:v1"))?.sound !== false; } catch {}

  function localize(lang) {
    language = lang;
    const zh = lang === "zh";
    document.documentElement.lang = zh ? "zh-CN" : "en";
    frame.title = zh ? "潮汕小星球" : "Chaoshan Little Planet";
    for (const b of byId("languages").children) {
      b.setAttribute("aria-pressed", String(b.value === lang));
    }
    byId("date").textContent = zh ? "正月 · 营老爷 · 晴" : "PARADE DAY";
    byId("subtitle").textContent = lines[lang].subtitle;
    start.textContent = zh ? "出门去 →" : "Head out →";
    byId("tuning").textContent = zh ? "锣鼓已经在试音了。" : "The drums are warming up.";
    byId("credits").textContent = zh ? "制作信息" : "Credits";
    retry.textContent = zh ? "加载较慢，点此重试" : "Still loading. Tap to retry";
    word.setAttribute("aria-label", zh ? "听潮汕话，食未" : "Listen to the Teochew greeting");
    try { localStorage.setItem(languageKey, lang); } catch {}
  }
  for (const b of byId("languages").children) b.onclick = () => localize(b.value);
  if (!["zh", "en"].includes(language)) language = read(languageKey);
  localize(["zh", "en"].includes(language) ? language : /^zh/i.test(navigator.language) ? "zh" : "en");

  function dismiss() {
    clearTimeout(timeout);
    document.removeEventListener("visibilitychange", syncOpeningAudio);
    window.removeEventListener("online", retryOpeningMusic);
    opening.hidden = true;
    frame.inert = false;
    delete frame.opening;
    voice?.pause();
    if (audio) audio.close().catch(() => {});
    frame.contentWindow?.focus();
  }
  function finish() {
    if (index !== lines[language].text.length || !enter) return;
    try {
      enter();
    } finally {
      dismiss();
    }
  }
  function advance() {
    const story = lines[language];
    const zh = language === "zh";
    if (++index === story.text.length) {
      next.disabled = true;
      byId("step").textContent = zh ? "正在进入村庄…" : "Entering the village…";
      finish();
      return;
    }
    byId("speaker").textContent = index === 1 ? story.mom : story.ahong;
    byId("line").textContent = story.text[index];
    word.hidden = index !== 2;
    word.disabled = !sound;
    word.textContent = story.word + (sound ? " ♪" : "");
    byId("step").textContent = (index + 1) + " / " + story.text.length;
    next.textContent = index === story.text.length - 1
      ? (zh ? "去找阿豪 →" : "Find Ahao →") : (zh ? "继续 →" : "Next →");
  }
  word.onclick = () => {
    if (!sound) return;
    voice ??= new Audio("/audio/words/ziahbhue.mp3");
    voice.currentTime = 0;
    voice.play().catch(() => {});
  };
  // Only the opening owns this context until the game takes it over.
  function syncOpeningAudio() {
    if (!audio) return;
    if (document.hidden) audio.suspend().catch(() => {});
    else if (audio.state !== "running") audio.resume().catch(() => {});
  }
  function retryOpeningMusic() { music?.retry(); }
  window.addEventListener("online", retryOpeningMusic);
  document.addEventListener("visibilitychange", syncOpeningAudio);
  next.onclick = () => {
    syncOpeningAudio();
    advance();
  };
  start.onclick = event => {
    if (index !== -1) return;
    if (sound) {
      try {
        const Context = window.AudioContext || window.webkitAudioContext;
        audio = new Context({latencyHint: "interactive"});
        syncOpeningAudio();
        music = playRoaming(audio, audio.destination, "/audio/guzheng-roaming.mp3");
      } catch { /* The game can also unlock audio on the next touch. */ }
    }
    startLandscape(event);
    byId("cover").hidden = true;
    byId("story").hidden = false;
    advance();
    next.focus({preventScroll: true});
  };

  retry.onclick = () => {
    retry.hidden = true;
    frame.src = frame.src;
    timeout = setTimeout(showRetry, 40000);
  };
  function showRetry() {
    clearTimeout(timeout);
    retry.hidden = false;
  }
  let timeout = setTimeout(showRetry, 40000);
  frame.inert = true;
  frame.opening = {
    dismiss,
    showRetry,
    audioContext() { return audio; },
    transferMusic(graph, cues) {
      if (!audio || audio !== graph.ctx) return false;
      if (music) {
        music.bus.disconnect(audio.destination);
        music.bus.connect(graph.master);
        cues.trackOut = music;
        music = null;
      }
      audio = null;
      return true;
    },
    ready(setLanguage, begin) {
      clearTimeout(timeout);
      retry.hidden = true;
      setLanguage(language);
      if (index < 0) {
        // Show the live animated title if the player hasn't started reading.
        dismiss();
        return;
      }
      enter = begin;
      finish();
    }
  };
  opening.hidden = false;
}
showOpening();
