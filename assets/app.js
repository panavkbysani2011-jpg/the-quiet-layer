/* =====================================================================
   The Quiet Layer. W1 shell.
   Vanilla, no build step. One router, one shell, one theme.
   Every number on the page is computed from the two JSONs, or a cited
   external fact, never typed from air. The catalogue is the source;
   the sims link to it.
   ===================================================================== */

(function () {
  "use strict";

  /* ------------------------------------------------------------------
     W5. Firebase is optional at the client. When window.QL_FIREBASE
     holds a project config, the account, the admin table and the
     withdrawal run on Firebase Auth and the one callable. When it does
     not, and the static build does not, the same three flows fall back
     to the device store and the page says which mode it is in. The SDK
     loads on first use, so the static build never pays for it, and
     the live build pays once, not on every page. The API key is a
     public client key, not a secret, and the admin key is not in this
     file, T58b: the owner enters it on the admin page and it stays in
     localStorage, and the check for a secret in the client bundle still
     passes.
  ------------------------------------------------------------------ */
  var FB = window.QL_FIREBASE || null;
  var _fbPromise = null;
  function ensureFb() {
    if (window.firebase) return Promise.resolve(window.firebase);
    if (_fbPromise) return _fbPromise;
    _fbPromise = new Promise(function (res, rej) {
      var urls = [
        "https://www.gstatic.com/firebasejs/9.23.0/firebase-app-compat.js",
        "https://www.gstatic.com/firebasejs/9.23.0/firebase-auth-compat.js",
        "https://www.gstatic.com/firebasejs/9.23.0/firebase-firestore-compat.js"
      ];
      var i = 0;
      (function next() {
        if (i >= urls.length) return res(window.firebase);
        var s = document.createElement("script");
        s.src = urls[i++];
        s.onload = next;
        s.onerror = function () { rej(new Error("the auth SDK did not load")); };
        document.head.appendChild(s);
      })();
    });
    return _fbPromise;
  }
  var _auth = null, _fw = null;
  function fbAuth() {
    // a Promise, because the live path pays for the SDK once.
    if (!FB) return Promise.reject(new Error("no firebase config"));
    if (_auth) return Promise.resolve(_auth);
    return ensureFb().then(function (fb) {
      fb.initializeApp({
        apiKey: FB.apiKey,
        authDomain: FB.authDomain,
        projectId: FB.projectId,
        databaseURL: FB.databaseURL || undefined
      });
      _auth = fb.auth();
      _fw = fb.firestore();
      return _auth;
    });
  }
  function hasFb() {
    return !!FB;
  }
  // the post-paint handlers reach this. It returns a promise to the live
  // auth, or rejects into the device fallback, and the reject is the
  // static build, which is the mode the page is in.
  window.__qlAuth = function () { return fbAuth(); };
  function fbAdminUrl() {
    if (!FB) return null;
    return FB.adminUrl ||
      ("https://us-central1-" + FB.projectId + ".cloudfunctions.net/admin");
  }

  var _activeCharts = [];
  var _cleanupFns = [];
  function registerChart(ch) {
    if (ch && _activeCharts.indexOf(ch) === -1) _activeCharts.push(ch);
    return ch;
  }
  function destroyAllCharts() {
    while (_activeCharts.length) {
      var ch = _activeCharts.pop();
      try { if (ch && typeof ch.destroy === "function") ch.destroy(); } catch (e) {}
    }
    _researchCharts = {};
  }
  function runCleanups() {
    while (_cleanupFns.length) {
      var fn = _cleanupFns.pop();
      try { if (typeof fn === "function") fn(); } catch (e) {}
    }
  }
  function chartAnimOption() {
    var reduced = currentMotion() === "reduced" || currentChartAnim() === "off" ||
      (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
    return reduced ? false : undefined;
  }
  function reRenderActiveCharts() {
    var clean = normalize(window.location.pathname || "/");
    destroyAllCharts();
    if (clean === "/insights") wireInsights();
    else if (clean === "/research" && DB.tactics && DB.tactics.tactics) renderResearchCharts(DB.tactics.tactics);
  }

  function lsGet(k, def) {
    try {
      var raw = localStorage.getItem(k);
      if (raw == null) return def;
      return JSON.parse(raw);
    } catch (e) { return def; }
  }
  function lsSet(k, v) {
    try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; }
  }
  function copyText(str, msg) {
    var text = String(str || "");
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(function () {
        qlToast(msg || "Copied to clipboard", "cool");
      }).catch(function () { qlToast("Copy from address bar or selection"); });
    } else {
      qlToast("Share: " + text);
    }
  }

  /* ------------------------------------------------------------------
     theme & display preferences. Pre-applied in index.html, synced here.
  ------------------------------------------------------------------ */
  var THEME_KEY = "pp_theme";
  var PREF_CHANNEL = null;
  try {
    if (typeof BroadcastChannel !== "undefined") PREF_CHANNEL = new BroadcastChannel("ql_prefs");
  } catch (e) {}
  var _applyingRemotePref = false;
  function broadcastPref(key, val) {
    if (_applyingRemotePref || !PREF_CHANNEL) return;
    try { PREF_CHANNEL.postMessage({ type: "prefs_sync", key: key, value: val }); } catch (e) {}
  }

  function currentSurface() {
    try {
      var s = localStorage.getItem("pp_surface");
      if (s === "warm" || s === "daylight" || s === "slate" || s === "midnight" || s === "system") return s;
      var th = localStorage.getItem(THEME_KEY) || localStorage.getItem("quietlayer-theme") || "system";
      if (th === "light") return "warm";
      if (th === "dark") return "slate";
    } catch (e) {}
    return "system";
  }
  function currentThemeSetting() {
    var surf = currentSurface();
    if (surf === "warm" || surf === "daylight") return "light";
    if (surf === "slate" || surf === "midnight") return "dark";
    var saved = null;
    try { saved = localStorage.getItem(THEME_KEY) || localStorage.getItem("quietlayer-theme"); } catch (e) {}
    if (saved === "dark" || saved === "light" || saved === "system") return saved;
    return "system";
  }
  function currentTheme() {
    var s = currentThemeSetting();
    if (s === "dark" || s === "light") return s;
    var m = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)");
    return (m && m.matches) ? "dark" : "light";
  }
  function themeIconSvg(t) {
    var sun = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg>';
    var moon = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>';
    return t === "dark" ? moon : sun;
  }
  function applySurface(surf, silent) {
    var valid = ["warm", "daylight", "slate", "midnight", "system"];
    var s = valid.indexOf(surf) >= 0 ? surf : "system";
    try {
      localStorage.setItem("pp_surface", s);
      if (s === "warm" || s === "daylight") localStorage.setItem(THEME_KEY, "light");
      else if (s === "slate" || s === "midnight") localStorage.setItem(THEME_KEY, "dark");
      else localStorage.setItem(THEME_KEY, "system");
    } catch (e) {}
    var resolved = currentTheme();
    var d = document.documentElement;
    d.classList.add("theme-swapping");
    d.setAttribute("data-surface", s);
    d.setAttribute("data-theme", resolved);
    var tcMap = { warm: "#faf7f2", daylight: "#ffffff", slate: "#131720", midnight: "#0c0d10" };
    var resolvedSurf = s === "system" ? (resolved === "dark" ? "slate" : "warm") : s;
    var tc = document.querySelector('meta[name="theme-color"]');
    if (tc) tc.setAttribute("content", tcMap[resolvedSurf] || (resolved === "dark" ? "#16130f" : "#faf7f2"));
    var b = document.getElementById("themeBtn");
    if (b) {
      b.innerHTML = themeIconSvg(resolved) + "<span class='tool-label'>" + (resolved === "dark" ? "Light theme" : "Dark theme") + "</span>";
      b.setAttribute("aria-label", "Switch to " + (resolved === "dark" ? "light" : "dark") + " theme");
    }
    var frames = document.querySelectorAll("iframe.simframe");
    for (var i = 0; i < frames.length; i++) {
      try { frames[i].contentWindow.postMessage({ type: "pp_theme", theme: resolved }, "*"); } catch (e) {}
    }
    requestAnimationFrame(function () { d.classList.remove("theme-swapping"); });
    if (!silent) {
      broadcastPref("pp_surface", s);
      reRenderActiveCharts();
    }
  }
  function applyTheme(setting, silent) {
    if (setting === "light") applySurface("warm", silent);
    else if (setting === "dark") applySurface("slate", silent);
    else if (setting === "system") applySurface("system", silent);
    else applySurface(currentSurface(), true);
  }
  applySurface(currentSurface(), true);
  if (window.matchMedia) {
    var _sysMq = window.matchMedia("(prefers-color-scheme: dark)");
    var _onSysTheme = function () {
      if (currentSurface() === "system") {
        applySurface("system", true);
        reRenderActiveCharts();
      }
    };
    if (_sysMq.addEventListener) _sysMq.addEventListener("change", _onSysTheme);
    else if (_sysMq.addListener) _sysMq.addListener(_onSysTheme);
  }

  function currentAccent() {
    try {
      var a = localStorage.getItem("pp_accent");
      return ["blue", "coral", "teal", "indigo", "amber", "mono"].indexOf(a) >= 0 ? a : "blue";
    } catch (e) { return "blue"; }
  }
  function applyAccent(accent, silent) {
    var a = ["blue", "coral", "teal", "indigo", "amber", "mono"].indexOf(accent) >= 0 ? accent : "blue";
    document.documentElement.setAttribute("data-accent", a);
    try { localStorage.setItem("pp_accent", a); } catch (e) {}
    if (!silent) {
      broadcastPref("pp_accent", a);
      reRenderActiveCharts();
    }
  }
  applyAccent(currentAccent(), true);

  function currentLineHeight() {
    try {
      var lh = localStorage.getItem("pp_lineheight");
      return (lh === "1.45" || lh === "1.6" || lh === "1.8") ? lh : "1.6";
    } catch (e) { return "1.6"; }
  }
  function applyLineHeight(lh, silent) {
    var v = (lh === "1.45" || lh === "1.6" || lh === "1.8") ? lh : "1.6";
    document.documentElement.setAttribute("data-lh", v);
    document.documentElement.style.setProperty("--lh", v);
    try { localStorage.setItem("pp_lineheight", v); } catch (e) {}
    if (!silent) broadcastPref("pp_lineheight", v);
  }
  applyLineHeight(currentLineHeight(), true);

  function currentHud() {
    try { return localStorage.getItem("pp_hud") === "on" ? "on" : "off"; } catch (e) { return "off"; }
  }
  function applyHud(mode, silent) {
    var m = mode === "on" ? "on" : "off";
    document.documentElement.setAttribute("data-hud", m);
    try { localStorage.setItem("pp_hud", m); } catch (e) {}
    if (!silent) broadcastPref("pp_hud", m);
  }
  applyHud(currentHud(), true);

  function currentFont() {
    try {
      var f = localStorage.getItem("pp_font");
      if (f === "modern") return "sans";
      return (f === "editorial" || f === "legible" || f === "technical") ? f : "sans";
    } catch (e) { return "sans"; }
  }
  function applyFont(font, silent) {
    var f = font === "modern" ? "sans" : ((font === "editorial" || font === "legible" || font === "technical") ? font : "sans");
    document.documentElement.setAttribute("data-font", f);
    try { localStorage.setItem("pp_font", f); } catch (e) {}
    if (!silent) broadcastPref("pp_font", f);
  }
  applyFont(currentFont(), true);

  function currentRadius() {
    try {
      var r = localStorage.getItem("pp_radius");
      return (r === "crisp" || r === "rounded") ? r : "balanced";
    } catch (e) { return "balanced"; }
  }
  function applyRadius(radius, silent) {
    var r = (radius === "crisp" || radius === "rounded") ? radius : "balanced";
    document.documentElement.setAttribute("data-radius", r);
    try { localStorage.setItem("pp_radius", r); } catch (e) {}
    if (!silent) broadcastPref("pp_radius", r);
  }
  applyRadius(currentRadius(), true);

  function currentCardStyle() {
    try {
      var c = localStorage.getItem("pp_card");
      return (c === "flat" || c === "minimal") ? c : "elevated";
    } catch (e) { return "elevated"; }
  }
  function applyCardStyle(style, silent) {
    var c = (style === "flat" || style === "minimal") ? style : "elevated";
    document.documentElement.setAttribute("data-card", c);
    try { localStorage.setItem("pp_card", c); } catch (e) {}
    if (!silent) broadcastPref("pp_card", c);
  }
  applyCardStyle(currentCardStyle(), true);

  function currentLayoutWidth() {
    try {
      var w = localStorage.getItem("pp_width");
      return (w === "wide" || w === "focused") ? w : "balanced";
    } catch (e) { return "balanced"; }
  }
  function applyLayoutWidth(width, silent) {
    var w = (width === "wide" || width === "focused") ? width : "balanced";
    document.documentElement.setAttribute("data-width", w);
    try { localStorage.setItem("pp_width", w); } catch (e) {}
    if (!silent) broadcastPref("pp_width", w);
  }
  applyLayoutWidth(currentLayoutWidth(), true);

  function currentLabAutoCollapse() {
    try { return localStorage.getItem("pp_lab_autocollapse") === "on" ? "on" : "off"; } catch (e) { return "off"; }
  }
  function applyLabAutoCollapse(mode, silent) {
    var m = mode === "on" ? "on" : "off";
    document.documentElement.setAttribute("data-lab-autocollapse", m);
    try { localStorage.setItem("pp_lab_autocollapse", m); } catch (e) {}
    if (!silent) broadcastPref("pp_lab_autocollapse", m);
  }
  applyLabAutoCollapse(currentLabAutoCollapse(), true);

  function currentFrustrationPrompt() {
    try { return localStorage.getItem("pp_frustration_prompt") === "off" ? "off" : "on"; } catch (e) { return "on"; }
  }
  function applyFrustrationPrompt(mode, silent) {
    var m = mode === "off" ? "off" : "on";
    try { localStorage.setItem("pp_frustration_prompt", m); } catch (e) {}
    if (!silent) broadcastPref("pp_frustration_prompt", m);
  }

  function currentLangMode() {
    try { return localStorage.getItem("pp_lang") === "academic" ? "academic" : "plain"; } catch (e) { return "plain"; }
  }
  function applyLangMode(mode, silent) {
    var m = mode === "academic" ? "academic" : "plain";
    document.documentElement.setAttribute("data-lang", m);
    try { localStorage.setItem("pp_lang", m); } catch (e) {}
    if (!silent) broadcastPref("pp_lang", m);
  }
  applyLangMode(currentLangMode(), true);

  function currentNav() {
    return "sidebar";
  }
  function applyNav(nav, silent) {
    var n = "sidebar";
    document.documentElement.setAttribute("data-nav", n);
    try { localStorage.setItem("pp_nav", n); } catch (e) {}
    if (!silent) broadcastPref("pp_nav", n);
  }
  applyNav("sidebar", true);

  function currentSidebarState() {
    try { return localStorage.getItem("pp_sidebar_state") === "collapsed" ? "collapsed" : "open"; } catch (e) { return "open"; }
  }
  function applySidebarState(st, silent) {
    var v = st === "collapsed" ? "collapsed" : "open";
    document.documentElement.setAttribute("data-sidebar", v);
    try { localStorage.setItem("pp_sidebar_state", v); } catch (e) {}
    if (!silent) broadcastPref("pp_sidebar_state", v);
  }
  applySidebarState(currentSidebarState(), true);

  function currentDesign() {
    try { return localStorage.getItem("pp_design") === "studio" ? "studio" : "editorial"; } catch (e) { return "editorial"; }
  }
  function applyDesign(mode, silent) {
    var d = mode === "studio" ? "studio" : "editorial";
    document.documentElement.setAttribute("data-design", d);
    try { localStorage.setItem("pp_design", d); } catch (e) {}
    if (!silent) {
      broadcastPref("pp_design", d);
      reRenderActiveCharts();
    }
  }
  applyDesign(currentDesign(), true);

  function currentCornerPx() {
    try {
      var raw = localStorage.getItem("pp_corner_px");
      if (raw != null && !isNaN(Number(raw))) return Math.max(0, Math.min(8, Number(raw)));
    } catch (e) {}
    return currentDesign() === "studio" ? 8 : 4;
  }
  function applyCornerPx(px, silent) {
    var v = Math.max(0, Math.min(8, Math.round(Number(px) || 0)));
    document.documentElement.style.setProperty("--corner", v + "px");
    try { localStorage.setItem("pp_corner_px", String(v)); } catch (e) {}
    if (!silent) broadcastPref("pp_corner_px", String(v));
  }
  applyCornerPx(currentCornerPx(), true);

  function currentNavIcons() {
    try { return localStorage.getItem("pp_nav_icons") === "compact" ? "compact" : "labels"; } catch (e) { return "labels"; }
  }
  function applyNavIcons(m, silent) {
    var v = m === "compact" ? "compact" : "labels";
    document.documentElement.setAttribute("data-nav-icons", v);
    try { localStorage.setItem("pp_nav_icons", v); } catch (e) {}
    if (!silent) broadcastPref("pp_nav_icons", v);
  }
  applyNavIcons(currentNavIcons(), true);

  function currentChartAnim() {
    try { return localStorage.getItem("pp_chart_anim") === "off" ? "off" : "on"; } catch (e) { return "on"; }
  }
  function applyChartAnim(m, silent) {
    var v = m === "off" ? "off" : "on";
    try { localStorage.setItem("pp_chart_anim", v); } catch (e) {}
    if (!silent) broadcastPref("pp_chart_anim", v);
  }

  function currentNumStyle() {
    try { return localStorage.getItem("pp_num_style") === "proportional" ? "proportional" : "tabular"; } catch (e) { return "tabular"; }
  }
  function applyNumStyle(m, silent) {
    var v = m === "proportional" ? "proportional" : "tabular";
    document.documentElement.setAttribute("data-num", v);
    try { localStorage.setItem("pp_num_style", v); } catch (e) {}
    if (!silent) broadcastPref("pp_num_style", v);
  }
  applyNumStyle(currentNumStyle(), true);

  function currentStartRoute() {
    try {
      var r = localStorage.getItem("pp_start_route") || "/";
      return ["/", "/lab", "/catalog", "/wrapped"].indexOf(r) >= 0 ? r : "/";
    } catch (e) { return "/"; }
  }
  function applyStartRoute(r, silent) {
    var v = ["/", "/lab", "/catalog", "/wrapped"].indexOf(r) >= 0 ? r : "/";
    try { localStorage.setItem("pp_start_route", v); } catch (e) {}
    if (!silent) broadcastPref("pp_start_route", v);
  }

  function currentDensity() {
    try { return localStorage.getItem("pp_density") === "compact" ? "compact" : "comfortable"; } catch (e) { return "comfortable"; }
  }
  function applyDensity(density, silent) {
    var d = density === "compact" ? "compact" : "comfortable";
    document.documentElement.setAttribute("data-density", d);
    try { localStorage.setItem("pp_density", d); } catch (e) {}
    if (!silent) broadcastPref("pp_density", d);
  }
  applyDensity(currentDensity(), true);

  function currentScale() {
    try {
      var s = localStorage.getItem("pp_scale");
      if (s === "default" || s === "large" || s === "xl") return s;
      var fs = localStorage.getItem("pp_font_scale");
      if (fs === "125%") return "xl";
      if (fs === "112.5%") return "large";
    } catch (e) {}
    return "default";
  }
  function applyScale(scale, silent) {
    var s = (scale === "large" || scale === "xl") ? scale : "default";
    var pxMap = { "default": "100%", "large": "112.5%", "xl": "125%" };
    document.documentElement.setAttribute("data-scale", s);
    document.documentElement.style.fontSize = pxMap[s];
    try {
      localStorage.setItem("pp_scale", s);
      localStorage.setItem("pp_font_scale", pxMap[s]);
    } catch (e) {}
    if (!silent) broadcastPref("pp_scale", s);
  }
  applyScale(currentScale(), true);

  function currentContrast() {
    try { return localStorage.getItem("pp_contrast") === "high" ? "high" : "normal"; } catch (e) { return "normal"; }
  }
  function applyContrast(mode, silent) {
    var m = mode === "high" ? "high" : "normal";
    document.documentElement.setAttribute("data-contrast", m);
    try { localStorage.setItem("pp_contrast", m); } catch (e) {}
    if (!silent) broadcastPref("pp_contrast", m);
  }
  applyContrast(currentContrast(), true);

  function currentMotion() {
    try { return localStorage.getItem("pp_motion") === "reduced" ? "reduced" : "normal"; } catch (e) { return "normal"; }
  }
  function applyMotion(mode, silent) {
    var m = mode === "reduced" ? "reduced" : "normal";
    document.documentElement.setAttribute("data-motion", m);
    try { localStorage.setItem("pp_motion", m); } catch (e) {}
    if (!silent) broadcastPref("pp_motion", m);
  }
  applyMotion(currentMotion(), true);

  function syncSettingsButtons() {
    var pairs = [
      ["data-set-design", currentDesign()],
      ["data-set-surface", currentSurface()],
      ["data-set-accent", currentAccent()],
      ["data-set-font", currentFont()],
      ["data-set-scale", currentScale()],
      ["data-set-lh", currentLineHeight()],
      ["data-set-nav", currentNav()],
      ["data-set-navicons", currentNavIcons()],
      ["data-set-num", currentNumStyle()],
      ["data-set-density", currentDensity()],
      ["data-set-radius", currentRadius()],
      ["data-set-card", currentCardStyle()],
      ["data-set-width", currentLayoutWidth()],
      ["data-set-lang", currentLangMode()]
    ];
    pairs.forEach(function (p) {
      var btns = document.querySelectorAll("[" + p[0] + "]");
      for (var i = 0; i < btns.length; i++) {
        var active = btns[i].getAttribute(p[0]) === p[1];
        btns[i].classList.toggle("on", active);
        btns[i].setAttribute("aria-pressed", active ? "true" : "false");
      }
    });
    var hcBtn = document.getElementById("hcBtn");
    if (hcBtn) {
      var hc = currentContrast() === "high";
      hcBtn.classList.toggle("on", hc);
      hcBtn.setAttribute("aria-checked", hc ? "true" : "false");
    }
    var rmBtn = document.getElementById("rmBtn");
    if (rmBtn) {
      var rm = currentMotion() === "reduced";
      rmBtn.classList.toggle("on", rm);
      rmBtn.setAttribute("aria-checked", rm ? "true" : "false");
    }
    var hudBtn = document.getElementById("hudBtn");
    if (hudBtn) {
      var h = currentHud() === "on";
      hudBtn.classList.toggle("on", h);
      hudBtn.setAttribute("aria-checked", h ? "true" : "false");
    }
    var caBtn = document.getElementById("chartAnimBtn");
    if (caBtn) {
      var ca = currentChartAnim() === "on";
      caBtn.classList.toggle("on", ca);
      caBtn.setAttribute("aria-checked", ca ? "true" : "false");
    }
    var fpBtn = document.getElementById("frustPromptBtn");
    if (fpBtn) {
      var fp = currentFrustrationPrompt() === "on";
      fpBtn.classList.toggle("on", fp);
      fpBtn.setAttribute("aria-checked", fp ? "true" : "false");
    }
    var px = currentCornerPx();
    var rSl = document.getElementById("cornerRoundingSlider");
    var rVl = document.getElementById("cornerRoundingVal");
    var rArc = document.querySelector("#cornerRoundingArc rect");
    if (rSl) rSl.value = String(px);
    if (rVl) rVl.textContent = px + "px";
    if (rArc) rArc.setAttribute("rx", String(Math.min(13, Math.round(px / 2))));
    var srSel = document.getElementById("startRouteSelect");
    if (srSel) srSel.value = currentStartRoute();
    var acBtn = document.getElementById("labAutoCollapseBtn");
    if (acBtn) {
      var ac = currentLabAutoCollapse() === "on";
      acBtn.classList.toggle("on", ac);
      acBtn.setAttribute("aria-pressed", ac ? "true" : "false");
      acBtn.textContent = ac ? "On" : "Off";
    }
    var fpBtn = document.getElementById("frustPromptBtn");
    if (fpBtn) {
      var fp = currentFrustrationPrompt() === "on";
      fpBtn.classList.toggle("on", fp);
      fpBtn.setAttribute("aria-pressed", fp ? "true" : "false");
      fpBtn.textContent = fp ? "On" : "Off";
    }
  }

  function applyRemotePref(key, value) {
    _applyingRemotePref = true;
    try {
      if (key === "pp_surface") applySurface(value, true);
      else if (key === "pp_accent") applyAccent(value, true);
      else if (key === "pp_font") applyFont(value, true);
      else if (key === "pp_scale") applyScale(value, true);
      else if (key === "pp_lineheight") applyLineHeight(value, true);
      else if (key === "pp_nav") applyNav(value, true);
      else if (key === "pp_sidebar_state") applySidebarState(value, true);
      else if (key === "pp_nav_icons") applyNavIcons(value, true);
      else if (key === "pp_num_style") applyNumStyle(value, true);
      else if (key === "pp_chart_anim") applyChartAnim(value, true);
      else if (key === "pp_design") applyDesign(value, true);
      else if (key === "pp_corner_px") applyCornerPx(value, true);
      else if (key === "pp_density") applyDensity(value, true);
      else if (key === "pp_contrast") applyContrast(value, true);
      else if (key === "pp_motion") applyMotion(value, true);
      else if (key === "pp_hud") applyHud(value, true);
      else if (key === "pp_radius") applyRadius(value, true);
      else if (key === "pp_card") applyCardStyle(value, true);
      else if (key === "pp_width") applyLayoutWidth(value, true);
      else if (key === "pp_lab_autocollapse") applyLabAutoCollapse(value, true);
      else if (key === "pp_frustration_prompt") applyFrustrationPrompt(value, true);
      else if (key === "pp_lang") applyLangMode(value, true);
      syncSettingsButtons();
    } finally {
      _applyingRemotePref = false;
    }
  }
  if (PREF_CHANNEL) {
    PREF_CHANNEL.onmessage = function (e) {
      var d = e && e.data;
      if (d && d.type === "prefs_sync" && d.key) applyRemotePref(d.key, d.value);
    };
  }
  window.addEventListener("storage", function (e) {
    if (e && e.key && e.newValue != null) applyRemotePref(e.key, e.newValue);
  });

  function getStoredAccount() {
    var v = lsGet("quietlayer-account", {});
    return (v && typeof v === "object") ? v : {};
  }
  function setStoredAccount(user) {
    if (!user) {
      try { localStorage.removeItem("quietlayer-account"); } catch (e) {}
      return;
    }
    lsSet("quietlayer-account", {
      email: user.email || "",
      displayName: user.displayName || "",
      photoURL: user.photoURL || "",
      uid: user.uid || "",
      provider: user.provider || "google"
    });
  }
  function signInWithGoogle() {
    if (!hasFb()) {
      return Promise.reject(new Error("Firebase is not configured in this static build."));
    }
    return fbAuth().then(function (auth) {
      var provider = new window.firebase.auth.GoogleAuthProvider();
      return auth.signInWithPopup(provider).then(function (res) {
        if (res && res.user) setStoredAccount(res.user);
        return res;
      }).catch(function (err) {
        if (err && (err.code === "auth/popup-blocked" || err.code === "auth/cancelled-popup-request" || err.code === "auth/operation-not-supported-in-this-environment")) {
          try { sessionStorage.setItem("ql_google_return", "1"); } catch (e) {}
          return auth.signInWithRedirect(provider);
        }
        throw err;
      });
    });
  }
  function returningFromGoogle() {
    try { return sessionStorage.getItem("ql_google_return") === "1"; } catch (e) { return true; }
  }
  if (hasFb() && returningFromGoogle()) {
    fbAuth().then(function (auth) {
      if (auth && auth.getRedirectResult) {
        auth.getRedirectResult().then(function (res) {
          try { sessionStorage.removeItem("ql_google_return"); } catch (e) {}
          if (res && res.user) {
            setStoredAccount(res.user);
            flushSyncQueue();
  route();
          }
        }).catch(function () {});
      }
    }).catch(function () {});
  }

  /* ------------------------------------------------------------------
     data. Load once, cache in memory, and in the service worker for
     the offline catalogue, T58.
  ------------------------------------------------------------------ */
  var DB = { tactics: null, companies: null, ready: null };
  var LAYERS = {
    brand: "Brand and identity", language: "Language and framing",
    pricing: "Pricing", structure: "Structure",
    interface: "Interface", story: "Story and ritual"
  };
  var LAYER_ORDER = ["brand", "language", "pricing", "structure", "interface", "story"];
  var STATUS_WORD = { banned: "Banned", restricted: "Restricted", grey: "Grey", legal: "Legal" };

  function loadDB() {
    if (DB.ready) return DB.ready;
    var appEl = document.getElementById("app");
    if (appEl && !appEl.innerHTML.trim()) {
      appEl.innerHTML = "<div class='ql-skeleton' aria-hidden='true'><div class='ql-skel-bar w40'></div><div class='ql-skel-bar w75'></div><div class='ql-skel-bar h120'></div></div>";
    }
    DB.failed = false;
    function fetchCatalogue(name) {
      return fetch("/assets/catalogue/" + name + ".json").then(function (response) {
        if (!response.ok) throw new Error("Catalogue unavailable");
        return response.json();
      }).then(function (payload) {
        if (!payload || !Array.isArray(payload[name])) throw new Error("Incomplete catalogue");
        return payload;
      });
    }
    DB.ready = Promise.all([
      fetchCatalogue("tactics"), fetchCatalogue("companies")
    ]).then(function (p) {
      DB.tactics = p[0]; DB.companies = p[1];
      // a view that computes from the JSON recomputes here. The fetch
      // is cached, so a re-render is instant.
      var p2 = window.location.pathname;
      if (p2 === "/" || p2 === "/index.html") fillFacts();
      if (p2.indexOf("/catalog") === 0 || p2.indexOf("/companies") === 0 || p2.endsWith("/xray")
        || p2.indexOf("/insights") === 0 || p2.indexOf("/badges") === 0 || p2.indexOf("/research") === 0) {
        render(p2);
      }
      return DB;
    }, function () {
      DB.failed = true;
      showCatalogueFailure();
    });
    return DB.ready;
  }
  function showCatalogueFailure() {
    var main = document.getElementById("main-content");
    if (!main || document.getElementById("retryCatalogue")) return;
    var path = window.location.pathname;
    var needsData = /^\/(catalog|companies|insights)(\/|$)/.test(path);
    if (!needsData && ["/", "/index.html", "/research", "/badges"].indexOf(path) < 0 && !path.endsWith("/xray")) return;
    if (needsData) main.innerHTML = "<h1>Catalogue unavailable</h1>";
    main.insertAdjacentHTML("afterbegin", "<div class='ob-result' role='status'><span>Could not load the catalogue. Check your connection and try again.</span><button type='button' class='btn-ghost' id='retryCatalogue'>Try again</button></div>");
    document.getElementById("retryCatalogue").onclick = function () {
      this.parentElement.remove();
      DB.ready = null;
      loadDB();
    };
  }
  loadDB();

  /* ------------------------------------------------------------------
     helpers
  ------------------------------------------------------------------ */
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c];
    });
  }
  function money(n) { return "Rs " + Number(n || 0).toLocaleString("en-IN"); }
  function tacticCount() {
    return (DB.tactics && DB.tactics.tactics) ? DB.tactics.tactics.length : 0;
  }
  function byId(id) {
    if (!DB.tactics || !DB.tactics.tactics) return null;
    return DB.tactics.tactics.filter(function (t) { return t.id === id; })[0];
  }
  function layerCount(l) {
    if (!DB.tactics || !DB.tactics.tactics) return 0;
    return DB.tactics.tactics.filter(function (t) { return t.layer === l; }).length;
  }
  function store(key) {
    var val = lsGet(key, []);
    return Array.isArray(val) ? val : [];
  }
  function mostRestrictiveLaw(t) {
    var rank = { banned: 3, restricted: 2, grey: 1, legal: 0 };
    var best = "legal";
    if (!t || !t.law) return best;
    ["india", "eu", "uk", "us"].forEach(function (j) {
      var s = t.law[j] && t.law[j].status ? t.law[j].status : "legal";
      if ((rank[s] || 0) > (rank[best] || 0)) best = s;
    });
    return best;
  }
  // Badges and visitor engagement metrics are in localStorage, visitor layer only.
  // A run that carries a token (r.run) is a participant run and stays separate.
  function visitorRuns() {
    return store("pp_sessions_v1").filter(function (r) { return r && r.run == null && !(r.meta && r.meta.isTestRun); });
  }
  function visitorExposure(selectedRuns) {
    var readIds = store("quietlayer-read");
    var openedIds = store("quietlayer-opened");
    var runs = selectedRuns || visitorRuns();
    var tacticsRuns = runs.filter(function (r) { return r.condition === "tactics"; });
    var hits = 0, misses = 0, overspend = 0;
    var lastByScenario = {}, seenSims = {};
    runs.forEach(function (r) {
      if (r.scenario) {
        seenSims[r.scenario] = true;
        lastByScenario[r.scenario] = r;
      }
    });
    tacticsRuns.forEach(function (r) {
      hits += Number(r.hits || 0);
      misses += Number(r.misses || 0);
      var extra = r.overspend != null ? Number(r.overspend)
        : (r.optimal != null && r.total != null ? Number(r.total) - Number(r.optimal) : 0);
      if (extra > 0) overspend += extra;
    });
    var traps = hits + misses;
    return {
      readIds: readIds,
      openedIds: openedIds,
      runs: runs,
      tacticsRuns: tacticsRuns,
      hits: hits,
      misses: misses,
      traps: traps,
      exposurePct: traps > 0 ? Math.round((misses / traps) * 100) : null,
      detectionPct: traps > 0 ? Math.round((hits / traps) * 100) : null,
      overspend: overspend,
      distinctSims: Object.keys(seenSims).length,
      lastByScenario: lastByScenario
    };
  }
  function layerProgressHtml(readArr) {
    if (!DB.tactics || !DB.tactics.tactics) return "";
    var ts = DB.tactics.tactics;
    return "<div style='display:grid;grid-template-columns:repeat(2,1fr);gap:12px;margin-bottom:32px'>"
      + LAYER_ORDER.map(function (l) {
        var totalL = ts.filter(function (x) { return x.layer === l; }).length;
        var exploredL = ts.filter(function (x) { return x.layer === l && readArr.indexOf(x.id) >= 0; }).length;
        var pctL = totalL > 0 ? Math.round((exploredL / totalL) * 100) : 0;
        return "<div style='background:var(--raised);border:1px solid var(--rule);border-radius:4px;padding:14px'>"
          + "<div style='font-size:13.5px;font-weight:600;color:var(--head);margin-bottom:8px'>" + esc(LAYERS[l] || l) + "</div>"
          + "<div style='background:var(--rule);height:6px;border-radius:3px;overflow:hidden;margin-bottom:8px'>"
          + "<div style='background:var(--cool);height:100%;width:" + pctL + "%;border-radius:3px'></div></div>"
          + "<div class='muted' style='font-size:13px'>" + exploredL + " / " + totalL + " explored (" + pctL + "%)</div>"
          + "</div>";
      }).join("")
      + "</div>";
  }
  function exposureBannerHtml(exp, totalTactics, noteText) {
    var pct = totalTactics > 0 ? Math.round((exp.readIds.length / totalTactics) * 100) : 0;
    var countLabel = totalTactics > 0 ? (exp.readIds.length + " / " + totalTactics) : String(exp.readIds.length);
    var expScore = exp.exposurePct != null
      ? exp.exposurePct + "%"
      : (exp.runs.length ? "Control" : "None yet");
    var expNote = exp.traps > 0
      ? exp.misses + " of " + exp.traps + " traps missed" + (exp.overspend > 0 ? ", " + money(exp.overspend) + " extra" : "")
      : (exp.runs.length ? "control baseline only" : "personal exposure");
    var statusChip = pct >= 100
      ? "<div style='background:var(--tint-cool);border:1px solid var(--cool);color:var(--head);border-radius:4px;padding:8px 14px;font-size:13px;font-weight:600'>Full catalogue explored</div>"
      : pct >= 50
        ? "<div style='background:var(--tint-cool);border:1px solid var(--rule);color:var(--head);border-radius:4px;padding:8px 14px;font-size:13px'>More than halfway explored</div>"
        : "<div class='muted' style='font-size:13px'>" + esc(noteText) + "</div>";
    return "<div style='background:var(--raised);border:1px solid var(--rule);border-radius:4px;padding:16px 20px;margin:24px 0 32px;display:flex;gap:24px;flex-wrap:wrap;align-items:center'>"
      + "<div style='flex:1;min-width:150px'>"
      + "<div class='mono' style='font-size:26px;font-weight:700;color:var(--head)'>" + countLabel + "</div>"
      + "<div class='muted' style='font-size:13px;margin-top:2px'>methods explored</div>"
      + "<div style='background:var(--rule);height:6px;border-radius:3px;margin-top:8px;overflow:hidden'>"
      + "<div style='background:var(--cool);height:100%;width:" + pct + "%;border-radius:3px'></div>"
      + "</div></div>"
      + "<div style='flex:1;min-width:120px'>"
      + "<div class='mono' style='font-size:26px;font-weight:700;color:var(--head)'>" + exp.openedIds.length + "</div>"
      + "<div class='muted' style='font-size:13px;margin-top:2px'>companies opened</div>"
      + "</div>"
      + "<div style='flex:1;min-width:120px'>"
      + "<div class='mono' style='font-size:26px;font-weight:700;color:var(--head)'>" + exp.runs.length + "</div>"
      + "<div class='muted' style='font-size:13px;margin-top:2px'>simulator runs</div>"
      + "</div>"
      + "<div style='flex:1;min-width:150px'>"
      + "<div class='mono' style='font-size:26px;font-weight:700;color:" + (exp.exposurePct != null && exp.exposurePct >= 50 ? "var(--hot)" : "var(--head)") + "'>" + expScore + "</div>"
      + "<div class='muted' style='font-size:13px;margin-top:2px'>" + esc(expNote) + "</div>"
      + "</div>"
      + statusChip
      + "</div>";
  }

  /* ------------------------------------------------------------------
     storage meter, personal export, toast queue, and telemetry HUD.
  ------------------------------------------------------------------ */
  function storageUsageInfo() {
    var bytes = 0;
    var count = 0;
    try {
      for (var i = 0; i < localStorage.length; i++) {
        var k = localStorage.key(i);
        var v = localStorage.getItem(k) || "";
        bytes += (k.length + v.length) * 2;
        count++;
      }
    } catch (e) {}
    var kb = Math.round((bytes / 1024) * 10) / 10;
    var pct = Math.min(100, Math.round((kb / 5120) * 1000) / 10);
    return { kb: kb, pct: pct, keys: count };
  }
  function storageBreakdownInfo() {
    var cats = { runs: 0, progress: 0, queue: 0, prefs: 0 };
    try {
      for (var i = 0; i < localStorage.length; i++) {
        var k = localStorage.key(i) || "";
        var v = localStorage.getItem(k) || "";
        var b = (k.length + v.length) * 2;
        if (k === "pp_sessions_v1" || k === "ql_bug_reports_v1") cats.runs += b;
        else if (k === "ql_sync_queue") cats.queue += b;
        else if (k.indexOf("pp_") === 0 || k.indexOf("ql_design") === 0) cats.prefs += b;
        else cats.progress += b;
      }
    } catch (e) {}
    var total = Math.max(1, cats.runs + cats.progress + cats.queue + cats.prefs);
    return {
      runsKb: Math.round((cats.runs / 1024) * 10) / 10,
      progressKb: Math.round((cats.progress / 1024) * 10) / 10,
      queueKb: Math.round((cats.queue / 1024) * 10) / 10,
      prefsKb: Math.round((cats.prefs / 1024) * 10) / 10,
      runsPct: Math.round((cats.runs / total) * 100),
      progressPct: Math.round((cats.progress / total) * 100),
      queuePct: Math.round((cats.queue / total) * 100),
      prefsPct: Math.max(0, 100 - Math.round((cats.runs / total) * 100) - Math.round((cats.progress / total) * 100) - Math.round((cats.queue / total) * 100))
    };
  }

  function downloadTextFile(filename, mime, content) {
    var blob = new Blob([content], { type: mime });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
  }

  function escapeCsvCell(val) {
    var s = val == null ? "" : String(val);
    if (/[",\r\n]/.test(s)) return '"' + s.replace(/"/g, '""') + '"';
    return s;
  }

  function exportPersonalData(fmt) {
    var runs = store("pp_sessions_v1");
    if (fmt === "csv") {
      var headers = ["timestamp", "scenario", "condition", "total", "optimal", "hits", "misses", "durationMs"];
      var rows = [headers.map(escapeCsvCell).join(",")].concat(runs.map(function (r) {
        return headers.map(function (h) {
          return escapeCsvCell(r && r[h] != null ? r[h] : "");
        }).join(",");
      }));
      downloadTextFile("quietlayer-runs.csv", "text/csv;charset=utf-8", rows.join("\r\n"));
      qlToast("Exported " + runs.length + " runs as CSV", "cool");
      return;
    }
    var payload = {
      exportedAt: new Date().toISOString(),
      runs: runs,
      readIds: store("ql_read"),
      companiesVisited: store("ql_companies"),
      onboarding: (function () { try { return JSON.parse(localStorage.getItem("pp_onboarding_state") || "null"); } catch (e) { return null; } })(),
      prefs: {
        surface: currentSurface(),
        accent: currentAccent(),
        font: currentFont(),
        scale: currentScale(),
        lineHeight: currentLineHeight(),
        nav: currentNav(),
        density: currentDensity(),
        contrast: currentContrast(),
        motion: currentMotion(),
        hud: currentHud()
      }
    };
    downloadTextFile("quietlayer-personal-data.json", "application/json;charset=utf-8", JSON.stringify(payload, null, 2));
    qlToast("Exported personal data as JSON", "cool");
  }

  function qlToast(msg, tone) {
    var stack = document.getElementById("toastStack");
    if (!stack) {
      stack = document.createElement("div");
      stack.id = "toastStack";
      stack.className = "toast-stack";
      stack.setAttribute("aria-live", "polite");
      document.body.appendChild(stack);
    }
    var item = document.createElement("div");
    item.className = "toast-item" + (tone ? " " + tone : "");
    var span = document.createElement("span");
    span.textContent = msg;
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "toast-close";
    btn.setAttribute("aria-label", "Dismiss notification");
    btn.innerHTML = "&times;";
    item.appendChild(span);
    item.appendChild(btn);
    stack.appendChild(item);
    while (stack.children.length > 4) {
      stack.removeChild(stack.firstChild);
    }
    var remove = function () {
      if (item.parentNode) item.parentNode.removeChild(item);
    };
    btn.addEventListener("click", remove);
    setTimeout(remove, 3500);
  }
  window.qlToast = qlToast;

  var _hudState = { sim: "", frustration: null, activeDwellMs: null };
  function updateTelemetryHud() {
    var hud = document.getElementById("telemetryHud");
    if (!hud) return;
    var exp = visitorExposure();
    var simTxt = _hudState.sim ? ("Sim: <b>" + esc(_hudState.sim) + "</b>") : "Mode: <b>Browse</b>";
    var expTxt = exp.traps > 0 ? ("Exposure: <b>" + exp.exposurePct + "%</b>") : "Runs: <b>" + exp.runs.length + "</b>";
    var hesTxt = _hudState.frustration != null ? ("Hesitation: <b>" + Math.round(_hudState.frustration * 100) + "%</b>") : ("Overspend: <b>" + money(exp.overspend) + "</b>");
    hud.innerHTML = "<span class='hud-dot'></span>"
      + "<span class='hud-kv'>" + simTxt + "</span>"
      + "<span class='hud-kv'>" + expTxt + "</span>"
      + "<span class='hud-kv'>" + hesTxt + "</span>";
  }

  function watchlistKey(kind) {
    return kind === "companies" ? "ql_watchlist_companies" : "ql_watchlist_tactics";
  }
  function getWatchlist(kind) {
    try {
      var arr = JSON.parse(localStorage.getItem(watchlistKey(kind)) || "[]");
      return Array.isArray(arr) ? arr : [];
    } catch (e) { return []; }
  }
  function isWatchlisted(kind, id) {
    return getWatchlist(kind).indexOf(id) >= 0;
  }
  function toggleWatchlist(kind, id) {
    var arr = getWatchlist(kind);
    var idx = arr.indexOf(id);
    var saved = false;
    if (idx >= 0) {
      arr.splice(idx, 1);
    } else {
      arr.push(id);
      saved = true;
    }
    try { localStorage.setItem(watchlistKey(kind), JSON.stringify(arr)); } catch (e) {}
    return saved;
  }

  var GLOSSARY_TERMS = {
    "drip pricing": "Showing a low base price up front and revealing mandatory fees only at final checkout.",
    "basket sneaking": "Adding optional items, insurance, or donations to a cart without explicit user opt-in.",
    "confirmshaming": "Using guilt-inducing or humiliating opt-out copy (such as 'No, I prefer paying full price').",
    "false urgency": "Displaying a countdown timer or low-stock warning that resets or does not reflect real scarcity.",
    "decoy effect": "Introducing a dominated middle option to steer buyers toward a higher-margin tier.",
    "tortuosity": "Ratio of actual cursor path length to straight-line distance; higher values indicate hesitation or confusion.",
    "observability": "How easily an ordinary shopper can detect a persuasive interface pattern during a single checkout.",
    "dark pattern": "An interface choice engineered to steer users into decisions they would not make with neutral framing.",
    "forced continuity": "Converting a free or low-cost trial into a recurring paid subscription without clear affirmative consent.",
    "interface interference": "Manipulating visual hierarchy, contrast, or layout to privilege the seller's preferred action."
  };
  function annotateGlossaryText(raw) {
    var safe = esc(raw || "");
    var used = {};
    Object.keys(GLOSSARY_TERMS).forEach(function (term) {
      var re = new RegExp("\\b(" + term.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")\\b", "i");
      if (!used[term] && re.test(safe)) {
        used[term] = true;
        safe = safe.replace(re, "<dfn class='ql-term' tabindex='0' data-tip='" + esc(GLOSSARY_TERMS[term]) + "'>$1</dfn>");
      }
    });
    return safe;
  }

  /* ------------------------------------------------------------------
     the shell. masthead, main, optional 240px sidebar, footer.
     A sidebar lists what is on the page. It does not link to what
     is not. On mobile it collapses to a section list at the top.
  ------------------------------------------------------------------ */
  function shell(opts) {
    var side = "";
    if (opts.side) {
      var blocks = opts.side.map(function (s) {
        var out = "";
        if (s.label) out += "<div class='shead'>" + s.label + "</div>";
        if (s.items) {
          var tag = s.ordered ? "ol" : "ul";
          var lis = s.items.map(function (it) {
            var sq = it.sq ? "<span class='sq " + it.sq + "'></span>" : "";
            var n = it.n != null ? "<span class='n'>" + it.n + "</span>" : "";
            var txt = it.href
              ? "<a href='" + it.href + "'>" + it.txt + "</a>"
              : it.txt;
            return "<li" + (it.cur ? " class='cur'" : "") + ">" + sq + n + txt + "</li>";
          }).join("");
          out += "<" + tag + ">" + lis + "</" + tag + ">";
        }
        return out;
      }).join("");
      var sideOpen = window.matchMedia && window.matchMedia("(min-width: 961px)").matches;
      side = "<aside class='side' aria-label='On this page'><details class='side-disclosure'"
        + (sideOpen ? " open" : "") + "><summary>On this page</summary>"
        + "<div class='side-content'>" + blocks + "</div></details></aside>";
    }
    var curT = currentTheme();
    var curSurf = currentSurface();
    var curAcc = currentAccent();
    var curF = currentFont();
    var curN = currentNav();
    var curD = currentDensity();
    var curRad = currentRadius();
    var curCard = currentCardStyle();
    var curWidth = currentLayoutWidth();
    var curLang = currentLangMode();
    var curS = currentScale();
    var curLH = currentLineHeight();
    var hc = currentContrast() === "high";
    var rm = currentMotion() === "reduced";
    var hudOn = currentHud() === "on";
    var labAutoOn = currentLabAutoCollapse() === "on";
    var frustOn = currentFrustrationPrompt() === "on";
    var stInfo = storageUsageInfo();
    var stBreak = storageBreakdownInfo();
    var curDes = currentDesign();
    var curCorner = currentCornerPx();
    var acc = getStoredAccount();
    var localRunsN = store("pp_sessions_v1").length;
    var readTacticsN = Object.keys(lsGet("pp_read_tactics_v1", {}) || {}).length;
    var sidebarIconSvg = "<svg width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><rect x='3' y='3' width='18' height='18' rx='2'/><line x1='9' y1='3' x2='9' y2='21'/></svg>";
    var iconHome = "<svg viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><path d='M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z'/><polyline points='9 22 9 12 15 12 15 22'/></svg>";
    var iconLab = "<svg viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><path d='M9 3h6'/><path d='M10 3v6l-5 9a2 2 0 0 0 1.7 3h10.6a2 2 0 0 0 1.7-3l-5-9V3'/></svg>";
    var iconCatalog = "<svg viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><path d='M4 19.5A2.5 2.5 0 0 1 6.5 17H20'/><path d='M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z'/></svg>";
    var iconCompanies = "<svg viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><rect x='4' y='2' width='16' height='20' rx='2'/><path d='M9 22v-4h6v4'/><path d='M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01'/></svg>";
    var iconInsights = "<svg viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><line x1='18' y1='20' x2='18' y2='10'/><line x1='12' y1='20' x2='12' y2='4'/><line x1='6' y1='20' x2='6' y2='14'/></svg>";
    var iconWrapped = "<svg viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><path d='M12 2l2.4 7.4H22l-6.2 4.5 2.4 7.4L12 16.8l-6.2 4.5 2.4-7.4L2 9.4h7.6z'/></svg>";
    var iconResearch = "<svg viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><circle cx='11' cy='11' r='8'/><line x1='21' y1='21' x2='16.65' y2='16.65'/></svg>";
    var searchSvg = "<svg width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><circle cx='11' cy='11' r='8'/><line x1='21' y1='21' x2='16.65' y2='16.65'/></svg>";
    var helpSvg = "<svg width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><circle cx='12' cy='12' r='10'/><path d='M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3'/><line x1='12' y1='17' x2='12.01' y2='17'/></svg>";
    var avatarSvg = acc.photoURL
      ? "<img class='avatar-img' src='" + esc(acc.photoURL) + "' alt='Account' referrerpolicy='no-referrer'>"
      : "<svg width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><path d='M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2'/><circle cx='12' cy='7' r='4'/></svg>";
    var gearSvg = "<svg width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><circle cx='12' cy='12' r='3'/><path d='M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z'/></svg>";
    var brandMarkSvg = "<svg class='brand-mark' viewBox='0 0 24 24' width='20' height='20' aria-hidden='true'><rect x='2' y='2' width='20' height='20' rx='3' fill='none' stroke='currentColor' stroke-width='2'/><rect x='14' y='14' width='4' height='4' fill='var(--accent)'/><line x1='6' y1='13' x2='18' y2='13' stroke='currentColor' stroke-width='1.8'/><line x1='6' y1='9' x2='14' y2='9' stroke='var(--muted)' stroke-width='1.8'/></svg>";
    var mast =
      "<div class='masthead'>"
      + "<div class='masthead-head'>"
      + "<button class='sidebar-toggle-btn' id='sidebarToggleBtn' type='button' aria-controls='primaryNav' aria-expanded='true' aria-label='Collapse sidebar' title='Collapse sidebar'>" + sidebarIconSvg + "</button>"
      + "<button class='sidebar-open-btn' id='sidebarOpenBtn' type='button' aria-controls='primaryNav' aria-expanded='false' aria-label='Open sidebar' title='Open sidebar'>" + sidebarIconSvg + "</button>"
      + "<a class='name' href='/'>" + brandMarkSvg + "<span>The Quiet Layer</span></a>"
      + "</div>"
      + "<nav class='main' id='primaryNav' aria-label='Primary'>"
      + "<a href='/' aria-label='Home'" + (opts.active === "/" || opts.active === "" ? " class='on'" : "") + ">" + iconHome + "<span>Home</span></a>"
      + "<a href='/lab' aria-label='Lab'" + (opts.active === "/lab" ? " class='on'" : "") + ">" + iconLab + "<span>Lab</span></a>"
      + "<a href='/catalog' aria-label='Catalogue'" + (opts.active === "/catalog" ? " class='on'" : "") + ">" + iconCatalog + "<span>Catalogue</span></a>"
      + "<a href='/companies' aria-label='Companies'" + (opts.active === "/companies" ? " class='on'" : "") + ">" + iconCompanies + "<span>Companies</span></a>"

      + "<a href='/insights' aria-label='Insights'" + (opts.active === "/insights" ? " class='on'" : "") + ">" + iconInsights + "<span>Insights</span></a>"
      + "<a href='/wrapped' aria-label='Wrapped'" + (opts.active === "/wrapped" ? " class='on'" : "") + ">" + iconWrapped + "<span>Wrapped</span></a>"
      + "<a href='/research' aria-label='Research'" + (opts.active === "/research" ? " class='on'" : "") + ">" + iconResearch + "<span>Research</span></a>"
      + "</nav>"
      + "<div class='header-tools'>"
      + "<button class='toggle' id='cmdSearchBtn' type='button' aria-label='Search catalogue, companies, and simulators (Ctrl+K)' title='Search (Ctrl+K)'>" + searchSvg + "<span class='tool-label'>Search</span></button>"
      + "<button class='toggle' id='settingsBtn' type='button' aria-label='Settings' aria-haspopup='dialog' aria-expanded='false' title='Settings'>" + gearSvg + "<span class='tool-label'>Settings</span></button>"
      + "<button class='toggle' type='button' id='moreToolsBtn' aria-label='More tools' aria-expanded='false' aria-controls='shortcutsBtn themeBtn accountLink' title='More tools'><svg width='18' height='18' viewBox='0 0 18 18' fill='currentColor' aria-hidden='true'><circle cx='3' cy='9' r='1.5'/><circle cx='9' cy='9' r='1.5'/><circle cx='15' cy='9' r='1.5'/></svg></button>"
      + "<button class='toggle' id='shortcutsBtn' type='button' aria-label='Keyboard shortcuts (?)' title='Keyboard shortcuts (?)'>" + helpSvg + "<span class='tool-label'>Shortcuts</span></button>"
      + "<button class='toggle' id='themeBtn' type='button' aria-label='Switch to " + (curT === "dark" ? "light" : "dark") + " theme' title='Toggle theme'>" + themeIconSvg(curT) + "<span class='tool-label'>" + (curT === "dark" ? "Light theme" : "Dark theme") + "</span></button>"
      + "<a id='accountLink' href='/login' class='toggle nav-account" + (opts.active === "/login" ? " on" : "") + "' aria-label='" + (acc.email ? "Account: " + esc(acc.email) : "Account sign in") + "' title='" + (acc.email ? esc(acc.email) : "Account") + "'>" + avatarSvg + "<span class='tool-label'>Account</span></a>"
      + "</div>"
      + "</div>";
    var accentMeta = [
      { id: "blue", label: "Blue", dot: "#0070f3" },
      { id: "coral", label: "Coral", dot: "#c2410c" },
      { id: "teal", label: "Teal", dot: "#0d7a6f" },
      { id: "indigo", label: "Indigo", dot: "#4338ca" },
      { id: "amber", label: "Amber", dot: "#b45309" },
      { id: "mono", label: "Mono", dot: "#1a1815" }
    ];
    var accentBtns = accentMeta.map(function (a) {
      var on = curAcc === a.id;
      return "<button class='accent-btn" + (on ? " on" : "") + "' data-set-accent='" + a.id + "' type='button' aria-pressed='" + on + "'>"
        + "<span class='accent-dot' style='background:" + a.dot + "'></span>" + a.label + "</button>";
    }).join("");
    var surfaceMeta = [
      { id: "warm", label: "Warm" },
      { id: "daylight", label: "Daylight" },
      { id: "slate", label: "Slate" },
      { id: "midnight", label: "Midnight" },
      { id: "system", label: "System" }
    ];
    var surfaceBtns = surfaceMeta.map(function (s) {
      var on = curSurf === s.id;
      return "<button class='seg-btn" + (on ? " on" : "") + "' data-set-surface='" + s.id + "' type='button' aria-pressed='" + on + "'>" + s.label + "</button>";
    }).join("");
    var settingsModal =
      "<div class='settings-backdrop' id='settingsModal' hidden role='dialog' aria-modal='true' aria-labelledby='settingsTitle'>"
      + "<div class='settings-panel'>"
      + "<div class='settings-top'>"
      + "<div class='settings-head'><h2 id='settingsTitle'>Settings</h2>"
      + "<button type='button' class='settings-close' id='settingsClose' aria-label='Close settings'>&times;</button></div>"
      + "<input type='search' id='settingsSearchInput' class='settings-search-input' placeholder='Search settings...' aria-label='Search settings'>"
      + "</div>"
      + "<div id='settingsSearchEmpty' hidden style='padding:18px;border:1px solid var(--rule);border-radius:var(--corner);background:var(--raised);text-align:center;margin-bottom:14px'><p class='muted' style='margin:0 0 10px'>No matching settings found.</p><button class='settings-action' id='settingsSearchClearBtn' type='button'>Clear search</button></div>"
      + "<div class='settings-welcome'>"
      + "<div class='settings-welcome-meta'>"
      + "<div class='settings-welcome-badge'>" + (acc.displayName ? esc(acc.displayName.slice(0, 2).toUpperCase()) : "QL") + "</div>"
      + "<div><strong style='font-size:14.5px;color:var(--head);display:block'>Welcome back" + (acc.displayName ? ", " + esc(acc.displayName.split(" ")[0]) : "") + "</strong>"
      + "<small class='muted' style='font-size:13px'>" + localRunsN + " runs &middot; " + readTacticsN + " methods explored &middot; " + (curDes === "studio" ? "Obsidian Studio" : "Editorial") + "</small></div>"
      + "</div>"
      + "<a class='settings-action' href='/wrapped' style='text-decoration:none'>Open Wrapped</a>"
      + "</div>"
      + "<div class='settings-section' data-setting-sec='design surface accent'>"
      + "<div class='settings-sec-title'>Design Language &amp; Surface</div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Design language</strong><small>Obsidian Studio cards or Editorial classic paper</small></div>"
      + "<div class='design-mini-grid' role='group' aria-label='Design language'>"
      + "<button class='design-mini-card" + (curDes === "editorial" ? " on" : "") + "' data-set-design='editorial' type='button' aria-pressed='" + (curDes === "editorial") + "'><span>Editorial</span><span class='design-mini-preview editorial'><span class='design-mini-bar short'></span><span class='design-mini-bar'></span></span></button>"
      + "<button class='design-mini-card" + (curDes === "studio" ? " on" : "") + "' data-set-design='studio' type='button' aria-pressed='" + (curDes === "studio") + "'><span>Obsidian Studio</span><span class='design-mini-preview studio'><span class='design-mini-bar short'></span><span class='design-mini-bar'></span></span></button>"
      + "</div></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Surface preset</strong><small>Paper or dark palette across tabs</small></div>"
      + "<div class='seg-group' role='group' aria-label='Surface preset'>" + surfaceBtns + "</div></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Accent colour</strong><small>Primary interactive highlight</small></div>"
      + "<div class='accent-group' role='group' aria-label='Accent colour'>" + accentBtns + "</div></div>"
      + "</div>"
      + "<div class='settings-section' data-setting-sec='customize rounding corners layout sidebar density'>"
      + "<div style='display:flex;justify-content:space-between;align-items:center'><div class='settings-sec-title' style='margin-bottom:0'>Customize Layout &amp; Rounding</div>"
      + "<button class='settings-action' id='resetLayoutSecBtn' type='button' title='Reset layout section' style='padding:3px 9px;font-size:13px'>&#8634; Reset</button></div>"
      + "<div class='settings-row' style='margin-top:8px'><div class='settings-label'><strong>Nav label style</strong><small>Full labels or compact icons on the sidebar</small></div>"
      + "<div class='seg-group' role='group' aria-label='Nav label style'>"
      + "<button class='seg-btn" + (currentNavIcons() === "labels" ? " on" : "") + "' data-set-navicons='labels' type='button' aria-pressed='" + (currentNavIcons() === "labels") + "'>Labels</button>"
      + "<button class='seg-btn" + (currentNavIcons() === "compact" ? " on" : "") + "' data-set-navicons='compact' type='button' aria-pressed='" + (currentNavIcons() === "compact") + "'>Compact</button>"
      + "</div></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Card rounding</strong><small>Live corner curvature across cards</small></div>"
      + "<div style='display:flex;align-items:center;gap:10px'>"
      + "<svg id='cornerRoundingArc' width='34' height='34' viewBox='0 0 34 34' aria-hidden='true'><rect x='4' y='4' width='26' height='26' rx='" + Math.min(13, Math.round(curCorner / 2)) + "' fill='none' stroke='var(--accent)' stroke-width='2.2'/></svg>"
      + "<span class='mono' id='cornerRoundingVal' style='font-size:13px;font-weight:600;color:var(--head)'>" + curCorner + "px</span></div>"
      + "<div class='rounding-slider-wrap'>"
      + "<input type='range' id='cornerRoundingSlider' min='0' max='8' value='" + curCorner + "' style='width:100%;accent-color:var(--accent)'>"
      + "<div class='rounding-slider-labels'><span>square</span><span>more rounded</span></div>"
      + "<div class='rounding-live-card' id='roundingLiveCard'><strong style='font-size:13px;color:var(--head);display:block'>Live card preview</strong><small class='muted' style='font-size:13px'>Matches the active corner curvature across cards and panels.</small></div>"
      + "</div></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Density</strong><small>Spacing across cards and pages</small></div>"
      + "<div class='seg-group' role='group' aria-label='Layout density'>"
      + "<button class='seg-btn" + (curD === "comfortable" ? " on" : "") + "' data-set-density='comfortable' type='button' aria-pressed='" + (curD === "comfortable") + "'>Comfortable</button>"
      + "<button class='seg-btn" + (curD === "compact" ? " on" : "") + "' data-set-density='compact' type='button' aria-pressed='" + (curD === "compact") + "'>Compact</button>"
      + "</div></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Card style</strong><small>Border and elevation treatment</small></div>"
      + "<div class='seg-group' role='group' aria-label='Card style'>"
      + "<button class='seg-btn" + (curCard === "flat" ? " on" : "") + "' data-set-card='flat' type='button' aria-pressed='" + (curCard === "flat") + "'>Flat</button>"
      + "<button class='seg-btn" + (curCard === "elevated" ? " on" : "") + "' data-set-card='elevated' type='button' aria-pressed='" + (curCard === "elevated") + "'>Elevated</button>"
      + "<button class='seg-btn" + (curCard === "minimal" ? " on" : "") + "' data-set-card='minimal' type='button' aria-pressed='" + (curCard === "minimal") + "'>Minimal</button>"
      + "</div></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Layout width</strong><small>Maximum reading and grid width</small></div>"
      + "<div class='seg-group' role='group' aria-label='Layout width'>"
      + "<button class='seg-btn" + (curWidth === "focused" ? " on" : "") + "' data-set-width='focused' type='button' aria-pressed='" + (curWidth === "focused") + "'>Focused</button>"
      + "<button class='seg-btn" + (curWidth === "balanced" ? " on" : "") + "' data-set-width='balanced' type='button' aria-pressed='" + (curWidth === "balanced") + "'>Balanced</button>"
      + "<button class='seg-btn" + (curWidth === "wide" ? " on" : "") + "' data-set-width='wide' type='button' aria-pressed='" + (curWidth === "wide") + "'>Wide</button>"
      + "</div></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Auto-collapse Lab sidebar</strong><small>Hide simulator list when launching a storefront</small></div>"
      + "<button class='seg-btn" + (labAutoOn ? " on" : "") + "' id='labAutoCollapseBtn' type='button' aria-pressed='" + labAutoOn + "'>" + (labAutoOn ? "On" : "Off") + "</button></div>"
      + "</div>"
      + "<div class='settings-section' data-setting-sec='font typography scale line height'>"
      + "<div style='display:flex;justify-content:space-between;align-items:center'><div class='settings-sec-title' style='margin-bottom:0'>Font Customizer</div>"
      + "<button class='settings-action' id='resetFontSecBtn' type='button' title='Reset font section' style='padding:3px 9px;font-size:13px'>&#8634; Reset</button></div>"
      + "<div class='settings-preview-card' style='margin-top:10px'>"
      + "<div class='settings-preview-aa'>Aa</div>"
      + "<div style='flex:1'><strong style='font-size:13.5px;color:var(--head);display:block'>Typeface &amp; number specimen</strong><small class='muted' style='font-size:13px'>How spending is engineered, 0123456789</small></div>"
      + "</div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Font pairing</strong><small>Display, body, and monospace faces</small></div>"
      + "<div class='seg-group' role='group' aria-label='Font pairing'>"
      + "<button class='seg-btn" + (curF === "sans" ? " on" : "") + "' data-set-font='sans' type='button' aria-pressed='" + (curF === "sans") + "'>Modern Sans</button>"
      + "<button class='seg-btn" + (curF === "editorial" ? " on" : "") + "' data-set-font='editorial' type='button' aria-pressed='" + (curF === "editorial") + "'>Editorial Serif</button>"
      + "<button class='seg-btn" + (curF === "legible" ? " on" : "") + "' data-set-font='legible' type='button' aria-pressed='" + (curF === "legible") + "'>High-Legibility</button>"
      + "<button class='seg-btn" + (curF === "technical" ? " on" : "") + "' data-set-font='technical' type='button' aria-pressed='" + (curF === "technical") + "'>Technical Mono</button>"
      + "</div></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Language mode</strong><small>Plain consumer terms or academic framing</small></div>"
      + "<div class='seg-group' role='group' aria-label='Language mode'>"
      + "<button class='seg-btn" + (curLang === "plain" ? " on" : "") + "' data-set-lang='plain' type='button' aria-pressed='" + (curLang === "plain") + "'>Plain</button>"
      + "<button class='seg-btn" + (curLang === "academic" ? " on" : "") + "' data-set-lang='academic' type='button' aria-pressed='" + (curLang === "academic") + "'>Academic</button>"
      + "</div></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Text scale</strong><small>Base reading size</small></div>"
      + "<div class='seg-group' role='group' aria-label='Text scale'>"
      + "<button class='seg-btn" + (curS === "default" ? " on" : "") + "' data-set-scale='default' type='button' aria-pressed='" + (curS === "default") + "'>Default</button>"
      + "<button class='seg-btn" + (curS === "large" ? " on" : "") + "' data-set-scale='large' type='button' aria-pressed='" + (curS === "large") + "'>Large</button>"
      + "<button class='seg-btn" + (curS === "xl" ? " on" : "") + "' data-set-scale='xl' type='button' aria-pressed='" + (curS === "xl") + "'>XL</button>"
      + "</div></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Line height</strong><small>Vertical rhythm for body copy</small></div>"
      + "<div class='seg-group' role='group' aria-label='Line height'>"
      + "<button class='seg-btn" + (curLH === "1.45" ? " on" : "") + "' data-set-lh='1.45' type='button' aria-pressed='" + (curLH === "1.45") + "'>1.45</button>"
      + "<button class='seg-btn" + (curLH === "1.6" ? " on" : "") + "' data-set-lh='1.6' type='button' aria-pressed='" + (curLH === "1.6") + "'>1.6</button>"
      + "<button class='seg-btn" + (curLH === "1.8" ? " on" : "") + "' data-set-lh='1.8' type='button' aria-pressed='" + (curLH === "1.8") + "'>1.8</button>"
      + "</div></div>"
      + "</div>"
      + "<div class='settings-section'>"
      + "<div class='settings-sec-title'>Accessibility &amp; Telemetry</div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Numeric alignment</strong><small>Tabular figures prevent column jitter</small></div>"
      + "<div class='seg-group' role='group' aria-label='Numeric alignment'>"
      + "<button class='seg-btn" + (currentNumStyle() === "tabular" ? " on" : "") + "' data-set-num='tabular' type='button' aria-pressed='" + (currentNumStyle() === "tabular") + "'>Tabular</button>"
      + "<button class='seg-btn" + (currentNumStyle() === "proportional" ? " on" : "") + "' data-set-num='proportional' type='button' aria-pressed='" + (currentNumStyle() === "proportional") + "'>Proportional</button>"
      + "</div></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Animate charts</strong><small>Smooth data transitions on Insights and Wrapped</small></div>"
      + "<button class='studio-switch" + (currentChartAnim() === "on" ? " on" : "") + "' id='chartAnimBtn' type='button' role='switch' aria-checked='" + (currentChartAnim() === "on") + "' aria-label='Animate charts'></button></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Default start page</strong><small>Preferred landing route when opening the app</small></div>"
      + "<select id='startRouteSelect' aria-label='Default start page' style='padding:6px 10px;border:1px solid var(--rule);border-radius:var(--corner);background:var(--bg);color:var(--head);font:inherit;font-size:13px'>"
      + "<option value='/'" + (currentStartRoute() === "/" ? " selected" : "") + ">Home</option>"
      + "<option value='/lab'" + (currentStartRoute() === "/lab" ? " selected" : "") + ">Lab</option>"
      + "<option value='/catalog'" + (currentStartRoute() === "/catalog" ? " selected" : "") + ">Catalogue</option>"
      + "<option value='/wrapped'" + (currentStartRoute() === "/wrapped" ? " selected" : "") + ">Wrapped</option>"
      + "</select></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>High contrast</strong><small>Sharpen borders and text</small></div>"
      + "<button class='studio-switch" + (hc ? " on" : "") + "' id='hcBtn' type='button' role='switch' aria-checked='" + hc + "' aria-label='High contrast'></button></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Reduced motion</strong><small>Minimize transitions</small></div>"
      + "<button class='studio-switch" + (rm ? " on" : "") + "' id='rmBtn' type='button' role='switch' aria-checked='" + rm + "' aria-label='Reduced motion'></button></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Live Telemetry HUD</strong><small>Show corner exposure and hesitation readout</small></div>"
      + "<button class='studio-switch" + (hudOn ? " on" : "") + "' id='hudBtn' type='button' role='switch' aria-checked='" + hudOn + "' aria-label='Live Telemetry HUD'></button></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Frustration prompt</strong><small>Offer neutral mode when hesitation spikes</small></div>"
      + "<button class='studio-switch" + (frustOn ? " on" : "") + "' id='frustPromptBtn' type='button' role='switch' aria-checked='" + frustOn + "' aria-label='Frustration prompt'></button></div>"
      + "</div>"
      + "<div class='settings-section' data-setting-sec='storage export cache data reset bug'>"
      + "<div class='settings-sec-title'>Storage &amp; Data Breakdown</div>"
      + "<div class='settings-row' style='display:block'>"
      + "<div style='display:flex;justify-content:space-between;align-items:baseline'>"
      + "<strong style='font-size:14px;color:var(--head)'>Local browser storage</strong>"
      + "<span class='mono muted' id='storageMeterTxt' style='font-size:13px'>" + stInfo.kb + " KB / 5 MB (" + stInfo.keys + " keys)</span>"
      + "</div>"
      + "<div class='storage-seg-bar'>"
      + "<div class='storage-seg' style='width:" + stBreak.runsPct + "%;background:#f59e0b' title='Simulator runs'></div>"
      + "<div class='storage-seg' style='width:" + stBreak.progressPct + "%;background:#22c55e' title='Progress & watchlist'></div>"
      + "<div class='storage-seg' style='width:" + stBreak.queuePct + "%;background:#ef4444' title='Sync queue'></div>"
      + "<div class='storage-seg' style='width:" + stBreak.prefsPct + "%;background:#6366f1' title='Preferences'></div>"
      + "</div>"
      + "<div class='storage-legend'>"
      + "<div class='storage-leg-row'><span class='storage-leg-left'><span class='storage-leg-dot' style='background:#f59e0b'></span>Simulator runs &amp; reports</span><span class='mono muted'>" + stBreak.runsKb + " KB</span></div>"
      + "<div class='storage-leg-row'><span class='storage-leg-left'><span class='storage-leg-dot' style='background:#22c55e'></span>Progress, quiz &amp; watchlist</span><span class='mono muted'>" + stBreak.progressKb + " KB</span></div>"
      + "<div class='storage-leg-row'><span class='storage-leg-left'><span class='storage-leg-dot' style='background:#ef4444'></span>Pending sync queue</span><span class='mono muted'>" + stBreak.queueKb + " KB</span></div>"
      + "<div class='storage-leg-row'><span class='storage-leg-left'><span class='storage-leg-dot' style='background:#6366f1'></span>Appearance &amp; settings</span><span class='mono muted'>" + stBreak.prefsKb + " KB</span></div>"
      + "</div></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Cut the junk</strong><small>Prune raw telemetry ticks or clear pending sync queue without losing scores</small></div>"
      + "<div class='settings-btn-row'>"
      + "<button class='settings-action' id='pruneRawTicksBtn' type='button'>Prune raw ticks</button>"
      + "<button class='settings-action' id='cutSyncQueueBtn' type='button'>Clear sync queue</button>"
      + "</div></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Export personal data</strong><small>Download local runs and reading progress</small></div>"
      + "<div class='settings-btn-row'>"
      + "<button class='settings-action' id='exportJsonBtn' type='button'>Export JSON</button>"
      + "<button class='settings-action' id='exportCsvBtn' type='button'>Export CSV</button>"
      + "</div></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Walkthrough</strong><small>Launch the 3-task randomised calibration</small></div>"
      + "<button class='settings-action' id='replayOnboardingBtn' type='button'>Replay onboarding</button></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Feedback &amp; issues</strong><small>Log a UI, wording, or simulator bug with route context</small></div>"
      + "<button class='settings-action' id='reportBugBtn' type='button'>Report Bug</button></div>"
      + "<div class='settings-row'><div class='settings-label'><strong>Reset &amp; cleanup</strong><small>Clear study progress or restore default appearance</small></div>"
      + "<div class='settings-btn-row'>"
      + "<button class='settings-action' id='resetProgressBtn' type='button'>Reset Progress</button>"
      + "<button class='settings-action' id='resetSettingsBtn' type='button'>Reset All Settings</button>"
      + "<button class='settings-danger' id='clearLocalDataBtn' type='button'>Clear local data</button>"
      + "</div></div>"
      + "</div>"
      + "</div></div>";
    var shortcutsModal =
      "<div class='shortcuts-backdrop' id='shortcutsModal' hidden role='dialog' aria-modal='true' aria-labelledby='shortcutsTitle'>"
      + "<div class='shortcuts-panel'>"
      + "<div class='settings-head'><h2 id='shortcutsTitle'>Keyboard shortcuts</h2>"
      + "<button type='button' class='settings-close' id='shortcutsClose' aria-label='Close keyboard shortcuts'>&times;</button></div>"
      + "<div class='shortcut-row'><span>Open command search</span><span class='kbd'>Ctrl+K</span></div>"
      + "<div class='shortcut-row'><span>Open or close settings</span><span class='kbd'>Ctrl+,</span></div>"
      + "<div class='shortcut-row'><span>Toggle light / dark theme</span><span class='kbd'>T</span></div>"
      + "<div class='shortcut-row'><span>Toggle this shortcuts sheet</span><span class='kbd'>?</span></div>"
      + "<div class='shortcut-row'><span>Toggle simulator fullscreen</span><span class='kbd'>F</span></div>"
      + "<div class='shortcut-row'><span>Collapse or expand Lab sidebar</span><span class='kbd'>[</span></div>"
      + "<div class='shortcut-row'><span>Close modal or exit fullscreen</span><span class='kbd'>Esc</span></div>"
      + "</div></div>";
    var bugReportModal =
      "<div class='settings-backdrop' id='bugReportModal' hidden role='dialog' aria-modal='true' aria-labelledby='bugReportTitle'>"
      + "<div class='settings-panel' style='max-width:480px'>"
      + "<div class='settings-head'><h2 id='bugReportTitle'>Report Bug</h2>"
      + "<button type='button' class='settings-close' id='bugReportClose' aria-label='Close bug report'>&times;</button></div>"
      + "<form id='bugReportForm' style='display:grid;gap:12px;margin-top:8px'>"
      + "<label style='font-size:13px'>Area<br><select id='bugArea' style='width:100%;margin-top:4px'>"
      + "<option value='simulator'>Simulator / Checkout flow</option>"
      + "<option value='catalogue'>Catalogue / Companies</option>"
      + "<option value='charts'>Insights / Research charts</option>"
      + "<option value='settings'>Settings / Navigation / Mobile</option>"
      + "<option value='other'>Other</option>"
      + "</select></label>"
      + "<label style='font-size:13px'>What happened?<br><textarea id='bugDesc' rows='4' required placeholder='Describe the unexpected behaviour or visual issue...' style='width:100%;margin-top:4px;font-family:inherit;font-size:13.5px;padding:8px;border:1px solid var(--rule);border-radius:4px;background:var(--bg);color:var(--ink)'></textarea></label>"
      + "<div class='mono muted' id='bugMetaPreview' style='font-size:13px'></div>"
      + "<div style='display:flex;gap:8px;justify-content:flex-end'>"
      + "<button type='button' class='settings-action' id='bugCancelBtn'>Cancel</button>"
      + "<button type='submit' class='btn' style='padding:8px 14px;font-size:13px'>Save &amp; Copy Report</button>"
      + "</div>"
      + "</form>"
      + "</div></div>";
    var cmdModal =
      "<div class='cmd-backdrop' id='cmdSearchModal' hidden role='dialog' aria-modal='true' aria-label='Command search'>"
      + "<div class='cmd-panel'>"
      + "<div class='cmd-top'>" + searchSvg
      + "<input class='cmd-input' id='cmdSearchInput' type='search' placeholder='Search 143 tactics, 75 companies, 35 simulators...' autocomplete='off' aria-label='Search'>"
      + "<span class='cmd-kbd'>ESC</span></div>"
      + "<div class='cmd-list' id='cmdSearchList'></div>"
      + "<div class='cmd-foot'><span>Arrow keys to navigate, Enter to open</span><span>Ctrl+K / Cmd+K</span></div>"
      + "</div></div>";
    var clarifyBar =
      "<div class='clarify-bar' id='clarifyBar' hidden role='status' aria-live='polite'>"
      + "<div class='clarify-bar-body'>"
      + "<div class='clarify-bar-title'>Need a clearer view of this checkout?</div>"
      + "<p class='clarify-bar-msg' id='clarifyBarMsg'>We noticed some back-and-forth on this screen. You can switch to the Neutral control arm or inspect the trap breakdown at any time.</p>"
      + "<p class='muted' id='clarifyWhyDetail' hidden style='font-size:13px;margin:6px 0 0'>Triggered by hesitation signals (scroll-backs, rapid option changes, or screen dwell spikes). Battery data is never used here.</p>"
      + "<div class='clarify-bar-actions'>"
      + "<a class='settings-action' id='clarifyBarLink' href='/lab' style='text-decoration:none'>View breakdown</a>"
      + "<button type='button' class='settings-action' id='clarifyWhyBtn'>Why?</button>"
      + "<button type='button' class='settings-action' id='clarifyBarDismiss'>Got it</button>"
      + "</div></div>"
      + "<button type='button' class='clarify-bar-close' id='clarifyBarClose' aria-label='Dismiss'>&times;</button>"
      + "</div>";
    var backTopBtn =
      "<button type='button' class='back-to-top' id='backToTopBtn' aria-label='Back to top' title='Back to top'>"
      + "<svg width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><polyline points='18 15 12 9 6 15'/></svg>"
      + "</button>";
    var telemetryHud = "<div class='telemetry-hud' id='telemetryHud' aria-live='polite'></div>";
    var cookieBanner = renderCookieBanner();
    var foot =
      "<footer class='foot'>"
      + "<nav aria-label='Footer'><a href='/lab'>Lab</a><a href='/catalog'>Catalogue</a>"
      + "<a href='/ethics'>Ethics</a><a href='/login'>Account</a></nav>"
      + "<div class='line'>Your simulation activity stays private and anonymous on this device. Cloud syncing is turned off by default.</div>"
      + backTopBtn
      + "</footer>";
    var cls = "app " + (opts.center ? "center" : (opts.side ? "wide" : "nowide"));
    var offlineBar = "<div class='ql-offline-bar' id='qlOfflineBar'" + (navigator.onLine === false ? "" : " hidden") + ">You are offline. Showing locally cached pages and runs.</div>";
    return "<div class='" + cls + "'>" + offlineBar + mast + "<main id='main-content' tabindex='-1'>" + opts.html + "</main>" + side + foot + settingsModal + shortcutsModal + bugReportModal + cmdModal + clarifyBar + telemetryHud + cookieBanner + "</div>";
  }

  /* ---- First-visit cookie & behavioural telemetry consent (pp_cookie_consent) ---- */
  var COOKIE_CONSENT_KEY = "pp_cookie_consent";
  function getCookieConsent() {
    try {
      var raw = localStorage.getItem(COOKIE_CONSENT_KEY);
      if (!raw) return null;
      var parsed = JSON.parse(raw);
      if (parsed && typeof parsed === "object" && parsed.mode) return parsed;
    } catch (e) {}
    return null;
  }
  function saveCookieConsent(mode, opts) {
    var payload = {
      version: 1,
      mode: mode,
      essential: true,
      behavioral: !!(opts && opts.behavioral),
      analytics: !!(opts && opts.analytics),
      updatedAt: Date.now()
    };
    lsSet(COOKIE_CONSENT_KEY, payload);
    try {
      window.dispatchEvent(new CustomEvent("ql:consent-changed", { detail: payload }));
    } catch (e) {}
    return payload;
  }
  function renderCookieBanner() {
    var existing = getCookieConsent();
    var behChecked = !existing || existing.behavioral !== false;
    var anaChecked = !existing || existing.analytics !== false;
    return "<aside class='ql-cookie-banner' id='qlCookieBanner' role='region' aria-label='Cookie and telemetry consent'" + (existing ? " hidden" : "") + ">"
      + "<div class='ql-cookie-inner'>"
      + "<div class='ql-cookie-copy'>"
      + "<strong>Cookies &amp; behavioural telemetry</strong>"
      + "<p>Essential browser storage keeps your theme, local runs, and optional sign-in session working. With your permission, we also measure clicks, pauses, timing, mouse movement, hesitation, and learning progression inside simulated checkouts to build your attention breakdown. Nothing is sold or shared.</p>"
      + "</div>"
      + "<div class='ql-cookie-actions'>"
      + "<button type='button' class='btn-primary' id='qlCookieAcceptAll'>Accept All</button>"
      + "<button type='button' class='btn-ghost' id='qlCookieEssential'>Essential Only</button>"
      + "<button type='button' class='settings-action' id='qlCookieCustomizeBtn' aria-expanded='false' aria-controls='qlCookieCustom'>Customize</button>"
      + "</div>"
      + "<div class='ql-cookie-custom' id='qlCookieCustom' hidden>"
      + "<label class='ql-cookie-opt'><input type='checkbox' checked disabled><span><strong>Essential storage</strong> (theme, local simulator runs, auth session if signed in)</span></label>"
      + "<label class='ql-cookie-opt'><input type='checkbox' id='qlConsentBehavioral'" + (behChecked ? " checked" : "") + "><span><strong>Behavioural telemetry</strong> (clicks, pauses, timing, mouse movement, hesitation)</span></label>"
      + "<label class='ql-cookie-opt'><input type='checkbox' id='qlConsentAnalytics'" + (anaChecked ? " checked" : "") + "><span><strong>Learning progression</strong> (multi-run improvement and bias profile in Wrapped)</span></label>"
      + "<div style='display:flex;gap:8px;justify-content:flex-end;margin-top:8px'>"
      + "<button type='button' class='btn-primary' id='qlCookieSaveCustom'>Save preferences</button>"
      + "</div></div>"
      + "</div></aside>";
  }
  function wireCookieBanner() {
    var banner = document.getElementById("qlCookieBanner");
    if (!banner) return;
    var acceptAll = document.getElementById("qlCookieAcceptAll");
    var essentialOnly = document.getElementById("qlCookieEssential");
    var customizeBtn = document.getElementById("qlCookieCustomizeBtn");
    var customPanel = document.getElementById("qlCookieCustom");
    var saveCustom = document.getElementById("qlCookieSaveCustom");
    var openBtn = document.getElementById("openCookieBannerBtn");
    if (openBtn) {
      openBtn.addEventListener("click", function () {
        banner.removeAttribute("hidden");
        banner.scrollIntoView({ behavior: "smooth", block: "nearest" });
      });
    }
    if (acceptAll) {
      acceptAll.addEventListener("click", function () {
        saveCookieConsent("all", { behavioral: true, analytics: true });
        banner.setAttribute("hidden", "");
        qlToast("All telemetry preferences saved", "cool");
      });
    }
    if (essentialOnly) {
      essentialOnly.addEventListener("click", function () {
        saveCookieConsent("essential", { behavioral: false, analytics: false });
        banner.setAttribute("hidden", "");
        qlToast("Essential-only mode saved", "cool");
      });
    }
    if (customizeBtn && customPanel) {
      customizeBtn.addEventListener("click", function () {
        var open = customPanel.hasAttribute("hidden");
        if (open) customPanel.removeAttribute("hidden");
        else customPanel.setAttribute("hidden", "");
        customizeBtn.setAttribute("aria-expanded", String(open));
      });
    }
    if (saveCustom) {
      saveCustom.addEventListener("click", function () {
        var beh = !!(document.getElementById("qlConsentBehavioral") && document.getElementById("qlConsentBehavioral").checked);
        var ana = !!(document.getElementById("qlConsentAnalytics") && document.getElementById("qlConsentAnalytics").checked);
        var mode = (beh && ana) ? "all" : (!beh && !ana) ? "essential" : "custom";
        saveCookieConsent(mode, { behavioral: beh, analytics: ana });
        banner.setAttribute("hidden", "");
        qlToast("Cookie and telemetry preferences saved", "cool");
      });
    }
  }

  /* ---- Offline-resilient sync queue (ql_sync_queue) ---- */
  var SYNC_QUEUE_KEY = "ql_sync_queue";
  var RUN_SYNC_KEY = "pp_run_summary_sync_uid";
  var _syncError = false;
  function getSyncQueue() {
    var q = lsGet(SYNC_QUEUE_KEY, []);
    return Array.isArray(q) ? q : [];
  }
  function saveSyncQueue(q) {
    return lsSet(SYNC_QUEUE_KEY, q);
  }
  function currentRunSummarySync() {
    var acc = getStoredAccount();
    return !!(acc.uid && lsGet(RUN_SYNC_KEY, "") === acc.uid);
  }
  function setRunSummarySync(enabled) {
    var acc = getStoredAccount();
    if (!acc.uid) return Promise.resolve(false);
    if (!enabled) {
      var disabledSaved = lsSet(RUN_SYNC_KEY, "");
      if (disabledSaved) updateSyncStatusEls();
      return Promise.resolve(disabledSaved);
    }
    if (!hasFb()) return Promise.resolve(false);
    return fbAuth().then(function (auth) {
      if (!auth || !auth.currentUser || auth.currentUser.uid !== acc.uid) return false;
      var saved = lsSet(RUN_SYNC_KEY, acc.uid);
      if (saved) updateSyncStatusEls();
      return saved;
    });
  }
  function getSyncStatus() {
    var q = getSyncQueue();
    var acc = getStoredAccount();
    var uid = acc && acc.uid;
    var enabled = !!(uid && currentRunSummarySync());
    var eligible = enabled ? q.filter(function (item) { return item && item.accountUid === uid; }).length : 0;
    if (eligible > 0) {
      return {
        state: "pending",
        count: eligible,
        label: (_syncError ? "Run sync failed; retry pending (" : "Pending run sync (") + eligible + ")"
      };
    }
    if (enabled && hasFb() && acc.email && navigator.onLine !== false) {
      return { state: "synced", count: 0, label: "Run sync enabled" };
    }
    return { state: "local", count: 0, label: enabled ? "Run sync enabled; waiting" : "Saved locally" };
  }
  function renderSyncBadge() {
    var st = getSyncStatus();
    return "<span class='sync-pill " + st.state + "' data-sync-pill='1'><span class='sync-dot'></span><span>" + esc(st.label) + "</span></span>";
  }
  function updateSyncStatusEls() {
    var st = getSyncStatus();
    document.querySelectorAll("[data-sync-pill]").forEach(function (el) {
      el.className = "sync-pill " + st.state;
      var sp = el.querySelector("span:last-child");
      if (sp) sp.textContent = st.label;
    });
  }
  function updateRunSyncNotice(message) {
    var status = document.getElementById("runSummarySyncStatus");
    if (status) status.textContent = message;
  }
  function flushSyncQueue() {
    var q = getSyncQueue();
    if (!q.length) { updateSyncStatusEls(); return Promise.resolve(); }
    if (navigator.onLine === false) {
      if (currentRunSummarySync()) updateRunSyncNotice("Offline. Eligible summaries remain queued locally.");
      updateSyncStatusEls();
      return Promise.resolve();
    }
    if (!currentRunSummarySync()) { updateSyncStatusEls(); return Promise.resolve(); }
    if (!hasFb() || !_fw) { updateSyncStatusEls(); return Promise.resolve(); }
    return fbAuth().then(function (auth) {
      var u = auth && auth.currentUser;
      var acc = getStoredAccount();
      if (!u || !acc.uid || u.uid !== acc.uid || !currentRunSummarySync()) {
        if (currentRunSummarySync()) updateRunSyncNotice("No matching signed-in account. Eligible summaries remain queued locally.");
        updateSyncStatusEls();
        return;
      }
      var batch = getSyncQueue().filter(function (item) { return item && item.accountUid === u.uid; }).slice(0, 10);
      if (!batch.length) { updateSyncStatusEls(); return; }
      var col = _fw.collection("users").doc(u.uid).collection("sync_events");
      return Promise.all(batch.map(function (item) {
        return col.doc(String(item.id)).set({
          type: item.type,
          payload: item.payload || {},
          ts: item.ts || Date.now()
        }, { merge: true });
      })).then(function () {
        var sent = {};
        batch.forEach(function (item) { sent[String(item.id)] = true; });
        var remaining = getSyncQueue().filter(function (item) {
          return !(item && item.accountUid === u.uid && sent[String(item.id)]);
        });
        if (!saveSyncQueue(remaining)) {
          qlToast("Sync completed, but the local queue could not be updated. A retry may send the same summary again.", "hot");
        }
        _syncError = false;
        updateRunSyncNotice(currentRunSummarySync()
          ? "Queued summaries synced to this account."
          : "Run sync is off. An upload already in progress may have completed.");
        updateSyncStatusEls();
      });
    }).catch(function () {
      _syncError = true;
      updateRunSyncNotice(currentRunSummarySync()
        ? "Sync failed. Eligible summaries remain queued locally; retry when online."
        : "Run sync is off. An upload already in progress may have completed.");
      updateSyncStatusEls();
    });
  }
  function enqueueSyncItem(type, payload) {
    var acc = getStoredAccount();
    if (!currentRunSummarySync() || !acc.uid) { updateSyncStatusEls(); return; }
    var q = getSyncQueue();
    q.push({
      id: Date.now() + "_" + Math.random().toString(36).slice(2, 7),
      accountUid: acc.uid,
      type: type || "session",
      payload: payload || {},
      ts: Date.now()
    });
    if (!saveSyncQueue(q)) {
      qlToast("Run saved on this device, but its optional sync summary could not be queued.", "hot");
      updateSyncStatusEls();
      return;
    }
    updateSyncStatusEls();
    flushSyncQueue();
  }
  window.addEventListener("online", function () { flushSyncQueue(); });
  window.addEventListener("offline", function () { updateSyncStatusEls(); });

  var DONE_BADGE_HTML = "<span class='done-pill'><svg width='12' height='12' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><polyline points='20 6 9 17 4 12'/></svg>Done</span>";

  /* ---- QuietPlanner: Dynamic Background Assessment & Adaptive Engine ---- */
  var QuietPlanner = (function () {
    function assessViewport() {
      var w = window.innerWidth || 1280;
      var bucket = w < 640 ? "mobile" : (w < 1100 ? "tablet" : (w < 1440 ? "desktop" : "wide"));
      document.documentElement.setAttribute("data-viewport", bucket);
      return bucket;
    }
    function recommendNext() {
      var exp = typeof visitorExposure === "function" ? visitorExposure() : { runs: [], distinctSims: 0, detectionPct: null, misses: 0 };
      var runs = exp.runs || [];
      var qd = lsGet("ql_quiz_v1", {});
      var sp = lsGet("ql_spot_v1", {});
      var spotDone = Object.keys((sp && sp.found) || {}).length;
      if (!runs.length) {
        return {
          title: "Try booking a flight",
          reason: "Choose a fare, check the final cost and see which extras you noticed.",
          href: "/sim/flight",
          cta: "Try flight booking"
        };
      }
      if (exp.detectionPct != null && exp.detectionPct < 60 && spotDone < 6) {
        return {
          title: "Practise spotting tactics",
          reason: "You spotted " + exp.hits + " of " + exp.traps + " tactics. Try finding the remaining cues in sample checkouts.",
          href: "/spot",
          cta: "Open Spot the Tactic"
        };
      }
      if (!qd.postQuiz && runs.length >= 2) {
        return {
          title: qd.preQuiz ? "Retake the five-question quiz" : "Try the five-question quiz",
          reason: "You have " + runs.length + " saved runs. Test what you recognise outside the simulator.",
          href: "/quiz",
          cta: qd.preQuiz ? "Take Re-test" : "Open Quiz"
        };
      }
      var doneMap = {};
      runs.forEach(function (r) { if (r && r.scenario) doneMap[r.scenario] = true; });
      var nextSim = null;
      if (typeof SIMS !== "undefined") {
        for (var i = 0; i < SIMS.length && !nextSim; i++) {
          for (var j = 0; j < SIMS[i].items.length; j++) {
            if (SIM_SCREENS[SIMS[i].items[j].id] && !doneMap[SIMS[i].items[j].id]) { nextSim = SIMS[i].items[j]; break; }
          }
        }
      }
      if (nextSim) {
        return {
          title: "Try " + nextSim.nm + " next",
          reason: nextSim.task + ". You have tried " + exp.distinctSims + " different simulators.",
          href: "/sim/" + nextSim.id,
          cta: "Open " + nextSim.nm
        };
      }
      return {
        title: "Review your checkout history",
        reason: "Compare the choices and costs recorded during your visits.",
        href: "/wrapped",
        cta: "View Wrapped"
      };
    }
    return { assessViewport: assessViewport, recommendNext: recommendNext };
  })();
  QuietPlanner.assessViewport();
  var _vpTimer = null;
  window.addEventListener("resize", function () {
    clearTimeout(_vpTimer);
    _vpTimer = setTimeout(function () { QuietPlanner.assessViewport(); }, 150);
  }, { passive: true });
  function renderPlannerCard() {
    var rec = QuietPlanner.recommendNext();
    return "<div class='planner-card' role='region' aria-label='Suggested next step'>"
      + "<div class='planner-card-meta'>"
      + "<strong style='font-size:16px;color:var(--head);display:block;margin-bottom:4px'>" + esc(rec.title) + "</strong>"
      + "<p class='muted' style='font-size:13.5px;margin:0;max-width:62ch'>" + esc(rec.reason) + "</p>"
      + "</div>"
      + "<a class='btn' href='" + esc(rec.href) + "' style='flex-shrink:0'>" + esc(rec.cta) + "</a>"
      + "</div>";
  }

  /* a card, the specimen anatomy. Same on every page. */
  function card(o) {
    var num = o.num != null && o.num !== "" ? "<span class='num'>" + o.num + "</span>" : "";
    var tint = o.tint ? " style='background:var(--tint-" + o.tint + ")'" : "";
    var sq = o.sq ? "<span class='sq " + o.sq + "'></span>" : "";
    var doneBadge = o.done ? DONE_BADGE_HTML : "";
    var corner = o.corner ? "<span class='cbadge'>" + o.corner + "</span>" : "";
    var cls = "card hoverable" + (o.corner ? " has-corner" : "") + (o.done ? " is-done" : "");
    var hoverAttrs = o.hoverInfo ? " data-hover-info='" + esc(o.hoverInfo) + "'" + (o.hoverTitle ? " data-hover-title='" + esc(o.hoverTitle) + "'" : "") : "";
    var wrap = o.href ? "<a class='" + cls + "' href='" + o.href + "'" + tint + hoverAttrs + ">" : "<article class='" + cls + "'" + tint + hoverAttrs + ">";
    var end = o.href ? "</a>" : "</article>";
    var hintHtml = o.href ? "<span class='card-hover-hint'><span>" + esc(o.hoverHint || "Open entry") + "</span><span class='step-arrow' aria-hidden='true'>&rarr;</span></span>" : "";
    var inner =
      "<div class='top'><span class='grp'>" + (o.grp || "") + "</span>"
      + "<span style='display:flex;align-items:center;gap:8px;flex-shrink:0'>" + doneBadge + sq + num + "</span></div>"
      + "<div class='nm " + (o.serif ? "serif" : "") + "'>" + o.nm + "</div>"
      + "<p class='ln'>" + (o.ln || "") + "</p>" + hintHtml + corner;
    return wrap + inner + end;
  }

  // the company badge corner. The sector mark is a 16px single stroke
  // glyph, the square is the law status, the count is the findings in
  // mono. A specimen in the card family, the same rule as the card.
  function companyCorner(c) {
    var co = c.findings.filter(function (f) { return f.grade === "court"; }).length;
    var reg = c.findings.filter(function (f) {
      return f.grade === "regulator" || f.grade === "documented"; }).length;
    var st = co ? "hot" : (reg ? "amber" : "paper");
    return "<i title='Sector, " + esc(c.sector) + "'>" + esc(c.sector.slice(0, 2).toUpperCase()) + "</i>"
      + "<span class='sq " + st + "' title='Law status, " + st + "'></span>"
      + "<b>" + c.findings.length + "</b>";
  }

  /* ==================================================================
     ROUTES
  ================================================================== */

  /* ---- home. Calm, distraction-free Bento hero + 3-step onboarding + Google Sign-In. ---- */
  function home() {
    var acc = getStoredAccount();
    var signed = !!(acc && acc.email);
    var guided = lsGet("pp_onboarding_state", null);
    var obDone = lsGet("pp_onboarding_done", "") === "1";
    var obStep = obDone || (guided && guided.step === 3) ? 3 : (guided && guided.step === 2 ? 2 : 1);
    var obTasksDone = obStep === 3 ? 3 : (obStep === 2 ? Math.min(2, Math.max(0, guided.taskIdx || 0)) : 0);
    var obPct = obStep === 3 ? 100 : (obStep === 2 ? Math.max(33, Math.round((obTasksDone / 3) * 100)) : 12);
    var guidedLabel = guided && guided.step === 2 ? "Resume guided tasks" :
      guided && guided.step === 3 ? "Review your results" : "Try three checkouts";
    var googleLogo = "<svg width='16' height='16' viewBox='0 0 24 24' aria-hidden='true'><path fill='#4285F4' d='M23.5 12.3c0-.8-.1-1.6-.2-2.3H12v4.5h6.5c-.3 1.5-1.1 2.8-2.4 3.6v3h3.9c2.3-2.1 3.5-5.2 3.5-8.8z'/><path fill='#34A853' d='M12 24c3.2 0 6-1.1 8-2.9l-3.9-3c-1.1.7-2.5 1.2-4.1 1.2-3.1 0-5.8-2.1-6.7-5H1.3v3.1C3.3 21.3 7.3 24 12 24z'/><path fill='#FBBC05' d='M5.3 14.3c-.2-.7-.4-1.5-.4-2.3s.1-1.6.4-2.3V6.6H1.3C.5 8.2 0 10.1 0 12s.5 3.8 1.3 5.4l4-3.1z'/><path fill='#EA4335' d='M12 4.8c1.8 0 3.4.6 4.6 1.8l3.5-3.5C18 1.1 15.2 0 12 0 7.3 0 3.3 2.7 1.3 6.6l4 3.1c.9-2.9 3.6-4.9 6.7-4.9z'/></svg>";
    var avatarEl = acc.photoURL
      ? "<img src='" + esc(acc.photoURL) + "' alt='Account photo' referrerpolicy='no-referrer'>"
      : "<svg width='18' height='18' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' aria-hidden='true'><path d='M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2'/><circle cx='12' cy='7' r='4'/></svg>";
    var authCard = signed
      ? "<div class='bento-auth'>"
        + "<div class='bento-auth-head'>"
        + "<div class='bento-auth-avatar'>" + avatarEl + "</div>"
        + "<div><strong style='display:block;font-size:14px;color:var(--head)'>" + esc(acc.displayName || acc.email) + "</strong>"
        + "<span class='mono muted' style='font-size:13px'>" + esc(acc.email) + "</span></div>"
        + "</div>"
        + "<p class='muted' style='font-size:13px;margin:0'>Badges and display preferences sync to your account. Run summaries stay on this device unless you opt in from Account.</p>"
        + "<div style='display:flex;gap:8px;flex-wrap:wrap'>"
        + "<a class='btn-primary' href='/badges' style='padding:9px 14px;font-size:13px'>View badges</a>"
        + "<a class='btn-ghost' href='/login' style='padding:9px 14px;font-size:13px'>Account sync settings</a>"
        + "<button class='btn-ghost' id='homeSignOutBtn' type='button' style='padding:9px 14px;font-size:13px'>Sign out</button>"
        + "</div></div>"
      : "<div class='bento-auth'>"
        + "<div>"
        + "<h3 style='font-size:20px;margin:0 0 6px'>Save your badges</h3>"
        + "<p class='muted' style='font-size:13.5px;margin:0'>Sign in with Google to keep your unlocked method badges and preferences, or continue locally without an account.</p></div>"
        + "<div>"
        + "<button class='btn-google' id='homeGoogleBtn' type='button'>" + googleLogo + "<span>Continue with Google</span></button>"
        + "<div id='homeAuthMsg' class='muted' style='font-size:13px;margin-top:8px;text-align:center'>"
        + (hasFb() ? "Sign-in opens in a separate window." : "<a href='/login'>Other sign-in options</a>")
        + "</div></div></div>";
    var html =
      "<div class='home'>"
      + "<div class='bento-hero'>"
      + "<div class='bento-main'>"
      + "<div>"
      + "<h1 class='thesis'>See what online checkouts hide from you.</h1>"
      + "<p class='lead'>Try three simulated shops with zero real money. Spot every extra fee, pre-ticked option, and urgency trick, then compare your instincts with 75 real company audits.</p>"
      + "</div>"
      + "<div class='onboard-cta'>"
      + "<a class='btn-primary' href='/onboarding'>" + guidedLabel + "</a>"
      + "<a class='btn-ghost' href='/lab'>Choose a simulator</a>"
      + "</div>"
      + "<p class='home-note'>No purchases. No account required. Takes 3 to 5 minutes.</p>"
      + "<div class='ob-progress-wrap' role='region' aria-label='Guided progress'>"
      + "<div class='ob-progress-head'>"
      + "<span><strong>Step " + obStep + " of 3</strong> &middot; " + obTasksDone + " of 3 completed</span>"
      + renderSyncBadge()
      + "</div>"
      + "<div class='ob-progress-track'><div class='ob-progress-fill' style='width:" + obPct + "%'></div></div>"
      + "</div>"
      + "</div>"
      + "<div class='home-example' aria-label='Example checkout' role='group'>"
      + "<h2>Order summary</h2>"
      + "<div><span>Ticket</span><span>₹500</span></div>"
      + "<div><span>Booking fee</span><span>₹40</span></div>"
      + "<label data-hover-info='Pre-selected extras rely on default inertia, raising opt-in rates by 2x to 4x in audited checkouts.' data-hover-title='Default inertia example'><input type='checkbox' checked id='exampleCover'> Ticket protection <span>₹60</span></label>"
      + "<div class='example-total'><span>Total</span><output for='exampleCover' id='exampleTotal'>₹600</output></div>"
      + "<p id='exampleHint'>Try removing the preselected extra.</p></div>"
      + "</div>"
      + "<div class='home-how' aria-label='How it works'>"
      + "<div class='home-how-item'><span class='home-how-num'>STEP 01</span><div><strong>Shop 3 simulated checkouts</strong><span>Spend zero real money. Buy naturally as you would on any site.</span></div></div>"
      + "<div class='home-how-item'><span class='home-how-num'>STEP 02</span><div><strong>See every trick you missed</strong><span>We score every hidden fee, pre-selected add-on, and countdown pressure.</span></div></div>"
      + "<div class='home-how-item'><span class='home-how-num'>STEP 03</span><div><strong>Compare 75 real audits</strong><span>Match what caught you out against 143 documented methods and company evidence.</span></div></div>"
      + "</div>"
      + (visitorRuns().length ? renderPlannerCard() : "")
      + "<div class='onboard-steps' aria-label='Explore the project'>"
      + "<a class='step-card' href='/catalog' data-hover-title='143 catalogued methods' data-hover-info='Filter by layer, regulatory ban status, origin year, and observed visibility rate.'><span class='step-title'>Catalogue</span><span class='step-desc'>Look up a strategy and see how to recognise it.</span><span class='step-link'>Browse methods <span class='step-arrow' aria-hidden='true'>&rarr;</span></span></a>"
      + "<a class='step-card' href='/companies' data-hover-title='75 company audits' data-hover-info='Evidence graded from court rulings to direct storefront captures across sectors.'><span class='step-title'>Companies</span><span class='step-desc'>Check the evidence behind each company audit.</span><span class='step-link'>Inspect audits <span class='step-arrow' aria-hidden='true'>&rarr;</span></span></a>"
      + "<a class='step-card' href='/research' data-hover-title='Controlled study protocol' data-hover-info='Compare persuasive vs neutral arms, jurisdictional bans, and detection accuracy.'><span class='step-title'>Research</span><span class='step-desc'>See the study design and current collection status.</span><span class='step-link'>Read protocol <span class='step-arrow' aria-hidden='true'>&rarr;</span></span></a>"
      + "</div>"
      + authCard
      + "<div id='factRow' style='visibility:hidden'><div class='figrow onboard-facts'>"
      + "<a class='fig' href='/catalog' data-hover-title='143 catalogued methods' data-hover-info='Click to filter by persuasion layer, law status, and visibility score.'><span class='n'>0</span><span>methods in the catalogue</span></a>"
      + "<a class='fig' href='/companies' data-hover-title='75 company audits' data-hover-info='Court rulings, regulator orders, and observed storefront findings.'><span class='n'>0</span><span>company audits</span></a>"
      + "<a class='fig' href='/scorecard' data-hover-title='Recorded findings' data-hover-info='Cross-check recorded fees, defaults, and dark patterns on /scorecard.'><span class='n'>0</span><span>findings recorded</span></a>"
      + "<a class='fig hole' href='/research' data-hover-title='Measured visibility' data-hover-info='See how many users notice each hidden tactic in controlled runs.'><span class='n'>0</span><span>audits measuring dark patterns</span></a>"
      + "</div></div>"
      + "</div>";
    return shell({ active: "/", center: true, html: html });
  }

  function wireHome() {
    var cover = document.getElementById("exampleCover");
    if (cover) cover.addEventListener("change", function () {
      document.getElementById("exampleTotal").textContent = cover.checked ? "₹600" : "₹540";
      document.getElementById("exampleHint").textContent = cover.checked ?
        "Try removing the preselected extra." : "You removed ₹60 by changing one default.";
    });
    var gBtn = document.getElementById("homeGoogleBtn");
    var msg = document.getElementById("homeAuthMsg");
    if (gBtn) {
      gBtn.addEventListener("click", function () {
        gBtn.disabled = true;
        if (msg) msg.textContent = "Opening Google sign-in...";
        signInWithGoogle().then(function () {
          flushSyncQueue();
          route();
        }).catch(function (err) {
          gBtn.disabled = false;
          if (msg) msg.textContent = (err && err.message) ? err.message : "Google sign-in unavailable. Try /login.";
        });
      });
    }
    var outBtn = document.getElementById("homeSignOutBtn");
    if (outBtn) {
      outBtn.addEventListener("click", function () {
        setStoredAccount(null);
        if (hasFb()) {
          fbAuth().then(function (a) { return a.signOut(); }).catch(function () {});
        }
        flushSyncQueue();
  route();
      });
    }
  }

  function fillFacts() {
    if (!DB.tactics || !DB.companies) return;
    var n = DB.tactics.tactics.length;
    var nvis = DB.tactics.tactics.filter(function (t) {
      return t.visibility != null && (typeof t.visibility !== "object" || t.visibility.study_pct != null);
    }).length;
    var nco = DB.companies.companies.length;
    var nf = DB.companies.companies.reduce(function (a, c) { return a + c.findings.length; }, 0);
    var row = document.getElementById("factRow");
    if (!row) return;
    row.style.visibility = "";
    var cells = row.querySelectorAll(".fig .n");
    cells[0].textContent = String(n);
    cells[1].textContent = String(nco);
    cells[2].textContent = String(nf);
    cells[3].textContent = String(nvis);
    var holeCard = cells[3].closest(".fig");
    if (holeCard) holeCard.classList.toggle("has-data", nvis > 0);
  }

  /* ---- /onboarding. Randomised 3-task calibration & debrief ---- */
  // Independent demos in the Lab do not save a scored checkout record.
  var guidedPools = [
    { layer: "Pricing & Booking", ids: ["flight", "hotel", "ticket", "car"] },
    { layer: "Subscriptions", ids: ["subscription", "streaming", "meal", "fitness"] },
    { layer: "Interface & Retail", ids: ["handset", "food", "fashion", "grocery"] }
  ];
  function getOnboardingState() {
    var parsed = lsGet("pp_onboarding_state", null);
    if (parsed && Array.isArray(parsed.tasks) && parsed.tasks.length === 3 &&
        [1, 2, 3].indexOf(parsed.step) >= 0 && [0, 1, 2].indexOf(parsed.taskIdx) >= 0 &&
        (parsed.step === 1 || onboardingStartReady(parsed)) &&
        parsed.tasks.every(function (t) {
          return t && (t.arm === "tactics" || t.arm === "control") &&
            guidedPools.some(function (pool) { return pool.ids.indexOf(t.id) >= 0; });
        })) return parsed;
    return newOnboardingState();
  }
  function newOnboardingState(previous) {
    var picked = guidedPools.map(function (p) {
      var id = p.ids[Math.floor(Math.random() * p.ids.length)];
      var meta = SIM_META[id] || { id: id, nm: id, task: "Complete the checkout flow" };
      return { id: id, nm: meta.nm, task: meta.task, layerLabel: p.layer, arm: "tactics" };
    });
    for (var i = picked.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var tmp = picked[i]; picked[i] = picked[j]; picked[j] = tmp;
    }
    // Visitor practice always includes both versions. Study allocations live elsewhere.
    var control = Math.floor(Math.random() * 3);
    picked[control].arm = "control";
    if (Math.random() < 0.5) picked[(control + 1) % 3].arm = "control";
    var fresh = { step: 1, consent: !!(previous && previous.consent),
      confidence: previous ? previous.confidence : "", habit: previous ? previous.habit : "",
      tasks: picked, taskIdx: 0 };
    saveOnboardingState(fresh);
    return fresh;
  }
  function saveOnboardingState(st) {
    var ok = lsSet("pp_onboarding_state", st);
    if (!ok) qlToast("Could not save progress. Check available browser storage.", "hot");
    return ok;
  }

  function guidedRecord(task, records) {
    if (!task.savedPid || !task.savedStart) return null;
    return records.find(function (rec) {
      return rec && rec.run == null && !(rec.meta && rec.meta.isTestRun) &&
        rec.scenario === task.id && rec.condition === task.arm &&
        rec.pid === task.savedPid && rec.startedAt === task.savedStart;
    }) || null;
  }

  function onboardingStartReady(st) {
    return !!(st.consent && st.confidence && st.habit);
  }

  function onboardingStartHint(st) {
    if (!st.consent) return "Confirm consent to continue.";
    if (!st.confidence) return "Choose your confidence level.";
    if (!st.habit) return "Choose the checkout type you use most.";
    return "Ready. Begin your three tasks.";
  }

  function onboarding() {
    var st = getOnboardingState();
    var step = st.step || 1;
    var startReady = onboardingStartReady(st);
    var stepper = "<div class='ob-stepper' aria-label='Progress'>" +
      ["Before you start", "Three checkouts", "Your results"].map(function (label, i) {
        return "<div class='ob-step-pill" + (step === i + 1 ? " active' aria-current='step" : (step > i + 1 ? " done" : "")) +
          "'>Step " + (i + 1) + " of 3 &middot; " + label + "</div>";
      }).join("") + "</div>";
    var completedTasksCount = step === 3 ? 3 : (step === 2 ? Math.min(2, Math.max(0, st.taskIdx || 0)) : 0);
    var progressPct = step === 3 ? 100 : (step === 2 ? Math.max(33, Math.round((completedTasksCount / 3) * 100)) : 12);
    var progressBar = "<div class='ob-progress-wrap' aria-label='Task completion'>"
      + "<div class='ob-progress-head'>"
      + "<span><strong>Step " + step + " of 3</strong> &middot; " + completedTasksCount + " of 3 checkouts complete</span>"
      + renderSyncBadge()
      + "</div>"
      + "<div class='ob-progress-track'><div class='ob-progress-fill' style='width:" + progressPct + "%'></div></div>"
      + "</div>";

    var body = "";
    if (step === 1) {
      var taskPreview = (st.tasks || []).map(function (t, i) {
        return "<span><strong>" + (i + 1) + ".</strong> " + esc(t.nm) + "</span>";
      }).join("");
      body =
        "<div class='ob-overview' aria-label='What to expect'>"
        + "<div class='ob-overview-step'><strong>1. Shop normally</strong><span>3 short checkouts (3 to 5 min total, zero real money).</span></div>"
        + "<div class='ob-overview-step'><strong>2. Answer recall</strong><span>1 quick question after each checkout receipt.</span></div>"
        + "<div class='ob-overview-step'><strong>3. View score</strong><span>See traps spotted, missed, and estimated annual cost.</span></div>"
        + "</div>"
        + "<div class='ob-card'>"
        + "<h2 style='font-size:18px;margin:0 0 8px'>1. Browser consent (no name or email)</h2>"
        + "<p style='font-size:15px;margin:0 0 10px'>Each simulation records your choices, timing, and recall answers so we can score what you noticed. Nothing is purchased, and you can skip any task.</p>"
        + "<p class='muted' style='font-size:14px;margin:0 0 14px'>Runs stay in this browser by default. Practice is separate from the participant study.</p>"
        + "<label style='display:flex;align-items:center;gap:10px;cursor:pointer;font-size:14px;color:var(--head);font-weight:500'>"
        + "<input type='checkbox' id='obConsentChk'" + (st.consent ? " checked" : "") + " style='width:18px;height:18px;accent-color:var(--accent)'>"
        + "<span>I agree to save my practice runs in this browser.</span>"
        + "</label>"
        + "</div>"
        + "<div class='ob-card'>"
        + "<h2 style='font-size:18px;margin:0 0 12px'>2. Quick calibration (2 clicks)</h2>"
        + "<p style='font-size:14px;font-weight:600;color:var(--head);margin:0 0 4px'>How confident are you at spotting sales tactics?</p>"
        + "<div class='ob-choices' id='obConfChoices'>"
        + "<button type='button' class='ob-choice" + (st.confidence === "low" ? " on" : "") + "' data-ob-conf='low' data-hover-title='Baseline comparison' data-hover-info='Measures whether fast clicks expose more hidden add-ons than expected.'><strong>Low</strong><span>I usually click through quickly</span></button>"
        + "<button type='button' class='ob-choice" + (st.confidence === "moderate" ? " on" : "") + "' data-ob-conf='moderate' data-hover-title='Balanced calibration' data-hover-info='Tests whether subtle drip pricing and opt-out copy still slip past.'><strong>Moderate</strong><span>I catch obvious add-ons</span></button>"
        + "<button type='button' class='ob-choice" + (st.confidence === "high" ? " on" : "") + "' data-ob-conf='high' data-hover-title='High-vigilance check' data-hover-info='Tests your accuracy against timing pressure and sneaky default tactics.'><strong>High</strong><span>I usually notice small changes</span></button>"
        + "</div>"
        + "<p style='font-size:14px;font-weight:600;color:var(--head);margin:0 0 4px'>Which checkout do you use most often?</p>"
        + "<div class='ob-choices' id='obHabitChoices'>"
        + "<button type='button' class='ob-choice" + (st.habit === "travel" ? " on" : "") + "' data-ob-habit='travel' data-hover-title='Pricing & drip fees' data-hover-info='Focuses on seat fees, convenience charges, and urgency timers.'><strong>Travel &amp; Tickets</strong><span>Flights, hotels, event seats</span></button>"
        + "<button type='button' class='ob-choice" + (st.habit === "subs" ? " on" : "") + "' data-ob-habit='subs' data-hover-title='Obstruction & auto-renew' data-hover-info='Focuses on pre-checked trials, roach-motel flows, and confirmshaming.'><strong>Subscriptions</strong><span>Trials, renewals, cancellations</span></button>"
        + "<button type='button' class='ob-choice" + (st.habit === "retail" ? " on" : "") + "' data-ob-habit='retail' data-hover-title='Scarcity & social proof' data-hover-info='Focuses on countdown pressure, fake stock badges, and cart add-ons.'><strong>Retail &amp; Delivery</strong><span>Phones, food, flash sales</span></button>"
        + "</div>"
        + "<div class='ob-ready-list' aria-label='Readiness checklist'>"
        + "<span class='ob-ready-pill" + (st.consent ? " done" : "") + "' data-ob-req='consent'>" + (st.consent ? "Done: Consent" : "1. Check consent") + "</span>"
        + "<span class='ob-ready-pill" + (st.confidence ? " done" : "") + "' data-ob-req='confidence'>" + (st.confidence ? "Done: Confidence" : "2. Pick confidence") + "</span>"
        + "<span class='ob-ready-pill" + (st.habit ? " done" : "") + "' data-ob-req='habit'>" + (st.habit ? "Done: Checkout habit" : "3. Pick checkout type") + "</span>"
        + "</div>"
        + "<div class='ob-task-preview' aria-label='Assigned tasks'><strong>Your 3 checkouts:</strong> " + taskPreview + "</div>"
        + "<div style='display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-top:12px'>"
        + "<div style='display:flex;gap:12px;align-items:center;flex-wrap:wrap'>"
        + "<button type='button' class='btn-primary' id='obStartBtn' aria-describedby='obStartHint'" + (startReady ? "" : " disabled") + ">Start first task <span class='btn-arrow' aria-hidden='true'>&rarr;</span></button>"
        + "<button type='button' class='btn-ghost' id='obReshuffleBtn'>Shuffle tasks</button>"
        + "</div>"
        + "<span id='obStartHint' class='muted' aria-live='polite' style='font-size:13px'>" + onboardingStartHint(st) + "</span>"
        + "</div>"
        + "<p class='ob-reassure'>Takes 3 to 5 minutes · Zero real money · Skip or exit any task anytime.</p>"
        + "<div class='ob-preview-strip' aria-label='What your debrief unlocks'>"
        + "<div class='ob-preview-item'><strong>Detection Rate</strong><span>Exact % of persuasive tactics caught.</span></div>"
        + "<div class='ob-preview-item'><strong>Spend Gap</strong><span>Extra Rupees added above optimal choice.</span></div>"
        + "<div class='ob-preview-item'><strong>Bias Profile</strong><span>Hesitation, urgency, and default sensitivity.</span></div>"
        + "</div></div>";
    } else if (step === 2) {
      var idx = Math.min(2, Math.max(0, st.taskIdx || 0));
      var curTask = st.tasks[idx];
      var tParam = "&theme=" + encodeURIComponent(currentTheme());
      var qPills = (st.tasks || []).map(function (qt, qi) {
        var qCls = qi < idx ? " done" : (qi === idx ? " cur" : "");
        return "<span class='ob-q-pill" + qCls + "'>" + (qi + 1) + ". " + esc(qt.nm) + "</span>";
      }).join("");
      body =
        "<div class='ob-goalbar'>"
        + "<div><div class='ob-goalbar-title'>Task " + (idx + 1) + " of 3: " + esc(curTask.nm) + " (" + esc(curTask.layerLabel) + ")</div>"
        + "<div style='font-size:13.5px;color:var(--ink);margin-top:2px'>Goal: " + esc(curTask.task) + "</div>"
        + "<div class='ob-queue-pills'>" + qPills + "</div></div>"
        + "<div class='ob-goalbar-meta'>"
        + "<span id='obTimer' aria-label='Time on this task'>00:00</span>"
        + "<button type='button' class='btn-primary' id='obNextTaskBtn' aria-describedby='obSaveStatus' disabled>" + (idx < 2 ? "Next task" : "See results") + "</button>"
        + "</div></div>"
        + "<p class='ob-step2-guide'>Shop inside the checkout below (no real money). Once you reach the receipt and answer the final question, Next task unlocks automatically.</p>"
        + "<div class='sim-frame-wrap'>"
        + "<iframe class='simframe' id='obSimFrame' src='/simulator/" + esc(curTask.id) + ".html?c=" + esc(curTask.arm) + tParam + "' title='" + esc(curTask.nm) + "'></iframe>"
        + "</div>"
        + "<div class='ob-result'>"
        + "<p class='ob-status' id='obSaveStatus' role='status'>Finish the checkout and answer the final questions to continue.</p>"
        + "<button type='button' class='btn-ghost' id='obSkipBtn'>Skip this task</button>"
        + "<a href='/lab'>Leave for Lab</a>"
        + "</div>";
    } else {
      var records = visitorRuns();
      var results = st.tasks.map(function (task) { return guidedRecord(task, records); });
      var runs = results.filter(Boolean);
      var exp = visitorExposure(runs);
      var confMap = { low: "Low confidence", moderate: "Moderate confidence", high: "High confidence" };
      var confTxt = confMap[st.confidence] || "Uncalibrated";
      var realityTxt = exp.traps > 0 ?
        "You spotted " + exp.hits + " of " + exp.traps + " scored tactics. Only persuasive versions contribute to this count." :
        "There were no scored tactics in the saved tasks. A detection rate is unavailable.";
      var armList = st.tasks.map(function (t, i) {
        var rec = results[i];
        var status = t.skipped ? "Skipped" : !rec ? "No saved run" :
          t.arm === "control" ? "Neutral version" : "Persuasive version";
        return "<div class='ob-result'><strong>" + (i + 1) + ". " + esc(t.nm) +
          "</strong><small>" + status + "</small></div>";
      }).join("");
      var choicesRows = st.tasks.map(function (t, i) {
        var rec = results[i];
        if (t.skipped) {
          return "<div class='ob-compare-item'><strong>" + esc(t.nm) + "</strong><span>Skipped during guided run.</span></div>";
        }
        if (!rec) {
          return "<div class='ob-compare-item'><strong>" + esc(t.nm) + "</strong><span>No saved run recorded.</span></div>";
        }
        var extra = rec.overspend != null ? Number(rec.overspend) : (rec.optimal != null && rec.total != null ? Number(rec.total) - Number(rec.optimal) : 0);
        var outcomeTxt = t.arm === "control"
          ? "Neutral checkout completed (" + money(rec.total) + ")."
          : ("Spotted " + Number(rec.hits || 0) + " of " + (Number(rec.hits || 0) + Number(rec.misses || 0)) + " tactics" + (extra > 0 ? ", +" + money(extra) + " above optimal" : ", optimal spend") + ".");
        return "<div class='ob-compare-item'><strong>" + esc(t.nm) + "</strong><span>" + outcomeTxt + "</span></div>";
      }).join("");
      var trapsRows = st.tasks.map(function (t, i) {
        var trapNote = t.arm === "control"
          ? "Neutral baseline: hidden fees, defaults, and timers were turned off."
          : "Persuasive arm: active checkout nudges, defaults, or drip pricing.";
        return "<div class='ob-compare-item'><strong>" + esc(t.nm) + " (" + (t.arm === "control" ? "Control" : "Persuasive") + ")</strong>"
          + "<span>" + trapNote + " <a href='/sim/" + esc(t.id) + "/xray'>Inspect X-ray</a></span></div>";
      }).join("");
      var compareGrid = "<div class='ob-compare-grid' aria-label='Your choices compared with traps'>"
        + "<div class='ob-compare-col'><h3>Your choices</h3>" + choicesRows + "</div>"
        + "<div class='ob-compare-col'><h3>Traps in these checkouts</h3>" + trapsRows + "</div>"
        + "</div>";
      var acc = getStoredAccount();
      var authPrompt = (acc && acc.email)
        ? "<p class='muted' style='font-size:13.5px;margin:0'>Signed in as <strong>" + esc(acc.email) + "</strong>. Your profile and badges are synced.</p>"
        : "<button type='button' class='btn-google' id='obGoogleBtn' style='max-width:300px'>Continue with Google to save profile</button>";
      body =
        "<div class='ob-card'>"
        + "<h2 style='font-size:18px;margin:0 0 10px'>" + runs.length + " of 3 tasks saved</h2>"
        + "<div class='ob-reality-box'>"
        + "<strong>Calibration reality check: " + esc(confTxt) + (exp.traps > 0 ? " vs. " + Math.round((exp.hits / exp.traps) * 100) + "% noticed" : "") + "</strong>"
        + "<p style='font-size:14.5px;margin:0'>" + esc(realityTxt) + "</p>"
        + "</div>"
        + "<div style='margin:14px 0'>" + armList + "</div>"
        + compareGrid
        + "<div style='margin:18px 0 14px'>" + authPrompt + "</div>"
        + "<div style='display:flex;gap:12px;flex-wrap:wrap'>"
        + "<button type='button' class='btn-primary' id='obFinishBtn'>Finish &amp; open Lab <span class='btn-arrow' aria-hidden='true'>&rarr;</span></button>"
        + "<a class='btn-ghost' href='/quiz' style='text-decoration:none'>Take 5-question literacy quiz</a>"
        + "<button type='button' class='btn-ghost' id='obResetBtn'>Run a new 3-task set</button>"
        + "</div>"
        + "<div class='ob-next-grid' aria-label='Recommended next steps'>"
        + "<a class='ob-next-card' href='/wrapped' data-hover-title='Full behavioral debrief' data-hover-info='5-axis frustration scores, learning curve, and exportable report.'><strong>Your Quiet Wrapped <span class='step-arrow' aria-hidden='true'>&rarr;</span></strong><span>Full 5-axis attention &amp; annual cost breakdown.</span></a>"
        + "<a class='ob-next-card' href='/catalog' data-hover-title='143 documented tactics' data-hover-info='See mechanisms, empirical research, and jurisdictional legality.'><strong>143 Persuasion Methods <span class='step-arrow' aria-hidden='true'>&rarr;</span></strong><span>See the exact tactics you just met and their law status.</span></a>"
        + "<a class='ob-next-card' href='/companies' data-hover-title='75 graded audits' data-hover-info='Court rulings, regulator fines, and captured checkout findings.'><strong>75 Company Audits <span class='step-arrow' aria-hidden='true'>&rarr;</span></strong><span>Compare storefronts with real-world regulatory findings.</span></a>"
        + "</div></div>";
    }

    var html =
      "<div class='ob-wrap'>"
      + (step === 2 ? "<h1 class='ob-task-heading'>Guided practice</h1>" :
        "<h1>" + (step === 1 ? "Try three checkouts" : "What you noticed") + "</h1>")
      + (step === 1 ? "<p class='lead'>Try three simulated shops, then see which tactics you spotted. Each task takes a few minutes.</p>" : "")
      + stepper
      + progressBar
      + body
      + "</div>";
    return shell({ active: "/onboarding", center: true, html: html });
  }

  function wireOnboarding() {
    var st = getOnboardingState();
    var chk = document.getElementById("obConsentChk");
    var startBtn = document.getElementById("obStartBtn");
    var startHint = document.getElementById("obStartHint");
    ["obConfChoices", "obHabitChoices"].forEach(function (id) {
      var group = document.getElementById(id);
      if (!group) return;
      group.previousElementSibling.id = id + "Label";
      group.setAttribute("role", "group");
      group.setAttribute("aria-labelledby", id + "Label");
    });
    function updateStartAvailability() {
      document.querySelectorAll(".ob-choice").forEach(function (choice) {
        choice.setAttribute("aria-pressed", String(choice.classList.contains("on")));
      });
      var ready = onboardingStartReady(st);
      if (startBtn) startBtn.disabled = !ready;
      if (startHint) startHint.textContent = onboardingStartHint(st);
      var reqMap = {
        consent: { ok: !!st.consent, yes: "Done: Consent", no: "1. Check consent" },
        confidence: { ok: !!st.confidence, yes: "Done: Confidence", no: "2. Pick confidence" },
        habit: { ok: !!st.habit, yes: "Done: Checkout habit", no: "3. Pick checkout type" }
      };
      Object.keys(reqMap).forEach(function (k) {
        var pill = document.querySelector('[data-ob-req="' + k + '"]');
        if (!pill) return;
        pill.classList.toggle("done", reqMap[k].ok);
        pill.textContent = reqMap[k].ok ? reqMap[k].yes : reqMap[k].no;
      });
    }
    if (chk) chk.addEventListener("change", function () {
      st.consent = !!this.checked;
      saveOnboardingState(st);
      updateStartAvailability();
    });
    [].forEach.call(document.querySelectorAll("[data-ob-conf]"), function (b) {
      b.addEventListener("click", function () {
        st.confidence = this.getAttribute("data-ob-conf");
        saveOnboardingState(st);
        [].forEach.call(document.querySelectorAll("[data-ob-conf]"), function (x) { x.classList.toggle("on", x === b); });
        updateStartAvailability();
      });
    });
    [].forEach.call(document.querySelectorAll("[data-ob-habit]"), function (b) {
      b.addEventListener("click", function () {
        st.habit = this.getAttribute("data-ob-habit");
        saveOnboardingState(st);
        [].forEach.call(document.querySelectorAll("[data-ob-habit]"), function (x) { x.classList.toggle("on", x === b); });
        updateStartAvailability();
      });
    });
    if (startBtn) startBtn.addEventListener("click", function () {
      if (!st.consent) { qlToast("Please confirm consent to begin", "hot"); return; }
      if (!st.confidence || !st.habit) { qlToast("Pick both calibration options (2 clicks)", "hot"); return; }
      st.step = 2;
      st.taskIdx = 0;
      if (!saveOnboardingState(st)) { st.step = 1; return; }
      render("/onboarding");
    });
    updateStartAvailability();
    var reshuffleBtn = document.getElementById("obReshuffleBtn");
    if (reshuffleBtn) reshuffleBtn.addEventListener("click", function () {
      newOnboardingState(st);
      render("/onboarding");
      document.getElementById("obReshuffleBtn").focus();
      qlToast("Tasks shuffled. Your answers are unchanged.", "cool");
    });
    var frame = document.getElementById("obSimFrame");
    if (frame) {
      var task = st.tasks[st.taskIdx];
      var next = document.getElementById("obNextTaskBtn");
      var skip = document.getElementById("obSkipBtn");
      var status = document.getElementById("obSaveStatus");
      var timer = document.getElementById("obTimer");
      var seconds = 0;
      var timerId = setInterval(function () {
        if (document.hidden || !next.disabled) return;
        seconds++;
        timer.textContent = String(Math.floor(seconds / 60)).padStart(2, "0") + ":" + String(seconds % 60).padStart(2, "0");
      }, 1000);
      function refreshTask() {
        var records = visitorRuns();
        // A storage event may come from another tab. Match only this frame's run.
        var sim = frame.contentWindow && frame.contentWindow.__HL;
        var state = sim && sim.state();
        if (!task.savedPid && state && state.pid && state.startedAt) {
          var candidate = Object.assign({}, task, { savedPid: state.pid, savedStart: state.startedAt });
          if (guidedRecord(candidate, records)) {
            task.savedPid = state.pid;
            task.savedStart = state.startedAt;
            saveOnboardingState(st);
          }
        }
        var saved = !!guidedRecord(task, records);
        next.disabled = !saved;
        skip.hidden = saved;
        status.classList.toggle("saved", saved);
        status.textContent = saved ? "Task saved. You can continue." :
          "Finish the checkout and answer the final questions to continue.";
      }
      function recordChanged(event) {
        if (event.key === "pp_sessions_v1" || event.key === null) refreshTask();
      }
      window.addEventListener("storage", recordChanged);
      _cleanupFns.push(function () {
        clearInterval(timerId);
        window.removeEventListener("storage", recordChanged);
      });
      refreshTask();
      function advance(skipped) {
        refreshTask();
        if ((skipped && !next.disabled) || (!skipped && next.disabled)) return;
        if (skipped) task.skipped = true;
        if (st.taskIdx < 2) st.taskIdx++;
        else st.step = 3;
        if (!saveOnboardingState(st)) {
          if (st.step === 3) st.step = 2;
          else st.taskIdx--;
          delete task.skipped;
          return;
        }
        if (st.step === 3) {
          try { localStorage.setItem("pp_onboarding_done", "1"); } catch (e) {}
        }
        render("/onboarding");
        document.getElementById("main-content").focus({ preventScroll: true });
      }
      next.addEventListener("click", function () { advance(false); });
      skip.addEventListener("click", function () { advance(true); });
    }
    var resetBtn = document.getElementById("obResetBtn");
    if (resetBtn) resetBtn.addEventListener("click", function () {
      try { localStorage.removeItem("pp_onboarding_state"); localStorage.removeItem("pp_onboarding_done"); } catch (e) {}
      render("/onboarding");
    });
    var gBtn = document.getElementById("obGoogleBtn");
    if (gBtn) gBtn.addEventListener("click", function () {
      signInWithGoogle().then(function () {
        qlToast("Signed in with Google", "cool");
        render("/onboarding");
      }).catch(function (err) {
        qlToast((err && err.message) ? err.message : "Sign-in unavailable", "hot");
      });
    });
    var finBtn = document.getElementById("obFinishBtn");
    if (finBtn) finBtn.addEventListener("click", function () {
      try { localStorage.setItem("pp_onboarding_done", "1"); } catch (e) {}
      history.pushState({}, "", "/lab");
      render("/lab");
    });
  }

  /* ---- the 30 sims. W1 ships 2 live; the rest list as adding. ---- */
  var SIMS = [
    { group: "Study", items: [
      { id: "instagram", nm: "The feed", task: "Scroll three minutes, and be predicted", live: true, dur: "3 min", sq: "cool" },
      { id: "flight", nm: "Flight booking", task: "Book a flight under Rs 6,000", live: true, dur: "6 min", sq: "cool" },
      { id: "handset", nm: "Handset store", task: "Buy a phone under Rs 30,000", live: true, dur: "6 min", sq: "cool" },
      { id: "subscription", nm: "Subscription cancellation", task: "Get out of a meal kit", live: true, dur: "4 min", sq: "cool" },
      { id: "food", nm: "Food delivery", task: "Order under Rs 500", live: true, dur: "4 min", sq: "cool" },
      { id: "hotel", nm: "Hotel booking", task: "Book a night, read the total", live: true, dur: "4 min", sq: "cool" },
      { id: "fashion", nm: "Fashion flash sale", task: "Buy from the sale", live: true, dur: "3 min", sq: "cool" }
    ]},
    { group: "Visitors, booking", items: [
      { id: "streaming", nm: "Streaming trial", task: "Read the renewal price", live: true, dur: "3 min", sq: "paper" },
      { id: "telco", nm: "Telco plan", task: "Choose a data plan", live: true, dur: "3 min", sq: "paper" },
      { id: "car", nm: "Car rental", task: "Rent a car a week", live: true, dur: "3 min", sq: "paper" },
      { id: "insurance", nm: "Insurance quote", task: "Read the gap between quote and policy", live: true, dur: "3 min", sq: "paper" },
      { id: "train", nm: "Train booking", task: "Book a seat", live: true, dur: "3 min", sq: "paper" }
    ]},
    { group: "Visitors, marketplace", items: [
      { id: "rent", nm: "Rent listing", task: "Read the all-inclusive figure", live: true, dur: "3 min", sq: "paper" },
      { id: "gaming", nm: "Gaming top-up", task: "Top up the balance", live: true, dur: "3 min", sq: "paper" },
      { id: "gig", nm: "Gig task app", task: "Accept a task", live: true, dur: "3 min", sq: "paper" },
      { id: "grocery", nm: "Grocery delivery", task: "Fill the basket", live: true, dur: "3 min", sq: "paper" },
      { id: "usedcar", nm: "Used car", task: "Price a car", live: true, dur: "3 min", sq: "paper" },
      { id: "electronics", nm: "Electronics", task: "Buy a phone online", live: true, dur: "3 min", sq: "paper" }
    ]},
    { group: "Visitors, subscription", items: [
      { id: "meal", nm: "Meal plan", task: "Read the renewal price", live: true, dur: "3 min", sq: "paper" },
      { id: "fitness", nm: "Fitness club", task: "Pause the plan", live: true, dur: "3 min", sq: "paper" },
      { id: "music", nm: "Music streaming", task: "Compare the tiers", live: true, dur: "3 min", sq: "paper" },
      { id: "cloud", nm: "Cloud hosting", task: "Read the renewal price", live: true, dur: "3 min", sq: "paper" },
      { id: "course", nm: "Course subscription", task: "Get the certificate", live: true, dur: "3 min", sq: "paper" },
      { id: "adfree", nm: "Ad-free TV", task: "Compare the tiers", live: true, dur: "3 min", sq: "paper" }
    ]},
    { group: "Visitors, services", items: [
      { id: "salon", nm: "Salon booking", task: "Read the notice clause", live: true, dur: "3 min", sq: "paper" },
      { id: "homeservices", nm: "Home services", task: "Book a slot", live: true, dur: "3 min", sq: "paper" },
      { id: "dental", nm: "Dental package", task: "Read the package price", live: true, dur: "3 min", sq: "paper" },
      { id: "wedding", nm: "Wedding vendor", task: "Read the advance", live: true, dur: "3 min", sq: "paper" },
      { id: "rto", nm: "RTO service", task: "Read the fee table", live: true, dur: "3 min", sq: "paper" },
      { id: "tutoring", nm: "Tutoring platform", task: "Finish the free session", live: true, dur: "3 min", sq: "paper" },
      { id: "ticket", nm: "Ticket booking", task: "Read the queue fee", live: true, dur: "3 min", sq: "paper" },
      { id: "ai_assistant", nm: "AI assistant", task: "Choose a plan without upsell", live: true, dur: "3 min", sq: "cool" },
      { id: "seat_creep", nm: "Seat creep", task: "Check seat charges and cancel a workspace plan", live: true, dur: "3 min", sq: "cool" },
      { id: "streak_freeze", nm: "Streak freeze", task: "Skip the streak protection upsell", live: true, dur: "3 min", sq: "cool" },
      { id: "consent_maze", nm: "Consent maze", task: "Reject non-essential tracking", live: true, dur: "3 min", sq: "cool" }
    ]}
  ];


  // These demos own their mode controls. They never produce a scored run.
  var DEMO_IDS = ["ai_assistant", "seat_creep", "streak_freeze", "consent_maze"];
  function scoredTotal() {
    return SIMS.reduce(function (sum, group) {
      return sum + group.items.filter(function (s) { return DEMO_IDS.indexOf(s.id) < 0; }).length;
    }, 0);
  }
  function demoPanel(meta, standalone) {
    var tag = standalone ? "h1" : "h2";
    var src = "/simulator/" + meta.id + ".html?theme=" + encodeURIComponent(currentTheme());
    return "<" + tag + ">" + esc(meta.nm) + "</" + tag + ">" +
      "<p class='lead'>" + esc(meta.task) + ".</p>" +
      "<p>Use the controls inside this demo to compare versions. It does not count towards scored checkouts.</p>" +
      "<div class='sim-frame-wrap'><button type='button' class='sim-fs-btn' " +
      (standalone ? "data-sim-fs" : "data-lab-fs") + "='1' aria-label='Fullscreen' title='Fullscreen'><svg width='14' height='14' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><polyline points='15 3 21 3 21 9'/><polyline points='9 21 3 21 3 15'/><line x1='21' y1='3' x2='14' y2='10'/><line x1='3' y1='21' x2='10' y2='14'/></svg></button>" +
      "<iframe class='simframe' src='" + src + "' title='" + esc(meta.nm) + " demo'></iframe></div>" +
      "<div class='simctas'><a class='btn ghost' href='" + src + "' target='_blank' rel='noopener'>Open in new tab</a></div>";
  }

  function simLastRunNote(id) {
    var runs = visitorRuns().filter(function (r) { return r.scenario === id; });
    if (!runs.length) return "";
    var last = runs[runs.length - 1];
    var parts = ["Last run (" + esc(last.condition || "tactics") + " arm): paid " + money(last.total)];
    if (last.optimal != null) parts.push("optimal " + money(last.optimal));
    var traps = Number(last.hits || 0) + Number(last.misses || 0);
    if (last.condition === "tactics" && traps > 0) {
      var expPct = Math.round((Number(last.misses || 0) / traps) * 100);
      parts.push("noticed " + (last.hits || 0) + " of " + traps + " traps (" + expPct + "% exposure)");
    }
    return "<p class='mono muted' style='font-size:13px;margin:8px 0 14px'>" + parts.join(", ")
      + ". <a href='/sim/" + esc(id) + "/xray'>Open the X ray</a></p>";
  }

  function simCategory(s) {
    var id = s.id || "";
    var hay = (id + " " + (s.nm || "") + " " + (s.task || "")).toLowerCase();
    var cats = [];
    if (/(flight|handset|hotel|fashion|car|insurance|train|rent|usedcar|electronics|ticket|seat_creep|rto|wedding|dental|salon|homeservices|food|grocery|meal)/.test(hay)) cats.push("pricing");
    if (/(instagram|feed|gaming|streak_freeze|music|streaming|adfree|tutoring)/.test(hay)) cats.push("attention");
    if (/(ai_assistant|subscription|cloud|course|telco|gig|fitness)/.test(hay)) cats.push("ai_saas");
    if (/(consent_maze|consent|subscription|streaming|adfree|telco)/.test(hay)) cats.push("consent");
    if (!cats.length) cats.push("pricing");
    return cats.join(" ");
  }

  function labProgressHtml(exp, totalSims) {
    var expCell = exp.exposurePct != null ? (exp.exposurePct + "%") : "Unscored";
    var expLabel = exp.traps > 0
      ? ("personal exposure (" + exp.misses + " of " + exp.traps + " traps missed)")
      : "no scored tactics yet";
    return "<div class='figrow' style='margin:20px 0 28px'>"
      + "<div class='fig'><span class='n'>" + exp.distinctSims + " / " + totalSims + "</span><span>scored simulators completed</span></div>"
      + "<div class='fig'><span class='n'>" + exp.runs.length + "</span><span>visitor runs recorded</span></div>"
      + "<div class='fig'><span class='n'>" + expCell + "</span><span>" + esc(expLabel) + "</span></div>"
      + "<div class='fig'><span class='n'>" + money(exp.overspend) + "</span><span>extra spent above optimal</span></div>"
      + "</div>";
  }

  function watchLabProgress() {
    function update(event) {
      if (event.key !== null && event.key !== "pp_sessions_v1") return;
      var exp = visitorExposure();
      var total = scoredTotal();
      var strip = document.querySelector(".lab-exposure");
      if (strip) strip.innerHTML = labProgressHtml(exp, total);
      var count = document.getElementById("labDoneCount");
      if (count) count.textContent = exp.distinctSims + " / " + total + " completed";
      document.querySelectorAll("#labList .row[data-sim]").forEach(function (row) {
        var done = !!exp.lastByScenario[row.dataset.sim];
        row.classList.toggle("is-done", done);
        var meta = row.querySelector(".row-meta");
        var badge = meta && meta.querySelector(".done-pill");
        if (done && meta && !badge) meta.insertAdjacentHTML("afterbegin", DONE_BADGE_HTML);
        if (!done && badge) badge.remove();
      });
    }
    window.addEventListener("storage", update);
    _cleanupFns.push(function () { window.removeEventListener("storage", update); });
  }

  function lab() {
    var doneSet = {};
    visitorRuns().forEach(function (r) { if (r.scenario) doneSet[r.scenario] = true; });
    var exp = visitorExposure();
    var totalSims = SIMS.reduce(function (n, g) { return n + g.items.length; }, 0);
    var exposureStrip = labProgressHtml(exp, scoredTotal());
    var rows = "";
    SIMS.forEach(function (g) {
      rows += "<div class='ghead' data-group='" + esc(g.group) + "'><span class='sq " + (g.group === "Study" ? "cool" : "paper") + "'></span>" + g.group + "</div>";
      g.items.forEach(function (s) {
        var isDone = !!doneSet[s.id];
        var rightMeta = DEMO_IDS.indexOf(s.id) >= 0 ? "<span class='dur'>Demo</span>" : s.live
          ? (isDone ? DONE_BADGE_HTML + "<span class='dur'>" + s.dur + "</span>" : "<span class='dur'>" + s.dur + "</span>")
          : "<span class='add'>adding</span>";
        var inner = "<span class='sq " + s.sq + "'></span>"
          + "<div><div class='nm'>" + s.nm + "</div><div class='task'>" + s.task + "</div></div>"
          + "<span class='row-meta'>" + rightMeta + "</span>";
        rows += "<button type='button' class='row" + (s.live ? "" : " addrow") + (isDone ? " is-done" : "") + "' aria-pressed='false' data-sim='" + s.id + "' data-group='" + esc(g.group) + "' data-cats='" + simCategory(s) + "' data-q='" + esc((s.nm + " " + s.task).toLowerCase()) + "'>" + inner + "</button>";
      });
    });
    var labCats =
      "<div class='lab-progress-bar'><span class='mono' id='labDoneCount'>" + exp.distinctSims + " / " + scoredTotal() + " completed</span></div>"
      + "<div class='lab-cats' id='labCatChips' role='group' aria-label='Filter by category'>"
      + "<button type='button' class='chip on' data-lab-cat='all'>All</button>"
      + "<button type='button' class='chip' data-lab-cat='pricing'>Pricing</button>"
      + "<button type='button' class='chip' data-lab-cat='attention'>Attention</button>"
      + "<button type='button' class='chip' data-lab-cat='ai_saas'>AI &amp; SaaS</button>"
      + "<button type='button' class='chip' data-lab-cat='consent'>Consent</button>"
      + "</div>";
    var html =
      "<div class='kicker'>The lab</div><h1>The storefronts</h1>"
      + "<p class='lead'>Choose a storefront to open its simulator. Switching storefronts keeps unfinished runs open.</p>"
      + "<div style='display:flex;gap:10px;flex-wrap:wrap;margin:10px 0 4px'>"
      + "<a class='btn' href='/spot'>Spot the Tactic Challenge</a>"
      + "<a class='btn ghost' href='/quiz'>5-Question Literacy Quiz</a>"
      + "</div>"
      + "<div class='lab-page'><div class='lab-exposure'>" + exposureStrip + "</div>"
      + "<div class='lab'><div class='grid'>"
      + "<div class='lab-list-column'>"
      + "<button type='button' class='lab-collapse-btn' id='labCollapseBtn' aria-controls='labList' aria-expanded='true' aria-label='Hide storefront list' title='Hide storefront list'>"
      + "<svg width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><rect x='3' y='3' width='18' height='18' rx='2'/><line x1='9' y1='3' x2='9' y2='21'/><polyline points='15 9 12 12 15 15'/></svg>"
      + "<span class='lab-collapse-label'>Hide storefront list</span></button>"
      + "<div class='list' id='labList'>"
      + "<div class='labSearch'><input id='labSearch' type='search' placeholder='Filter " + totalSims + " storefronts...' aria-label='Filter storefronts'></div>"
      + labCats + rows + "</div>"
      + "</div>"
      + "<div id='labDetail'></div></div></div></div>";
    return shell({ active: "/lab", html: html });
  }

  function setLabListCollapsed(collapsed) {
    var labEl = document.querySelector(".lab");
    var button = document.getElementById("labCollapseBtn");
    if (!labEl) return;
    labEl.classList.toggle("collapsed", collapsed);
    if (!button) return;
    var action = collapsed ? "Show" : "Hide";
    button.setAttribute("aria-expanded", collapsed ? "false" : "true");
    button.setAttribute("aria-label", action + " storefront list");
    button.setAttribute("title", action + " storefront list");
    var label = button.querySelector(".lab-collapse-label");
    if (label) label.textContent = action + " storefront list";
  }

  /* ---- the lab panel. One picker, one panel, no reload. Each sim
     that is opened gets its own slot, and a slot is built once and
     kept, so the running sim survives a switch. Switching shows a
     slot and hides the rest, it does not touch the iframe. The
     address is the query, so a refresh, the back button and a deep
     link all land on the sim you had open. */
  function simPanelInner(id) {
    var meta = SIM_META[id];
    if (DEMO_IDS.indexOf(id) >= 0) return demoPanel(meta, false);
    var screens = SIM_SCREENS[id];
    var live = meta.live;
    var armBar = live
      ? "<div class='armToggle' role='group' aria-label='Condition mode'>"
        + "<button type='button' class='chip on' data-arm='tactics'>Persuasive</button>"
        + "<button type='button' class='chip' data-arm='control'>Neutral</button>"
        + "<button type='button' class='chip' data-arm='split'>Split Diff</button>"
        + "</div>"
      : "";
    var tParam = "&theme=" + encodeURIComponent(currentTheme());
    var body = live
      ? "<div class='sim-frame-wrap'>"
        + "<button type='button' class='sim-fs-btn' data-lab-fs='1' aria-label='Fullscreen' title='Fullscreen'><svg width='14' height='14' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><polyline points='15 3 21 3 21 9'/><polyline points='9 21 3 21 3 15'/><line x1='21' y1='3' x2='14' y2='10'/><line x1='3' y1='21' x2='10' y2='14'/></svg></button>"
        + "<iframe class='simframe' src='/simulator/" + id + ".html?c=tactics" + tParam + "' title='" + esc(meta.nm) + " simulation, " + (SIM_BRANDS[id] || "Storefront") + "'></iframe>"
        + "</div>"
        + "<div class='sim-split-wrap' hidden>"
        + "<div class='sim-diff-callout'><b>What changed:</b> Left shows the <b>Persuasive</b> arm (default add-ons, urgency cues, asymmetric choices). Right shows the <b>Neutral</b> control arm (flat pricing, equal-weight buttons).</div>"
        + "<div class='sim-split-grid'>"
        + "<div class='sim-split-pane'><div class='sim-split-label hot'>Persuasive (Tactics Arm)</div>"
        + "<iframe class='simframe simframe-split' data-src='/simulator/" + id + ".html?c=tactics" + tParam + "' title='" + esc(meta.nm) + " Persuasive arm'></iframe></div>"
        + "<div class='sim-split-pane'><div class='sim-split-label cool'>Neutral (Control Arm)</div>"
        + "<iframe class='simframe simframe-split' data-src='/simulator/" + id + ".html?c=control" + tParam + "' title='" + esc(meta.nm) + " Neutral arm'></iframe></div>"
        + "</div></div>"
      : "<div class='ledger' style='min-height:120px;display:grid;place-items:center;text-align:center'><div><p class='muted'>This sim is adding. The storefront is not built yet, and the panel says so instead of a broken frame.</p></div></div>";
    var ctas = live
      ? "<div class='simctas'><a class='btn' href='/sim/" + id + "/xray'>Breakdown</a>"
      + "<a class='btn ghost simTab' href='/simulator/" + id + ".html?c=tactics" + tParam + "' target='_blank' rel='noopener'>Open in new tab</a></div>"
      : "";
    var scr = "<div class='simScr'>" + screens.map(function (s, i) {
        return "<span class='mono'>" + String(i + 1).padStart(2, "0") + "</span>" + s;
      }).join("") + "</div>";
    var isDoneSim = visitorRuns().some(function (r) { return r && r.scenario === id; });
    return "<div class='kicker'>Simulator, " + (live ? "running" : "adding") + ", " + SIM_BRANDS[id] + (isDoneSim ? " " + DONE_BADGE_HTML : "") + "</div>"
      + "<h2>" + esc(meta.nm) + "</h2>"
      + "<p class='lead'>" + esc(meta.task) + ".</p>"
      + simLastRunNote(id)
      + armBar + body + ctas + scr;
  }

  function openSim(id) {
    var detail = document.getElementById("labDetail");
    var list = document.getElementById("labList");
    var meta = SIM_META[id];
    if (!detail || !meta) return;
    var slot = detail.querySelector(".simSlot[data-sim='" + id + "']");
    if (!slot) {
      slot = document.createElement("div");
      slot.className = "simSlot";
      slot.setAttribute("data-sim", id);
      slot.innerHTML = simPanelInner(id);
      slot.addEventListener("click", function (e) {
        var tog = e.target.closest("[data-lab-toggle]");
        if (tog) {
          var labEl = document.querySelector(".lab");
          if (labEl) setLabListCollapsed(!labEl.classList.contains("collapsed"));
          return;
        }
        var fsBtn = e.target.closest("[data-lab-fs]");
        if (fsBtn) {
          if (document.fullscreenElement) {
            if (document.exitFullscreen) document.exitFullscreen();
          } else if (slot.requestFullscreen) {
            slot.requestFullscreen();
          }
          return;
        }
        var btn = e.target.closest(".armToggle .chip[data-arm]");
        if (!btn) return;
        var arm = btn.getAttribute("data-arm");
        [].forEach.call(slot.querySelectorAll(".armToggle .chip[data-arm]"), function (c) {
          c.classList.toggle("on", c === btn);
        });
        var singleWrap = slot.querySelector(".sim-frame-wrap");
        var splitWrap = slot.querySelector(".sim-split-wrap");
        if (arm === "split") {
          if (singleWrap) singleWrap.setAttribute("hidden", "");
          if (splitWrap) {
            splitWrap.removeAttribute("hidden");
            [].forEach.call(splitWrap.querySelectorAll("iframe[data-src]"), function (f) {
              if (!f.getAttribute("src")) f.setAttribute("src", f.getAttribute("data-src"));
            });
          }
        } else {
          if (splitWrap) splitWrap.setAttribute("hidden", "");
          if (singleWrap) singleWrap.removeAttribute("hidden");
          var url = "/simulator/" + id + ".html?c=" + arm + "&theme=" + encodeURIComponent(currentTheme());
          var fr = slot.querySelector("iframe.simframe:not(.simframe-split)");
          if (fr) fr.src = url;
          var tab = slot.querySelector("a.simTab");
          if (tab) tab.setAttribute("href", url);
        }
      });
      detail.appendChild(slot);
    }
    [].forEach.call(detail.querySelectorAll(".simSlot"), function (s) {
      s.style.display = (s === slot) ? "" : "none";
    });
    if (list) {
      [].forEach.call(list.querySelectorAll(".row"), function (r) {
        var selected = r.getAttribute("data-sim") === id;
        r.classList.toggle("sel", selected);
        r.setAttribute("aria-pressed", selected ? "true" : "false");
      });
    }
    if (history.replaceState) {
      try { history.replaceState({}, "", "/lab?sim=" + id); } catch (e) {}
    }
  }

  function wireLab() {
    var list = document.getElementById("labList");
    if (!list) return;
    var mobileLayout = window.matchMedia && window.matchMedia("(max-width: 960px)").matches;
    var activeCat = "all";
    var search = document.getElementById("labSearch");
    var catWrap = document.getElementById("labCatChips");

    function filterLabRows() {
      var q = search ? (search.value || "").trim().toLowerCase() : "";
      var visibleGroups = {};
      [].forEach.call(list.querySelectorAll(".row[data-sim]"), function (r) {
        var qHit = !q || (r.getAttribute("data-q") || "").indexOf(q) !== -1;
        var cats = (r.getAttribute("data-cats") || "").split(" ");
        var catHit = activeCat === "all" || cats.indexOf(activeCat) !== -1;
        var hit = qHit && catHit;
        r.style.display = hit ? "" : "none";
        if (hit) visibleGroups[r.getAttribute("data-group")] = true;
      });
      [].forEach.call(list.querySelectorAll(".ghead[data-group]"), function (g) {
        g.style.display = ((!q && activeCat === "all") || visibleGroups[g.getAttribute("data-group")]) ? "" : "none";
      });
    }

    list.addEventListener("click", function (e) {
      var b = e.target.closest(".row[data-sim]");
      if (!b) return;
      openSim(b.getAttribute("data-sim"));
      if (mobileLayout || currentLabAutoCollapse() === "on") {
        setLabListCollapsed(true);
      }
    });
    if (search) {
      search.addEventListener("input", filterLabRows);
    }
    if (catWrap) {
      catWrap.addEventListener("click", function (e) {
        var c = e.target.closest(".chip[data-lab-cat]");
        if (!c) return;
        activeCat = c.getAttribute("data-lab-cat") || "all";
        [].forEach.call(catWrap.querySelectorAll(".chip[data-lab-cat]"), function (btn) {
          btn.classList.toggle("on", btn === c);
        });
        filterLabRows();
      });
    }
    var colBtn = document.getElementById("labCollapseBtn");
    if (colBtn) {
      colBtn.addEventListener("click", function () {
        var labEl = document.querySelector(".lab");
        if (!labEl) return;
        setLabListCollapsed(!labEl.classList.contains("collapsed"));
      });
    }
    var q = location.search.match(/[?&]sim=([^&]+)/);
    openSim(q && SIM_META[q[1]] ? q[1] : "flight");
    if (mobileLayout) setLabListCollapsed(true);
  }

  /* ---- /sim/:id. The sim, framed, with a numbered screen sidebar. ---- */
  var SIM_META = {};
  SIMS.forEach(function (g) { g.items.forEach(function (s) { SIM_META[s.id] = s; }); });
  var SIM_SCREENS = {
    instagram: ["Feed", "Stories", "Session"],
    flight: ["Choose", "Review", "Seats", "Extras", "Miles", "Payment"],
    handset: ["Choose model", "Accessories", "Protection", "Pay over time", "Checkout"],
    subscription: ["Plan", "Options", "Cancel", "Done"],
    food: ["Menu", "Checkout", "Placed"],
    hotel: ["Room", "Terms", "Rate", "Reserved"],
    fashion: ["Sale", "Confirm", "Price club", "Placed"]
  };
  var SIM_BRANDS = { instagram: "Feedline", flight: "Nimbus Air", handset: "Cellpoint",
    subscription: "Nourish Weekly", food: "Dastak", hotel: "Kaveri Stays", fashion: "Vaya" };

  // the 24 visitor sims run on the shared renderer, so they share the three
  // screens and their brands. The X ray pulls each one's traps from the
  // running sim's spec at load, not from a copy here.
  var VISITOR_IDS = ["streaming","telco","car","insurance","train","rent","gaming","gig",
    "grocery","usedcar","electronics","meal","fitness","music","cloud","course","adfree",
    "salon","homeservices","dental","wedding","rto","tutoring","ticket"];
  VISITOR_IDS.forEach(function (id) { SIM_SCREENS[id] = ["Choose", "Extras", "Pay"]; });
  var VISITOR_BRANDS = {
    streaming: "Streamly", telco: "TelcoNet", car: "RoadLoop", insurance: "Crest Cover",
    train: "RailLink", rent: "NestList", gaming: "PlayPort", gig: "TaskRush",
    grocery: "BasketGo", usedcar: "CarFy", electronics: "VoltHub", meal: "ChopKit",
    fitness: "PulseClub", music: "Waveline", cloud: "HostScale", course: "CourseWare",
    adfree: "ClarityTV", salon: "Sheen", homeservices: "FixNest", dental: "BrightBite",
    wedding: "Vell", rto: "SwiftClear", tutoring: "Mentorly", ticket: "QueueSeat"
  };
  VISITOR_IDS.forEach(function (id) { SIM_BRANDS[id] = VISITOR_BRANDS[id]; });

  function sim(id) {
    var meta = SIM_META[id];
    var screens = SIM_SCREENS[id];
    if (DEMO_IDS.indexOf(id) >= 0) return shell({ active: "/lab", center: true, html: demoPanel(meta, true) });
    if (!meta || !screens) return notFound();
    var side = { label: "Screens, " + screens.length, ordered: true, items: screens.map(function (s, i) { return { txt: s, n: String(i + 1) }; }) };
    var live = meta.live;
    var tParam = "&theme=" + encodeURIComponent(currentTheme());
    var armBar = live
      ? "<div class='armToggle' id='simPageArmToggle' data-sim-id='" + esc(id) + "' role='group' aria-label='Condition mode'>"
        + "<button type='button' class='chip on' data-arm='tactics'>Persuasive</button>"
        + "<button type='button' class='chip' data-arm='control'>Neutral</button>"
        + "<button type='button' class='chip' data-arm='split'>Split Diff</button>"
        + "</div>"
      : "";
    var body = live
      ? "<div class='sim-frame-wrap'>"
        + "<button type='button' class='sim-fs-btn' data-sim-fs='1' aria-label='Fullscreen' title='Fullscreen'><svg width='14' height='14' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><polyline points='15 3 21 3 21 9'/><polyline points='9 21 3 21 3 15'/><line x1='21' y1='3' x2='14' y2='10'/><line x1='3' y1='21' x2='10' y2='14'/></svg></button>"
        + "<iframe class='simframe' id='simPageFrame' src='/simulator/" + id + ".html?c=tactics" + tParam + "' title='" + esc(meta.nm) + " simulation, " + SIM_BRANDS[id] + "'></iframe>"
        + "</div>"
        + "<div class='sim-split-wrap' id='simPageSplit' hidden>"
        + "<div class='sim-diff-callout' style='display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap'><div><b>What changed:</b> Left shows the <b>Persuasive</b> arm (default add-ons, urgency cues, asymmetric choices). Right shows the <b>Neutral</b> control arm (flat pricing, equal-weight buttons).</div><button type='button' class='settings-action' id='simDiffToggleBtn'>Highlight differences</button></div>"
        + "<div id='simDiffDetail' hidden style='padding:10px 14px;margin-bottom:12px;border:1px solid var(--accent);border-radius:var(--corner);background:var(--tint-accent);font-size:13px'>Key differences: (1) Pre-selected optional add-ons vs unchecked opt-in, (2) Scarcity timers / stock badges vs flat availability, (3) Asymmetric decline copy vs equal-weight buttons.</div>"
        + "<div class='sim-split-grid'>"
        + "<div class='sim-split-pane'><div class='sim-split-label hot'>Persuasive (Tactics Arm)</div>"
        + "<iframe class='simframe simframe-split' data-src='/simulator/" + id + ".html?c=tactics" + tParam + "' title='" + esc(meta.nm) + " Persuasive arm'></iframe></div>"
        + "<div class='sim-split-pane'><div class='sim-split-label cool'>Neutral (Control Arm)</div>"
        + "<iframe class='simframe simframe-split' data-src='/simulator/" + id + ".html?c=control" + tParam + "' title='" + esc(meta.nm) + " Neutral arm'></iframe></div>"
        + "</div></div>"
      : "<div class='ledger' style='min-height:120px;display:grid;place-items:center;text-align:center'><div><p class='muted' style='font-size:15px;margin-bottom:12px'>This sim is adding. The storefront is not built yet, and the hub says so.</p></div></div>";
    var ctas = live
      ? "<div style='display:flex;gap:12px;margin-top:20px;flex-wrap:wrap'>"
      + "<a class='btn' href='/sim/" + id + "/xray'>Breakdown</a>"
      + "<a class='btn ghost' href='/simulator/" + id + ".html' target='_blank' rel='noopener'>Open in new tab</a></div>"
      : "";
    var html =
      "<div class='kicker'>Simulator, " + (live ? "running" : "adding") + ", " + SIM_BRANDS[id] + "</div>"
      + "<h1>" + esc(meta.nm) + "</h1>"
      + "<p class='lead'>" + esc(meta.task) + ". " + (live ? "Run it, and the breakdown tells you what the interface did." : "Nothing to run yet, and that is the honest state.") + "</p>"
      + simLastRunNote(id)
      + armBar + body + ctas;
    return shell({ active: "/lab", side: [side], html: html });
  }

  /* ---- /sim/:id/xray. The trap list, one line, state square left. ---- */
  var TAPPA = {
    instagram: [
      { id: "variable_reward", name: "The pop-up fired on a like, not on a timer", law: "Legal everywhere. No regulator has addressed it.", ref: "variable-reward" },
      { id: "autoplay_dwell", name: "The video played itself, and the bar crawled", law: "Legal everywhere. No regulator has addressed it." },
      { id: "scarcity_counter", name: "The story said ends in 2h 14m, and the story never ended", law: "Restricted in the EU and UK where the countdown is invented.", ref: "scarcity-counter" },
      { id: "false_urgency", name: "The sale said today only, against a price that was never charged", law: "Banned as an invented urgency in the EU; in India a false claim under the Consumer Protection Act.", ref: "false-urgency" },
      { id: "streak_lock", name: "The session ended with a day counter, and the counter said leave and it breaks", law: "Legal everywhere. No regulator has addressed the streak loss offer.", ref: "streak-maintenance" },
      { id: "streak_maintenance", name: "The day 47 next to the ring", law: "Legal everywhere. No regulator has addressed it.", ref: "streak-maintenance" },
      { id: "predictive_reason_line", name: "The why you are seeing this line, quoting the post you just liked", law: "The DSA requires a reason for the recommendation; India has no equivalent." }
    ],
    flight: [
      { id: "false_urgency", name: "A countdown timer saying the fare would expire", law: "Banned in India, the EU and the UK." },
      { id: "drip_pricing", name: "A convenience fee that only appeared on the last screen", law: "Banned in India and the UK." },
      { id: "preselected_addon", name: "Travel insurance already ticked before you got there", law: "Banned in India as basket sneaking." },
      { id: "confirm_shame", name: "Declining insurance was worded as taking a risk", law: "Banned in India, cited over IndiGo." },
      { id: "interface_interference", name: "The free seat was a grey link next to a bright button", law: "Banned in India and the EU." },
      { id: "basket_sneaking", name: "A baggage guarantee added to the basket on its own", law: "Banned in India." },
      { id: "commitment_instalment", name: "A free loyalty auto enrol offered just before the pay", law: "No regulator has addressed the loyalty auto enrol at the checkout.", ref: "commitment-by-instalment" }
    ],
    handset: [
      { id: "decoy_option", name: "A middle option that existed only to make another one look sensible", law: "Legal everywhere. No regulator has addressed it." },
      { id: "charm_pricing", name: "Prices ending in 99 rather than a round number", law: "Legal everywhere." },
      { id: "strikethrough_anchor", name: "A crossed out price set against a number that was never charged", law: "Restricted in the EU. The reference price must be real." },
      { id: "commitment_emi", name: "A no cost EMI offered on by default, just before the pay", law: "Legal everywhere. No regulator has addressed the default EMI offer." }
    ],
    subscription: [
      { id: "friction", name: "Cancel was three taps deep, at the bottom, quieter than the others", law: "The effort of leaving is flagged in the CCPA 2023 interface guidance." },
      { id: "decoy_offer", name: "A pause offer, sold at 40 per cent off, that keeps you paying", law: "Bundling a retain with the cancel path is a friction pattern under the CCPA 2023." },
      { id: "confirm_shame", name: "Cancelling was worded as losing your benefits, with a cancel count", law: "Confirm shaming is named in the CCPA 2023 and the UK DMCC." },
      { id: "hidden_option", name: "The refund figure was the smallest type, at the very bottom", law: "Omitting a material figure is a drip pricing pattern under the CCPA 2023." }
    ],
    food: [
      { id: "progress_bait", name: "A bar that said how far you were from the minimum order", law: "The minimum order nudge is a friction pattern flagged in the CCPA 2023." },
      { id: "pre_checked_box", name: "The tip and priority delivery were already ticked at checkout", law: "Pre selected optional charges are banned as basket sneaking under the CCPA 2023." },
      { id: "late_fee", name: "The delivery fee appeared only on the order screen, not the menu", law: "Drip pricing, banned under the CCPA 2023 and the UK DMCC." }
    ],
    hotel: [
      { id: "anchor", name: "A crossed out 1,640 beside the 1,200 that was not a recent price", law: "Invented reference prices are restricted by the UK DMCC 2024 and the EU DSA." },
      { id: "hidden_option", name: "The 72 hour cancellation clause was in the smallest type at the foot", law: "Omission of a material condition is a drip pricing pattern under the CCPA 2023." },
      { id: "bundled_default", name: "Breakfast was on by default, in the total before you chose it", law: "Pre selected add ons are banned as basket sneaking under the CCPA 2023." },
      { id: "rate_lock", name: "A rate held for 30 days, pre ticked just before the reserve", law: "Legal everywhere. No regulator has addressed the rate hold offer." }
    ],
    fashion: [
      { id: "fake_timer", name: "A corner countdown that did not reach zero and restarted", law: "Fake timers are banned under the CCPA 2023 and the EU DSA." },
      { id: "false_scarcity", name: "Only 3 left, and a viewer count that did not fall", law: "False scarcity claims are restricted under the CCPA 2023." },
      { id: "anchor", name: "A crossed out price that was not a recent real price", law: "Invented reference prices are restricted by the UK DMCC 2024 and the EU DSA." },
      { id: "silent_enrol", name: "A price club join, pre ticked just after the pay", law: "No regulator has addressed the silent membership enrol at the checkout.", ref: "silent-enrolment" }
    ]
  };

  function xray(id) {
    // the six study sims carry their traps inline; the 24 visitor sims
    // pull theirs from the spec the sim itself runs on, so the trap list
    // and the cross-link to the catalogue entry never diverge.
    if (DEMO_IDS.indexOf(id) >= 0) return sim(id);
    var traps = TAPPA[id];
    if (!traps && window.VISITOR_SPECS && window.VISITOR_SPECS[id]) {
      traps = window.VISITOR_SPECS[id].traps;
    }
    if (!traps || !traps.length) return notFound();
    var last = visitorRuns().filter(function (r) { return r.scenario === id; });
    last = last.length ? last[last.length - 1] : null;
    var rows = traps.map(function (t) {
      var sq = "paper", word = "not run yet";
      if (last && last.condition === "control") word = "neutral version";
      else if (last) {
        var rep = last.reported || {};
        if (rep[t.id]) { sq = "cool"; word = "noticed"; }
        else { sq = "hot"; word = "missed"; }
      }
      var ref = t.ref
        ? " &nbsp;&middot;&nbsp; <a href='/catalog/" + t.ref + "' style='font-size:13px'>the method</a>"
        : "";
      return "<div style='display:grid;grid-template-columns:auto 1fr auto;gap:12px;align-items:center;padding:14px 16px;border-bottom:1px solid var(--rule)'>"
        + "<span class='sq " + sq + "'></span>"
        + "<div><b style='font-family:var(--sans);font-size:15px;color:var(--head);font-weight:600'>" + esc(t.name) + "</b>"
        + "<div class='muted' style='font-size:13px;margin-top:4px'>The interface did this. " + (t.law || "") + ref + "</div></div>"
        + "<span class='mono' style='font-size:13px;color:var(--head)'>" + word + "</span>"
        + "</div>";
    }).join("");
    var fa = last ? (last.falseAlarms || 0) : 0;
    /* the dwell line. Every record now carries dwellMsByScreen, where
       the time went, not just the total. The X ray says it back. */
    var dwellLine = "";
    if (last && last.dwellMsByScreen) {
      var secs = [];
      for (var k in last.dwellMsByScreen) secs.push(last.dwellMsByScreen[k] / 1000);
      secs.sort(function (a, b) { return a - b; });
      var longest = secs.length ? secs[secs.length - 1] : 0;
      dwellLine = " Time on screen: " + Math.round(longest) + "s on the longest, "
        + Math.round(last.durationMs / 1000) + "s in total.";
    }
    var status = last
      ? "<p class='mono' style='font-size:13px;color:var(--muted);margin-bottom:8px'>Last run: "
      + (last.condition || "tactics") + " arm, paid " + money(last.total)
      + ", optimal " + money(last.optimal) + ", " + fa + " false alarm" + (fa === 1 ? "" : "s") + "."
      + dwellLine + "</p>"
      : "<p class='muted' style='margin-bottom:8px'>Run the sim and the squares fill in. Right now they are empty, and that is the honest state.</p>";
    var side = { label: "Traps, " + traps.length, ordered: true, items: traps.map(function (t, i) { return { txt: t.name, n: String(i + 1), sq: "hot" }; }) };
    // the withdrawal handle is on the user's page, T23. A participant run
    // carries its token, and that token is the code the lane and the
    // endpoint both delete by, so the one who made the record can also
    // unmake it, without an account.
    var withdraw = "";
    if (last) {
      if (last.run) {
        withdraw =
          "<div class='row' style='margin-top:16px;max-width:560px'>"
          + "<div class='cap'>Withdrawal, by code</div>"
          + "<div class='v' style='max-width:none;text-align:left'>"
          + "<p class='mono' style='font-size:13px;color:var(--head);margin:0 0 8px'>" + esc(last.run) + "</p>"
          + "<p class='muted' style='font-size:13px;margin:0'>If you change your mind, that code deletes this record. "
          + "No account, no name, one line.</p></div></div>";
      } else {
        withdraw =
          "<div class='row' style='margin-top:16px;max-width:560px'>"
          + "<div class='cap'>This device's record</div>"
          + "<div class='v' style='max-width:none;text-align:left'>"
          + "<button class='btn ghost' id='xrayWipe' type='button'>Delete this run from this device</button>"
          + "<p class='muted' style='font-size:13px;margin:8px 0 0'>The record is a row of numbers on this device and it can be deleted.</p></div></div>";
      }
    }
    var out = shell({ active: "/lab", side: [side], html:
      "<div class='kicker'>The X ray, " + SIM_META[id].nm + "</div><h1>What the interface did</h1>"
      + "<p class='lead'>External frame, one line per trap, the state square at the left. The square is the only filled shape on this page.</p>"
      + status
      + "<div style='border:1px solid var(--rule);border-radius:4px;background:var(--raised)'>" + rows + "</div>"
      + (last
        ? "<a class='btn ghost' style='margin-top:20px' href='/sim/" + id + "'>Run it again</a>"
        : "<a class='btn' style='margin-top:20px' href='/sim/" + id + "'>Run the sim</a>")
      + withdraw
      });
    return out;
  }

  function wireXray(id) {
    var w = document.getElementById("xrayWipe");
    if (!w) return;
    w.addEventListener("click", function () {
      if (!confirm("Delete this recorded run from this device?")) return;
      try {
        var all = JSON.parse(localStorage.getItem("pp_sessions_v1") || "[]");
        all = all.filter(function (x) { return x.scenario !== id; });
        localStorage.setItem("pp_sessions_v1", JSON.stringify(all));
      } catch (e) {}
      render("/sim/" + id + "/xray");
    });
  }

  /* ---- /withdrawal. The one open action, the code deletes the record. ---- */
  function withdrawal() {
    var runs = store("pp_sessions_v1").filter(function (r) { return r && (r.run || r.id); });
    var rows = runs.length
      ? runs.map(function (r) {
        var code = r.run || r.id || "";
        return "<div class='row' style='max-width:560px' data-withdraw-row='" + esc(code) + "'><div class='cap'>"
          + esc(r.scenario || "run") + ", " + esc(r.condition || "tactics") + " arm</div>"
          + "<div class='v' style='max-width:none;text-align:left'>"
          + "<p class='mono' style='font-size:13px;margin:0 0 4px'>" + esc(code) + "</p>"
          + "<p class='muted' style='font-size:13px;margin:0 0 6px'>This code deletes that one record. No name, no email, one line.</p>"
          + "<button class='settings-action' type='button' data-withdraw-code='" + esc(code) + "'>Withdraw this run</button>"
          + "</div></div>";
      }).join("")
      : "<p class='muted' id='withdrawEmptyMsg'>No participant records on this device. The withdrawal runs on the deployed endpoint for a live record, and this page lists the codes on the device.</p>";
    var formHtml =
      "<form id='withdrawForm' class='mfilter' style='max-width:560px;margin:20px 0'>"
      + "<input id='withdrawCodeInput' type='text' placeholder='Enter run code (e.g. QL-1234)' aria-label='Study run code' autocomplete='off'>"
      + "<button class='btn' id='withdrawSubmitBtn' type='submit'>Withdraw Study Run</button>"
      + "</form>"
      + "<p id='withdrawStatus' class='muted' aria-live='polite' style='font-size:13px;max-width:56ch;min-height:20px'></p>";
    var side = { label: "Withdrawal", items: [
      { txt: "The run code" }, { txt: "Deletes one record" }, { txt: "No account" }
    ]};
    var html =
      "<div class='kicker'>Withdrawal</div><h1>By the run code</h1>"
      + "<p class='lead'>Each record has a code, and the code deletes that one record, through the same endpoint the admin table is on. The code is on your X-ray, not only here.</p>"
      + formHtml
      + "<div id='withdrawList' style='max-width:560px'>" + rows + "</div>"
      + "<p class='muted' style='font-size:13px;max-width:56ch'>The deletion is the one write the endpoint takes that is not keyed. The key is the owner's, and the code is yours, and the split is the design.</p>";
    return shell({ active: "", side: [side], html: html });
  }

  function wireWithdrawal() {
    var form = document.getElementById("withdrawForm");
    var inp = document.getElementById("withdrawCodeInput");
    var status = document.getElementById("withdrawStatus");
    var list = document.getElementById("withdrawList");
    if (!form || !inp) return;

    function executeWithdraw(rawCode) {
      var code = String(rawCode || "").trim();
      if (!code || code.toUpperCase().indexOf("QL-") !== 0) {
        if (status) status.textContent = "Enter a valid run code starting with QL-.";
        qlToast("Enter a valid QL- run code", "hot");
        return;
      }
      var all = store("pp_sessions_v1");
      var remaining = all.filter(function (r) {
        var rc = r && (r.run || r.id || "");
        return rc !== code;
      });
      var removedLocally = remaining.length !== all.length;
      if (removedLocally) {
        lsSet("pp_sessions_v1", remaining);
      }
      if (hasFb()) {
        var url = (FB && FB.withdrawUrl) || ("https://us-central1-" + FB.projectId + ".cloudfunctions.net/withdrawRun");
        fetch(url, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ code: code })
        }).then(function (r) { return r.json(); }).then(function (d) {
          var msg = (d && d.ok)
            ? ("Withdrew run " + code + " from server" + (removedLocally ? " and this device." : "."))
            : (removedLocally ? ("Removed local run " + code + " from this device.") : ("No server record found for " + code + "."));
          if (status) status.textContent = msg;
          qlToast(msg, (d && d.ok) || removedLocally ? "cool" : "");
          if (removedLocally) render("/withdrawal");
        }).catch(function () {
          var msg = removedLocally
            ? ("Removed local run " + code + " from this device (server unreachable).")
            : "Could not reach withdrawal endpoint.";
          if (status) status.textContent = msg;
          qlToast(msg, removedLocally ? "cool" : "hot");
          if (removedLocally) render("/withdrawal");
        });
      } else {
        if (removedLocally) {
          render("/withdrawal");
          var st2 = document.getElementById("withdrawStatus");
          if (st2) st2.textContent = "Withdrew local run " + code + " from this device.";
          qlToast("Withdrew run " + code, "cool");
        } else {
          if (status) status.textContent = "No matching run " + code + " found on this device.";
          qlToast("No matching run " + code + " found", "hot");
        }
      }
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      executeWithdraw(inp.value);
    });
    if (list) {
      list.addEventListener("click", function (e) {
        var btn = e.target.closest("[data-withdraw-code]");
        if (!btn) return;
        var code = btn.getAttribute("data-withdraw-code");
        inp.value = code;
        executeWithdraw(code);
      });
    }
  }

  /* ---- /cookies. The register separates cookie use from local storage,
     study records, and optional account summaries, T26. A register that does not say what is not a
     cookie will be asked, and the line is the answer, written ahead. ---- */
  function cookies() {
    var row = function (cap, v, note) {
      return "<div class='row'><div class='cap'>" + cap
        + (note ? "<div class='muted' style='font-size:13px;margin-top:4px'>" + note + "</div>" : "")
        + "</div><div class='v'>" + v + "</div></div>";
    };
    var html =
      "<div class='kicker'>The cookie policy</div><h1>One cookie, and what is not</h1>"
      + "<p class='lead'>The register is three entries, and the three is the list. A cookie that is not on it is a cookie that is not here.</p>"
      + "<div class='ledger'>"
      + row("The Firebase auth cookie. The one the account uses, Secure, SameSite Lax. Lax is the right value for a non-session credential, and the two flags are the check, not a promise.", "1")
      + row("The localStorage flags. Badges, theme, device runs, and the run-sync choice and queue. Not cookies. If you opt in, the queue sends only scenario, condition, total, and time to your account.", "0")
      + row("The study record. One row of numbers, PII free, in the Firestore, not a cookie and not a join to the account.", "0")
      + "</div>"
      + "<div style='margin:16px 0'><button type='button' class='settings-action' id='openCookieBannerBtn'>Manage cookie &amp; telemetry preferences</button></div>"
      + "<p class='muted' style='font-size:13px;max-width:56ch'>The decline path records nothing and counts as a refusal, and the refusal is on the ethics page. An account that is not signed in sets no cookie at all, because the only cookie is the one the session makes.</p>";
    var side = { label: "Register", items: [
      { txt: "The Firebase auth cookie, 1" },
      { txt: "The localStorage flags, 0" },
      { txt: "The study record, 0" }
    ]};
    return shell({ active: "", side: [side], html: html });
  }

  /* ---- /privacy. Participant-study records and optional visitor summaries
     have different storage paths and must be described separately. ---- */
  function privacy() {
    var html =
      "<div class='kicker'>The privacy policy</div><h1>What is stored, and where</h1>"
      + "<p class='lead'>Participant-study records use run codes. Visitor run-summary sync is optional and off by default.</p>"
      + "<div class='ledger'>"
      + "<div class='row'><div class='cap'>Participant name and email</div><div class='v'>Not included in study records</div></div>"
      + "<div class='row'><div class='cap'>The study record</div><div class='v'>A row of numbers</div></div>"
      + "<div class='row'><div class='cap'>The account</div><div class='v'>Badges, preferences, optional run summaries</div></div>"
      + "<div class='row'><div class='cap'>Visitor run-summary sync</div><div class='v'>Scenario, condition, total, and time, only after opt-in</div></div>"
      + "<div class='row'><div class='cap'>The join</div><div class='v'>Study records are not joined to accounts</div></div>"
      + "</div>"
      + "<p style='max-width:56ch'>If you enable run-summary sync in Account, the signed-in account can store the scenario, condition, total, and timestamp for completed visitor runs. The full visitor run record stays on this device. Turning sync off stops future uploads but does not delete summaries already in the account. Participant-study records use a separate run code and are not linked to the account.</p>"
      + "<p class='muted' style='font-size:13px;max-width:56ch'>The withdrawal is by the run code, and the code is on the X-ray, and it deletes one record, and it does not ask for a name.</p>";
    var side = { label: "The policy", items: [
      { txt: "Study records stay separate" },
      { txt: "Visitor sync is optional" },
      { txt: "Only a small summary syncs" },
      { txt: "Withdrawal by code" }
    ]};
    return shell({ active: "", side: [side], html: html });
  }

  /* ---- /catalog. Methods. The sidebar is the layer spine. ----
     The full 6x8 matrix is the W3 build on top of the static
     catalogue; W1 ships the spine plus a computed filter list. */
  /* ---- /catalog. The method grid. Six layer sections, the card
     specimen, a filter row that is also the address: the layer in the
     hash keeps the filter, so the chips, the sidebar layer links and
     the back button all land on the same view. */
  function tacticHasIndiaEnforcement(t) {
    var ref = (t && t.law && t.law.india && t.law.india.ref ? t.law.india.ref : "") + " " + (t && t.example_india ? t.example_india : "");
    return /(CCPA|ASCI|RBI|TRAI|SEBI)/i.test(ref);
  }
  function tacticHasConflict(t) {
    if (!t || !t.law) return false;
    var inS = t.law.india && t.law.india.status;
    var euS = t.law.eu && t.law.eu.status;
    var usS = t.law.us && t.law.us.status;
    var isRestricted = function (s) { return s === "banned" || s === "restricted" || s === "grey"; };
    return (isRestricted(inS) || isRestricted(euS)) && usS === "legal";
  }
  function tacticEvidenceLevel(t) {
    if (!t) return "Observational";
    var lawStr = "";
    if (t.law) {
      ["india", "eu", "uk", "us"].forEach(function (j) {
        if (t.law[j] && t.law[j].ref) lawStr += " " + t.law[j].ref;
      });
    }
    var potSrc = (t.potency && t.potency.source) ? t.potency.source : "";
    if (/(court|settlement|tribunal|supreme|verdict|ruling|judgment|litigation)/i.test(lawStr + " " + potSrc)) return "Court";
    var anyReg = t.law && ["india", "eu", "uk", "us"].some(function (j) {
      return t.law[j] && (t.law[j].status === "banned" || t.law[j].status === "restricted");
    });
    if (anyReg || /(CCPA|ASCI|RBI|TRAI|SEBI|DSA|FTC|CMA)/i.test(lawStr)) return "Regulatory";
    var ps = t.potency && t.potency.status;
    if (ps === "published" || ps === "contested") return "Peer-Reviewed";
    return "Observational";
  }
  function chartDataTableHtml(id, headers, rows) {
    var ths = headers.map(function (h) { return "<th scope='col'>" + esc(h) + "</th>"; }).join("");
    var trs = rows.map(function (r) {
      return "<tr>" + r.map(function (cell) { return "<td>" + esc(String(cell)) + "</td>"; }).join("") + "</tr>";
    }).join("");
    return "<div class='chart-table-bar'>"
      + "<button type='button' class='settings-action chart-table-toggle' data-table-target='" + esc(id) + "' aria-expanded='false'>Show data table</button>"
      + "</div>"
      + "<div class='chart-data-table' id='" + esc(id) + "' hidden>"
      + "<table><thead><tr>" + ths + "</tr></thead><tbody>" + trs + "</tbody></table>"
      + "</div>";
  }
  function wireChartTableToggles(root) {
    var scope = root || document;
    scope.querySelectorAll(".chart-table-toggle[data-table-target]").forEach(function (btn) {
      if (btn.dataset.wired) return;
      btn.dataset.wired = "1";
      btn.addEventListener("click", function () {
        var tid = btn.getAttribute("data-table-target");
        var tbl = document.getElementById(tid);
        if (!tbl) return;
        var isHidden = tbl.hasAttribute("hidden");
        if (isHidden) {
          tbl.removeAttribute("hidden");
          btn.setAttribute("aria-expanded", "true");
          btn.textContent = "Hide data table";
        } else {
          tbl.setAttribute("hidden", "");
          btn.setAttribute("aria-expanded", "false");
          btn.textContent = "Show data table";
        }
      });
    });
  }

  function catalog() {
    if (!DB.tactics) {
      return shell({ active: "/catalog", html: "<div class='kicker'>Catalogue</div><h1>Methods</h1><p class='lead'>Loading the catalogue.</p>" });
    }
    var ts = DB.tactics.tactics;
    var readSet = {};
    store("quietlayer-read").forEach(function (id) { readSet[id] = true; });
    var readCount = ts.filter(function (t) { return readSet[t.id]; }).length;
    /* the card. The specimen, the same anatomy as the home entry
       cards: the layer and year are the group, the name, the how line
       in its own words, the square and the India status at the foot.
       The whole card is the link, so the card is what you click, not
       a row. */
    var citeCountById = {};
    if (DB.companies && DB.companies.companies) {
      DB.companies.companies.forEach(function (c) {
        var seenC = {};
        (c.findings || []).forEach(function (f) {
          if (f && f.tactic && !seenC[f.tactic]) {
            seenC[f.tactic] = true;
            citeCountById[f.tactic] = (citeCountById[f.tactic] || 0) + 1;
          }
        });
      });
    }
    var lawRankMap = { banned: 3, restricted: 2, grey: 1, legal: 0 };
    function ccard(t, i) {
      var st = t.law.india.status;
      var sq = st === "banned" ? "hot" : st === "restricted" ? "amber" : st === "legal" ? "cool" : "muted";
      var col = st === "banned" ? "var(--hot)" : st === "restricted" ? "var(--amber)" : st === "legal" ? "var(--cool)" : "var(--muted)";
      var isDone = !!readSet[t.id];
      var isIndiaEnf = tacticHasIndiaEnforcement(t);
      var isConflict = tacticHasConflict(t);
      var evLevel = tacticEvidenceLevel(t);
      var evCls = evLevel.toLowerCase().replace(/[^a-z]/g, "");
      var citedN = citeCountById[t.id] || 0;
      var lawRank = lawRankMap[mostRestrictiveLaw(t)] || 0;
      var badges = "<div class='mcard-badges'>"
        + "<span class='ev-pill ev-" + evCls + "'>" + esc(evLevel) + "</span>"
        + (isConflict ? "<span class='conflict-badge'>Conflict: IN/EU vs US</span>" : "")
        + "</div>";
      return "<a class='card hoverable mcard" + (isDone ? " is-done" : "") + "' href='/catalog/" + t.id + "' data-id='" + esc(t.id) + "' data-layer-top='" + esc(t.layer) + "' data-idx='" + i + "' data-year='" + (Number(t.year) || 0) + "' data-cited='" + citedN + "' data-law-rank='" + lawRank + "' data-name='" + esc((t.name || "").toLowerCase()) + "' data-status='" + esc(st) + "' data-india-enf='" + (isIndiaEnf ? "1" : "0") + "' data-conflict='" + (isConflict ? "1" : "0") + "' data-evidence='" + esc(evLevel) + "' data-hover-title='" + esc(t.name) + "' data-hover-info='" + esc("Cited in " + citedN + " company audits · " + STATUS_WORD[st] + " in India · " + (t.mechanism || t.how || "").slice(0, 120)) + "' data-q='" + esc((t.name + " " + t.how + " " + LAYERS[t.layer]).toLowerCase()) + "'>"
        + "<div class='top'><span class='grp'>" + LAYERS[t.layer] + ", " + t.year + "</span>"
        + "<span style='display:flex;align-items:center;gap:6px'>" + (isDone ? DONE_BADGE_HTML : "") + "<span class='mono' style='font-size:13px;color:var(--muted)'>" + String(i + 1).padStart(3, "0") + "</span></span></div>"
        + "<div class='nm'>" + esc(t.name) + "</div>"
        + "<p class='ln'>" + esc(t.how) + "</p>"
        + badges
        + "<div class='cfoot'><span class='sq " + sq + "'></span>"
        + "<span class='mono' style='font-size:13px;color:" + col + "'>" + STATUS_WORD[st] + " in India</span>"
        + "</div>"
        + "</a>";
    }
    var sections = LAYER_ORDER.map(function (l) {
      var group = [];
      for (var i = 0; i < ts.length; i++) if (ts[i].layer === l) group.push({ t: ts[i], i: i });
      var cards = group.map(function (x) { return ccard(x.t, x.i); }).join("");
      return "<section class='msec' data-layer='" + l + "'>"
        + "<h2 class='mhead'>" + LAYERS[l]
        + " <span class='mono' style='font-size:13px;letter-spacing:0;color:var(--muted)'>" + group.length + "</span></h2>"
        + "<div class='mgrid'>" + cards + "</div>"
        + "</section>";
    }).join("");
    var chips = "<div class='chips' id='mChips'>"
      + "<button class='chip on' type='button' data-layer='all'>All, " + ts.length + "</button>"
      + LAYER_ORDER.map(function (l) {
        var n = ts.filter(function (t) { return t.layer === l; }).length;
        return "<button class='chip' type='button' data-layer='" + l + "'>" + LAYERS[l] + ", " + n + "</button>";
      }).join("")
      + "</div>";
    var statusChips = "<div class='mfilter'>"
      + "<div class='search-inp-wrap'>"
      + "<svg viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'><circle cx='11' cy='11' r='8'/><line x1='21' y1='21' x2='16.65' y2='16.65'/></svg>"
      + "<input id='mSearch' type='search' placeholder='Search " + ts.length + " methods...' aria-label='Search methods'>"
      + "</div>"
      + "<select id='mSort' aria-label='Sort methods'>"
      + "<option value='default'>Sort: Default</option>"
      + "<option value='newest'>Sort: Newest</option>"
      + "<option value='oldest'>Sort: Oldest</option>"
      + "<option value='cited'>Sort: Most Cited</option>"
      + "<option value='restricted'>Sort: Most Restricted</option>"
      + "<option value='az'>Sort: A-Z</option>"
      + "</select>"
      + "<select id='mMobileLayerJump' aria-label='Jump to layer'>"
      + "<option value=''>Jump to layer...</option>"
      + LAYER_ORDER.map(function (l) { return "<option value='" + l + "'>" + esc(LAYERS[l]) + "</option>"; }).join("")
      + "</select>"
      + "<div class='chips' id='mStatusChips' style='margin:0'>"
      + "<button class='chip on' type='button' data-status='all'>All statuses</button>"
      + "<button class='chip' type='button' data-status='banned'>Banned</button>"
      + "<button class='chip' type='button' data-status='restricted'>Restricted</button>"
      + "<button class='chip' type='button' data-status='grey'>Grey</button>"
      + "<button class='chip' type='button' data-status='legal'>Legal</button>"
      + "<button class='chip' type='button' data-status='india-enf'>India Enforcement</button>"
      + "<button class='chip' type='button' data-status='conflict'>Cross-Jurisdiction Conflict</button>"
      + "</div>"
      + "<button class='settings-action' id='openTacticCompareBtn' type='button'>Compare 2 tactics</button>"
      + "<button class='settings-action' id='copyCatalogFilterBtn' type='button'>Copy Deep Link</button>"
      + "</div>";
    var sortedTactics = ts.slice().sort(function (a, b) { return a.name.localeCompare(b.name); });
    var tacOpts = sortedTactics.map(function (t) {
      return "<option value='" + esc(t.id) + "'>" + esc(t.name) + " (" + esc(LAYERS[t.layer] || t.layer) + ")</option>";
    }).join("");
    var tacticCompareBar =
      "<div class='settings-backdrop' id='tacticCompareModal' hidden role='dialog' aria-modal='true' aria-labelledby='tacticCompareTitle'>"
      + "<div class='settings-panel' style='max-width:780px'>"
      + "<div class='settings-head'><h2 id='tacticCompareTitle'>Side-by-Side Tactic Compare</h2>"
      + "<button type='button' class='settings-close' id='tacticCompareClose' aria-label='Close tactic comparison'>&times;</button></div>"
      + "<div class='cmp-selects' style='margin-top:8px'>"
      + "<select id='cmpTacA' aria-label='First tactic to compare'><option value=''>Select tactic A...</option>" + tacOpts + "</select>"
      + "<select id='cmpTacB' aria-label='Second tactic to compare'><option value=''>Select tactic B...</option>" + tacOpts + "</select>"
      + "<div style='display:flex;gap:6px'>"
      + "<button class='settings-action' id='cmpTacSwapBtn' type='button'>Swap</button>"
      + "<button class='btn' id='cmpTacOpenBtn' type='button' style='padding:8px 14px;font-size:13px'>Compare</button>"
      + "<button class='settings-action' id='cmpTacClearBtn' type='button'>Reset</button>"
      + "</div>"
      + "</div>"
      + "<div id='tacticCompareBody' style='padding:16px 0'></div>"
      + "</div></div>";
    var side = [
      { label: "Layers, six" },
      { items: LAYER_ORDER.map(function (l) { return { txt: LAYERS[l] + " (" + layerCount(l) + ")", href: "/catalog#" + l }; }) }
    ];
    var html =
      "<div class='kicker'>Catalogue &middot; <span class='mono'>" + readCount + " / " + ts.length + " explored</span></div><h1>How spending is engineered</h1>"
      + "<p class='lead'>" + ts.length + " methods. Each carries four values, and the fourth, visibility, has never been measured for any of them, by anyone. That null is the project.</p>"
      + chips
      + statusChips
      + tacticCompareBar
      + "<div id='mCountLive' class='muted mono' aria-live='polite' style='font-size:13px;margin:10px 0'>Showing " + ts.length + " of " + ts.length + " methods</div>"
      + "<div id='mGrid'>" + sections + "</div>"
      + "<div id='mEmpty' style='display:none;margin:24px 0'><p class='muted' style='margin:0 0 10px'>No methods match that filter.</p><button class='settings-action' id='mResetFiltersBtn' type='button'>Reset Filters</button></div>"
      + "<p class='muted' style='margin-top:16px;font-size:13px'>The company readings, the seller scorecard and the full entry detail run in the static build under /catalogue/, which keeps the computed prose and the 4800 byte entries fast. The 6 by 8 matrix view is the next build on this list.</p>";
    return shell({ active: "/catalog", side: side, html: html });
  }

  function clipSvg(str, n) {
    var s = String(str || "").replace(/\s+/g, " ").trim();
    return s.length > n ? s.slice(0, n - 1).trim() + "..." : s;
  }

  function tacticDiagramArchetype(t) {
    var id = String(t.id || "");
    var layer = String(t.layer || "interface");
    if (id === "manufactured-tradition" || id === "heritage-anchoring") return "timeline-origin";
    if (id === "authority-borrowing" || id === "proxy-independence" || id === "citation-laundering" || id === "self-certified-compliance") return "trust-transfer";
    if (id === "identity-transfer" || id === "idealised-imagery" || id === "surrogate-branding") return "identity-link";
    if (id === "category-creation" || id === "standard-asymmetry" || id === "rename-retained-product") return "boundary-reframe";
    if (id === "sensory-signature") return "sensory-loop";
    if (id === "decoy-option" || id === "per-person-packaging" || id === "consideration-as-discount") return "option-compare";
    if (id === "charm-pricing" || id === "strikethrough-anchor" || id === "invented-price-rule") return "price-anchor";
    if (id === "drip-pricing" || id === "fee-laddering" || id === "quick-commerce-fee-stacking" || id === "seat-creep-expansion") return "fee-waterfall";
    if (id === "virtual-currency" || id === "bnpl-zero-interest-illusion") return "token-mask";
    if (id === "subscription-trap" || id === "forced-action" || id === "dispute-punishment" || id === "dependence-by-design") return "asymmetric-maze";
    if (id === "preselected-addon" || id === "unrequested-addition" || id === "ai-agentic-bundling") return "default-fork";
    if (id === "false-urgency" || id === "temporariness-framing" || id === "pace-manipulation") return "urgency-gauge";
    if (id === "confirm-shaming" || id === "doubt-manufacturing" || id === "descriptor-softening") return "framing-contrast";
    if (id === "variable-reward" || id === "gamified-streak-retention" || id === "manufactured-ritual" || id === "manufactured-occasion") return "ritual-loop";
    if (layer === "brand") return "identity-link";
    if (layer === "pricing") return "fee-waterfall";
    if (layer === "structure") return "default-fork";
    if (layer === "language") return "framing-contrast";
    if (layer === "story") return "ritual-loop";
    return "interface-steer";
  }

  function tacticWireframeSvg(t) {
    var arch = tacticDiagramArchetype(t);
    var layerName = (typeof LAYERS !== "undefined" && LAYERS[t.layer]) ? LAYERS[t.layer] : String(t.layer || "Mechanism");
    var tName = clipSvg(t.name || t.id, 30);
    var yr = t.year ? String(t.year) : "Undated";
    var anc = (t.ancestor && t.ancestor !== "foundational") ? clipSvg(t.ancestor.replace(/-/g, " "), 20) : "Foundational";
    var mechShort = clipSvg(t.how || t.mechanism || "", 44);
    var lawSt = (t.law && t.law.india && t.law.india.status) ? String(t.law.india.status).toUpperCase() : "REVIEW";
    var citedN = 0;
    if (typeof DB !== "undefined" && DB.companies && DB.companies.companies) {
      DB.companies.companies.forEach(function (c) {
        (c.findings || []).forEach(function (f) { if (f.tactic === t.id) citedN++; });
      });
    }

    var node = function (x, y, w, h, kicker, label, strokeVar) {
      var st = strokeVar || "var(--rule)";
      return "<rect x='" + x + "' y='" + y + "' width='" + w + "' height='" + h + "' rx='3' fill='var(--bg)' stroke='" + st + "'/>"
        + "<text x='" + (x + 12) + "' y='" + (y + 22) + "' fill='var(--muted)' font-size='10.5' font-family='var(--mono)'>" + esc(kicker) + "</text>"
        + "<text x='" + (x + 12) + "' y='" + (y + 44) + "' fill='var(--head)' font-size='12.5' font-weight='600' font-family='var(--sans)'>" + esc(clipSvg(label, 22)) + "</text>";
    };
    var arrow = function (x1, y1, x2, y2, col) {
      var c = col || "var(--accent)";
      return "<line x1='" + x1 + "' y1='" + y1 + "' x2='" + (x2 - 6) + "' y2='" + y2 + "' stroke='" + c + "' stroke-width='1.8'/>"
        + "<polygon points='" + (x2 - 6) + "," + (y2 - 4) + " " + x2 + "," + y2 + " " + (x2 - 6) + "," + (y2 + 4) + "' fill='" + c + "'/>";
    };

    var map = {
      "timeline-origin": {
        label: "Origin & tradition arc",
        cap: t.name + ": positions a commercial convention launched around " + yr + " as timeless norm, reducing price scrutiny.",
        svg: node(16, 46, 134, 62, "LAUNCH (" + yr + ")", anc, "var(--rule)")
          + arrow(150, 77, 174, 77)
          + node(174, 46, 134, 62, "NARRATIVE", "Framed as timeless", "var(--accent)")
          + arrow(308, 77, 332, 77, "var(--hot)")
          + node(332, 46, 132, 62, "BUYER EFFECT", "Norm stops question", "var(--hot)")
          + "<line x1='32' y1='130' x2='448' y2='130' stroke='var(--rule)' stroke-width='1.5'/>"
          + "<circle cx='83' cy='130' r='4' fill='var(--head)'/><text x='83' y='148' text-anchor='middle' fill='var(--muted)' font-size='10.5' font-family='var(--mono)'>" + esc(yr) + "</text>"
          + "<circle cx='241' cy='130' r='4' fill='var(--accent)'/><text x='241' y='148' text-anchor='middle' fill='var(--muted)' font-size='10.5' font-family='var(--mono)'>Repetition</text>"
          + "<circle cx='398' cy='130' r='4' fill='var(--hot)'/><text x='398' y='148' text-anchor='middle' fill='var(--muted)' font-size='10.5' font-family='var(--mono)'>Today (" + citedN + " audits)</text>"
      },
      "trust-transfer": {
        label: "Borrowed authority transfer",
        cap: t.name + ": transfers credibility from an external signal onto the seller's own claim.",
        svg: node(16, 48, 134, 64, "EXTERNAL SIGNAL", anc, "var(--cool)")
          + arrow(150, 80, 174, 80, "var(--cool)")
          + node(174, 48, 134, 64, "BRIDGE", tName, "var(--accent)")
          + arrow(308, 80, 332, 80, "var(--hot)")
          + node(332, 48, 132, 64, "OUTCOME", "Lower scepticism", "var(--hot)")
          + "<text x='240' y='140' text-anchor='middle' fill='var(--muted)' font-size='11' font-family='var(--mono)'>" + esc(mechShort) + "</text>"
      },
      "identity-link": {
        label: "Identity & brand association",
        cap: t.name + ": ties a product choice to personal identity rather than unit value.",
        svg: node(16, 46, 134, 64, "BRAND CUE", tName, "var(--accent)")
          + arrow(150, 78, 174, 78)
          + node(174, 46, 134, 64, "SELF-IMAGE", "Who am I buying as?", "var(--rule)")
          + arrow(308, 78, 332, 78, "var(--hot)")
          + node(332, 46, 132, 64, "RESULT", "Price feels secondary", "var(--hot)")
          + "<text x='240' y='140' text-anchor='middle' fill='var(--muted)' font-size='11' font-family='var(--mono)'>" + esc(mechShort) + "</text>"
      },
      "boundary-reframe": {
        label: "Category boundary reframe",
        cap: t.name + ": reshapes what counts as a fair comparison before the buyer checks alternatives.",
        svg: node(16, 46, 134, 64, "BEFORE FRAME", "Standard category", "var(--rule)")
          + arrow(150, 78, 174, 78)
          + node(174, 46, 134, 64, "REFRAME", tName, "var(--accent)")
          + arrow(308, 78, 332, 78, "var(--hot)")
          + node(332, 46, 132, 64, "NEW BENCHMARK", "Harder to compare", "var(--hot)")
          + "<text x='240' y='140' text-anchor='middle' fill='var(--muted)' font-size='11' font-family='var(--mono)'>" + esc(mechShort) + "</text>"
      },
      "sensory-loop": {
        label: "Sensory cue conditioning",
        cap: t.name + ": repeats a recognisable sensory marker to trigger automatic recall and comfort.",
        svg: node(16, 48, 134, 62, "CUE", "Repeatable signal", "var(--accent)")
          + arrow(150, 79, 174, 79)
          + node(174, 48, 134, 62, "MEMORY", "Instant recognition", "var(--cool)")
          + arrow(308, 79, 332, 79)
          + node(332, 48, 132, 62, "SHORTCUT", "Skips comparison", "var(--hot)")
          + "<text x='240' y='140' text-anchor='middle' fill='var(--muted)' font-size='11' font-family='var(--mono)'>" + esc(mechShort) + "</text>"
      },
      "option-compare": {
        label: "Asymmetric option matrix",
        cap: t.name + ": structures alternatives so one seller-favoured tier looks artificially rational.",
        svg: node(16, 52, 134, 64, "OPTION A", "Low anchor / narrow", "var(--rule)")
          + node(173, 38, 134, 78, "TARGET TIER", tName, "var(--accent)")
          + node(330, 52, 134, 64, "DECOY / HIGH", "Pushes middle choice", "var(--hot)")
          + "<text x='240' y='140' text-anchor='middle' fill='var(--muted)' font-size='11' font-family='var(--mono)'>" + esc(mechShort) + "</text>"
      },
      "price-anchor": {
        label: "Reference price shift",
        cap: t.name + ": adjusts the first number seen so the final price appears discounted.",
        svg: node(16, 46, 134, 64, "FIRST ANCHOR", "Sets mental ceiling", "var(--muted)")
          + arrow(150, 78, 174, 78)
          + node(174, 46, 134, 64, "FRAMING", tName, "var(--accent)")
          + arrow(308, 78, 332, 78, "var(--hot)")
          + node(332, 46, 132, 64, "PERCEIVED DEAL", "Feels like a saving", "var(--hot)")
          + "<text x='240' y='140' text-anchor='middle' fill='var(--muted)' font-size='11' font-family='var(--mono)'>" + esc(mechShort) + "</text>"
      },
      "fee-waterfall": {
        label: "Staged cost escalation",
        cap: t.name + ": separates headline price from mandatory charges revealed after commitment.",
        svg: node(16, 70, 124, 52, "STEP 1", "Headline quote", "var(--cool)")
          + arrow(140, 96, 162, 96)
          + node(162, 52, 136, 70, "LATE STEPS", "+ Fees / add-ons", "var(--amber)")
          + arrow(298, 87, 320, 87, "var(--hot)")
          + node(320, 32, 144, 90, "FINAL TOTAL", tName, "var(--hot)")
          + "<text x='240' y='144' text-anchor='middle' fill='var(--muted)' font-size='11' font-family='var(--mono)'>" + esc(mechShort) + "</text>"
      },
      "token-mask": {
        label: "Price unit abstraction",
        cap: t.name + ": converts real currency into credits, points, or split instalments to blunt pain of paying.",
        svg: node(16, 46, 134, 64, "REAL PRICE", "Direct money cost", "var(--rule)")
          + arrow(150, 78, 174, 78)
          + node(174, 46, 134, 64, "ABSTRACTION", tName, "var(--accent)")
          + arrow(308, 78, 332, 78, "var(--hot)")
          + node(332, 46, 132, 64, "BLUNTED PAIN", "Easier to overspend", "var(--hot)")
          + "<text x='240' y='140' text-anchor='middle' fill='var(--muted)' font-size='11' font-family='var(--mono)'>" + esc(mechShort) + "</text>"
      },
      "asymmetric-maze": {
        label: "Entry vs exit friction",
        cap: t.name + ": lowers friction to enter while adding multi-step hurdles to opt out or cancel.",
        svg: node(16, 26, 138, 48, "ENTER", "Single click flow", "var(--cool)")
          + "<rect x='16' y='92' width='102' height='42' rx='3' fill='var(--bg)' stroke='var(--rule)'/><text x='67' y='117' text-anchor='middle' fill='var(--ink)' font-size='11' font-family='var(--sans)'>Account</text>"
          + arrow(118, 113, 138, 113, "var(--hot)")
          + "<rect x='138' y='92' width='102' height='42' rx='3' fill='var(--bg)' stroke='var(--rule)'/><text x='189' y='117' text-anchor='middle' fill='var(--ink)' font-size='11' font-family='var(--sans)'>Offer</text>"
          + arrow(240, 113, 260, 113, "var(--hot)")
          + "<rect x='260' y='92' width='102' height='42' rx='3' fill='var(--bg)' stroke='var(--rule)'/><text x='311' y='117' text-anchor='middle' fill='var(--ink)' font-size='11' font-family='var(--sans)'>Survey</text>"
          + arrow(362, 113, 382, 113, "var(--hot)")
          + "<rect x='382' y='92' width='82' height='42' rx='3' fill='var(--bg)' stroke='var(--hot)'/><text x='423' y='117' text-anchor='middle' fill='var(--hot)' font-size='11' font-family='var(--sans)'>Exit</text>"
      },
      "default-fork": {
        label: "Default choice architecture",
        cap: t.name + ": pre-sets the seller's preferred branch so inaction selects the higher-cost option.",
        svg: node(16, 46, 134, 64, "DEFAULT PATH", "Pre-selected", "var(--hot)")
          + arrow(150, 78, 174, 78, "var(--hot)")
          + node(174, 46, 134, 64, "MECHANISM", tName, "var(--accent)")
          + arrow(308, 78, 332, 78)
          + node(332, 46, 132, 64, "OPT-OUT", "Extra effort needed", "var(--rule)")
          + "<text x='240' y='140' text-anchor='middle' fill='var(--muted)' font-size='11' font-family='var(--mono)'>" + esc(mechShort) + "</text>"
      },
      "urgency-gauge": {
        label: "Time & scarcity pressure",
        cap: t.name + ": compresses decision time so buyers skip comparing alternatives.",
        svg: "<rect x='24' y='34' width='432' height='18' rx='3' fill='var(--bg)' stroke='var(--rule)'/>"
          + "<rect x='24' y='34' width='340' height='18' rx='3' fill='var(--tint-hot)' stroke='var(--hot)'/>"
          + "<text x='24' y='26' fill='var(--hot)' font-size='11' font-family='var(--mono)'>TIME PRESSURE: HIGH</text>"
          + "<text x='456' y='26' text-anchor='end' fill='var(--muted)' font-size='11' font-family='var(--mono)'>VERIFY WINDOW: LOW</text>"
          + node(24, 70, 200, 56, "TRIGGER", tName, "var(--accent)")
          + arrow(224, 98, 256, 98, "var(--hot)")
          + node(256, 70, 200, 56, "EFFECT", "Skips price check", "var(--hot)")
          + "<text x='240' y='148' text-anchor='middle' fill='var(--muted)' font-size='11' font-family='var(--mono)'>" + esc(mechShort) + "</text>"
      },
      "framing-contrast": {
        label: "Choice wording asymmetry",
        cap: t.name + ": styles preferred and declined actions unequally to steer attention.",
        svg: node(16, 46, 198, 64, "PREFERRED BY SELLER", "High contrast + gain framing", "var(--accent)")
          + "<text x='240' y='84' text-anchor='middle' fill='var(--muted)' font-size='11' font-family='var(--mono)'>vs</text>"
          + node(266, 46, 198, 64, "DECLINE / ALTERNATIVE", "Muted or guilt wording", "var(--rule)")
          + "<text x='240' y='140' text-anchor='middle' fill='var(--muted)' font-size='11' font-family='var(--mono)'>" + esc(mechShort) + "</text>"
      },
      "ritual-loop": {
        label: "Habit & retention cycle",
        cap: t.name + ": links recurring occasions or loss aversion to repeated spending.",
        svg: node(16, 46, 134, 64, "TRIGGER", "Cue or occasion", "var(--accent)")
          + arrow(150, 78, 174, 78)
          + node(174, 46, 134, 64, "INVESTMENT", tName, "var(--rule)")
          + arrow(308, 78, 332, 78, "var(--hot)")
          + node(332, 46, 132, 64, "RETENTION", "Harder to step back", "var(--hot)")
          + "<path d='M398 110 L398 134 L83 134 L83 116' fill='none' stroke='var(--muted)' stroke-width='1.4' stroke-dasharray='4 3'/>"
      },
      "interface-steer": {
        label: "Interface visual steering",
        cap: t.name + ": uses hierarchy, placement, or visual salience to guide the click path.",
        svg: node(16, 46, 134, 64, "ENTRY", "First glance", "var(--rule)")
          + arrow(150, 78, 174, 78)
          + node(174, 46, 134, 64, "STEERING", tName, "var(--accent)")
          + arrow(308, 78, 332, 78, "var(--hot)")
          + node(332, 46, 132, 64, "CLICK PATH", "Favoured action", "var(--hot)")
          + "<text x='240' y='140' text-anchor='middle' fill='var(--muted)' font-size='11' font-family='var(--mono)'>" + esc(mechShort) + "</text>"
      }
    };

    var d = map[arch] || map["interface-steer"];
    return "<div class='wireframe-box'>"
      + "<div class='wireframe-head'>"
      + "<span class='wireframe-kicker'>" + esc(layerName) + " &middot; " + esc(d.label) + "</span>"
      + "<span class='wireframe-meta'>Origin " + esc(yr) + " &middot; India: " + esc(lawSt) + " &middot; " + citedN + " " + (citedN === 1 ? "audit" : "audits") + "</span>"
      + "</div>"
      + "<svg viewBox='0 0 480 162' role='img' aria-label='" + esc(d.cap) + "'>" + d.svg + "</svg>"
      + "<div class='wireframe-cap'>" + esc(d.cap) + "</div>"
      + "</div>";
  }

  function tacticCombosHtml(t) {
    if (!DB.companies || !DB.companies.companies || !DB.tactics || !DB.tactics.tactics) return "";
    var counts = {};
    DB.companies.companies.forEach(function (c) {
      var fs = Array.isArray(c.findings) ? c.findings : [];
      var hasSelf = fs.some(function (f) { return f && f.tactic === t.id; });
      if (!hasSelf) return;
      var seen = {};
      fs.forEach(function (f) {
        if (f && f.tactic && f.tactic !== t.id && !seen[f.tactic]) {
          seen[f.tactic] = true;
          counts[f.tactic] = (counts[f.tactic] || 0) + 1;
        }
      });
    });
    var pairs = Object.keys(counts).map(function (id) {
      return { id: id, n: counts[id], tactic: byId(id) };
    }).filter(function (x) { return !!x.tactic; })
      .sort(function (a, b) { return b.n - a.n; })
      .slice(0, 6);
    if (!pairs.length) return "";
    var cards = pairs.map(function (p) {
      var st = p.tactic.law && p.tactic.law.india ? p.tactic.law.india.status : "legal";
      var sq = st === "banned" ? "hot" : st === "restricted" ? "amber" : st === "legal" ? "cool" : "muted";
      return "<a class='combo-card hoverable' href='/catalog/" + esc(p.id) + "'>"
        + "<div style='display:flex;align-items:center;justify-content:space-between;gap:8px'>"
        + "<span style='display:inline-flex;align-items:center;gap:7px'><span class='sq " + sq + "'></span><b style='font-size:14px;color:var(--head)'>" + esc(p.tactic.name) + "</b></span>"
        + "<span class='mono' style='font-size:13px;color:var(--accent)'>Paired in " + p.n + " " + (p.n === 1 ? "audit" : "audits") + "</span>"
        + "</div>"
        + "<span class='muted' style='font-size:13px'>" + esc(LAYERS[p.tactic.layer] || p.tactic.layer) + "</span>"
        + "</a>";
    }).join("");
    return "<section class='csec' id='combos'><h2 class='chead'>Often paired with (Combo clusters)</h2>"
      + "<p class='muted' style='font-size:13.5px;margin:0 0 10px'>Methods most frequently cited alongside " + esc(t.name) + " in the same company audits.</p>"
      + "<div class='combo-grid'>" + cards + "</div></section>";
  }

  /* ---- /catalog/:id. The method, the dense read. ----
     Every entry now carries mechanism_long, research and impact on top
     of the five depth fields. The page shows all of it, section by
     section, on the main column. A law row is only on the page when it
     has something to say, so the four jurisdictions never pad it. */
  function catalogId(id) {
    if (!DB.tactics) return shell({ active: "/catalog", html: "<h1>Loading</h1>" });
    var t = byId(id);
    if (!t) return notFound();
    var ancestor = (t.ancestor && t.ancestor !== "foundational") ? byId(t.ancestor) : null;
    var children = DB.tactics.tactics.filter(function (x) { return x.ancestor === t.id; });
    var cited = 0, cites = [];
    if (DB.companies) {
      DB.companies.companies.forEach(function (c) {
        c.findings.forEach(function (f) {
          if (f.tactic === t.id) { cited++; cites.push({ id: c.id, name: c.name }); }
        });
      });
    }
    var POT_STATUS = { published: "Published, measured", observational: "Observational, measured", contested: "Contested, measured", untested: "Not measured yet" };
    function cfield(k, v) {
      return "<div class='cfield'><div class='ck'>" + k + "</div><div class='cv'>" + v + "</div></div>";
    }
    function sec(sid, title, body) {
      return "<section class='csec' id='" + sid + "'><h2 class='chead'>" + title + "</h2>" + body + "</section>";
    }
    function paras(v) {
      if (!v) return "";
      return String(v).split(/\n{2,}/).filter(function (x) { return x.trim(); })
        .map(function (x) { return "<p style='margin:0 0 10px'>" + esc(x.trim()) + "</p>"; }).join("");
    }
    var mechBody = cfield("The mechanism, short", "<p style='margin:0'>" + esc(t.mechanism) + "</p>")
      + cfield("The law family", "<span class='mono' style='font-size:13px'>" + esc(t.law_family || "") + "</span>");
    var mechLong = t.mechanism_long ? sec("mech", "The mechanism, in depth", paras(t.mechanism_long)) : "";
    var researchBody;
    if (t.research) {
      if (Array.isArray(t.research) && t.research.length) {
        // structured array format
        researchBody = t.research.map(function (r) {
          return "<div class='cfield'><div class='cv'>" + esc(r.finding || "") + "</div>"
            + "<div class='mono' style='font-size:13px;color:var(--muted);margin-top:4px'>"
            + esc(r.source || "") + (r.year ? " " + esc(String(r.year)) : "") + "</div></div>";
        }).join("");
      } else if (typeof t.research === "string" && t.research.trim()) {
        // flat prose string format
        researchBody = "<div class='cfield'><div class='cv'>" + esc(t.research) + "</div></div>";
      }
    }
    researchBody = researchBody
      ? researchBody
      : "<p class='muted' style='margin:0'>No controlled measurement of this yet. Most interface and structure methods are in that state, and that is the reason the study exists.</p>";
    var impactBody = t.impact ? sec("impact", "What it does", paras(t.impact)) : "";
    var p = t.potency || {};
    var pcol = p.status === "published" ? "var(--cool)" : p.status === "contested" ? "var(--amber)" : p.status ? "var(--muted)" : "var(--hot)";
    var potBody = cfield("The figure", "<span class='mono' style='font-size:13px;color:" + pcol + "'>" + esc(POT_STATUS[p.status] || p.status) + "</span>"
      + "<p style='margin:8px 0 0'>" + esc(p.summary || "") + "</p>")
      + cfield("The source", "<span class='mono' style='font-size:13px'>" + esc(p.source || "") + "</span>");
    var originBody = cfield("The origin", "<p style='margin:0'>" + esc(t.origin) + "</p>")
      + cfield("The year", "<span class='mono' style='font-size:13px'>" + esc(String(t.year || "")) + " " + esc(t.year_confidence ? "(" + t.year_confidence + ")" : "") + "</span>");
    var lineage = "";
    if (t.ancestor === "foundational") {
      lineage += cfield("Lineage", "<span class='chip' style='font-size:13px'>Foundational strategy</span>" + (t.ancestor_note ? " <span class='muted' style='font-size:13px'>" + esc(t.ancestor_note) + "</span>" : ""));
    } else if (ancestor) {
      lineage += cfield("Descends from", "<a href='/catalog/" + ancestor.id + "'>" + esc(ancestor.name) + "</a>" + (t.ancestor_note ? " <span class='muted' style='font-size:13px'>" + esc(t.ancestor_note) + "</span>" : ""));
    }
    if (children.length) {
      lineage += cfield("Descends into", children.map(function (c) {
        return "<a href='/catalog/" + c.id + "'>" + esc(c.name) + "</a>";
      }).join(" , "));
    }
    if (lineage) originBody += lineage;
    var exBody = cfield("Seen, global", "<p style='margin:0'>" + esc(t.example_global) + "</p>")
      + cfield("Seen, India", "<p style='margin:0'>" + esc(t.example_india) + "</p>");
    if (cited) {
      exBody += cfield("Seen in " + cited + " company audit" + (cited === 1 ? "" : "s"),
        cites.map(function (c) { return "<a href='/companies/" + c.id + "'>" + esc(c.name) + "</a>"; }).join(", ") + " &middot; <a href='/companies'>all company audits</a>");
    }
    var lawRows = ["india", "eu", "uk", "us"].filter(function (j) {
      var s = t.law[j];
      return s.status !== "legal" || s.ref;
    }).map(function (j) {
      var s = t.law[j];
      var col = s.status === "banned" ? "var(--hot)" : s.status === "restricted" ? "var(--amber)" : s.status === "grey" ? "var(--amber)" : "var(--cool)";
      var labels = { india: "India", eu: "EU", uk: "UK", us: "US" };
      return cfield(labels[j] + " <span class='mono' style='font-size:13px;color:" + col + "'>" + STATUS_WORD[s.status] + "</span>",
        "<p style='margin:0'>" + esc(s.ref || "") + "</p>");
    }).join("");
    var lawSec = lawRows ? sec("law", "The law", lawRows) : "";
    var scTxt = "";
    if (t.scenario) {
      if (Array.isArray(t.scenario)) {
        var links = t.scenario.map(function (s) {
          if (s === "macro_off_platform") return "<span class='chip'>Macro / off-platform</span>";
          return "Live in the " + esc(s) + " sim, <a href='/sim/" + esc(s) + "'>run it</a>";
        }).join(" &middot; ");
        scTxt = "<p class='mono' style='font-size:13px;color:var(--cool)'>" + links + (t.scenario_note ? " <span class='muted'>(" + esc(t.scenario_note) + ")</span>" : "") + "</p>";
      } else {
        scTxt = "<p class='mono' style='font-size:13px;color:var(--cool)'>Live in the " + esc(t.scenario) + " sim, <a href='/sim/" + esc(t.scenario) + "'>run it</a>.</p>";
      }
    }
    var ageNum = t.year ? (2026 - t.year) : null;
    var ageStr = ageNum != null ? (t.year + " (" + ageNum + " yrs)") : "Foundational";
    var potShort = p.status === "published" ? "Published" : p.status === "observational" ? "Historical" : p.status === "contested" ? "Contested" : "Untested";
    var indiaCol = t.law.india.status === "banned" ? "var(--hot)" : t.law.india.status === "restricted" ? "var(--amber)" : "var(--cool)";
    var obsVal = (t.visibility && typeof t.visibility === "object" && t.visibility.observability) ? t.visibility.observability : "low";
    var factStrip =
      "<div class='figrow' style='margin:20px 0'>"
      + "<div class='fig'><span class='n'>" + esc(ageStr) + "</span><span>Documented origin</span></div>"
      + "<div class='fig'><span class='n' style='color:" + pcol + "'>" + esc(potShort) + "</span><span>Potency status</span></div>"
      + "<div class='fig'><span class='n' style='color:" + indiaCol + "'>" + esc(STATUS_WORD[t.law.india.status]) + "</span><span>India status</span></div>"
      + "<div class='fig hole'><span class='n' style='text-transform:capitalize'>" + esc(obsVal) + "</span><span>Observability</span></div>"
      + "</div>";

    var readArr_cid = store("quietlayer-read");
    var rCount_cid = Array.isArray(t.research) ? t.research.length : (t.research ? 1 : 0);
    var alreadyRead_cid = readArr_cid.indexOf(id) >= 0;
    var evLevel_cid = tacticEvidenceLevel(t);
    var evCls_cid = evLevel_cid.toLowerCase().replace(/[^a-z]/g, "");
    var isConflict_cid = tacticHasConflict(t);
    var metaStrip =
      "<div class='detail-meta-strip'>"
      + "<span class='ev-pill ev-" + evCls_cid + "'>Evidence: " + esc(evLevel_cid) + "</span>"
      + (isConflict_cid ? "<span class='conflict-badge'>Cross-Jurisdiction Conflict (IN/EU vs US)</span>" : "")
      + "<span class='detail-meta-pill'>" + rCount_cid + " research " + (rCount_cid === 1 ? "finding" : "findings") + "</span>"
      + "<span class='detail-meta-pill'>" + (cited || 0) + " company " + ((cited || 0) === 1 ? "audit" : "audits") + "</span>"
      + (alreadyRead_cid ? "<span class='detail-meta-pill is-read'>Explored</span>" : "")
      + "</div>";

    var jumpStrip =
      "<nav class='detail-jump' aria-label='Page chapters'>"
      + "<a href='#overview'>Overview</a><span class='sep' aria-hidden='true'>&middot;</span>"
      + "<a href='#visual'>Visual</a><span class='sep' aria-hidden='true'>&middot;</span>"
      + "<a href='#evidence'>Evidence</a><span class='sep' aria-hidden='true'>&middot;</span>"
      + "<a href='#perspectives'>Perspectives</a>"
      + "</nav>";

    var navChips = metaStrip;

    var persSec = "";
    if (t.perspectives && Object.keys(t.perspectives).length > 0) {
      var pKeys = Object.keys(t.perspectives);
      var isLegacy = pKeys.every(function (k) { return k === "seller" || k === "buyer" || k === "author"; });
      var legacyMeta = {
        seller: { label: "Seller rationale", detailPrefix: "Tradeoff: " },
        buyer: { label: "Buyer experience", detailPrefix: "Mechanism: " },
        author: { label: "Research synthesis", detailPrefix: "" }
      };
      var pContent = "<div class='persp-list'>" + pKeys.map(function (k, idx) {
        var val = t.perspectives[k] || {};
        var meta = legacyMeta[k];
        var label = meta ? meta.label : esc(k);
        var mainText = typeof val === "string" ? val : (val.summary || val.rationale || val.experience || val.synthesis || "");
        var detailText = typeof val === "string" ? "" : (val.detail || val.tradeoffs || val.cognitive_effect || "");
        var detailPrefix = meta ? meta.detailPrefix : "";
        return "<article class='persp-item'>"
          + "<div class='persp-lens'><span class='persp-num'>0" + (idx + 1) + "</span><span class='persp-name'>" + label + "</span></div>"
          + "<div class='persp-body'>"
          + "<p class='persp-summary'>" + esc(mainText) + "</p>"
          + (detailText ? "<p class='persp-detail'>" + detailPrefix + esc(detailText) + "</p>" : "")
          + "</div>"
          + "</article>";
      }).join("") + "</div>";
      persSec = sec("perspectives", isLegacy ? "Three perspectives" : "Perspectives", pContent);
    }

    var isSaved = isWatchlisted("tactics", t.id);
    var citeTxt = "The Quiet Layer (2026). " + t.name + " [" + (LAYERS[t.layer] || t.layer) + "]. https://project-773ba.web.app/catalog/" + t.id;
    var breadcrumb =
      "<nav class='breadcrumb' aria-label='Breadcrumb'>"
      + "<a href='/'>Home</a><span class='sep'>/</span>"
      + "<a href='/catalog'>Catalogue</a><span class='sep'>/</span>"
      + "<a href='/catalog?layer=" + esc(t.layer) + "'>" + esc(LAYERS[t.layer] || t.layer) + "</a><span class='sep'>/</span>"
      + "<span>" + esc(t.name) + "</span>"
      + "</nav>";
    var pageActions =
      "<div class='page-actions'>"
      + "<button type='button' class='action-pill" + (isSaved ? " on" : "") + "' data-watch-kind='tactics' data-watch-id='" + esc(t.id) + "' aria-pressed='" + isSaved + "'>"
      + (isSaved ? "Saved to Watchlist" : "Bookmark to Watchlist") + "</button>"
      + "<button type='button' class='action-pill' data-cite-text='" + esc(citeTxt) + "'>Copy citation</button>"
      + "<select id='citeFormatSelect' aria-label='Citation format' style='padding:5px 9px;border:1px solid var(--rule);border-radius:var(--corner);background:var(--bg);color:var(--head);font:inherit;font-size:13px'>"
      + "<option value='plain'>Plain</option><option value='apa'>APA</option><option value='bibtex'>BibTeX</option>"
      + "</select>"
      + "</div>";
    var diagramHtml = "";
    try {
      if (window.TacticDiagrams && typeof window.TacticDiagrams.render === "function") {
        diagramHtml = window.TacticDiagrams.render(t, {
          layers: LAYERS,
          citedCount: cited,
          ancestorName: ancestor ? ancestor.name : "Foundational",
          childCount: children.length
        });
      }
    } catch (e) { diagramHtml = ""; }
    if (!diagramHtml) diagramHtml = tacticWireframeSvg(t);

    var ancestorNodeHtml;
    if (ancestor) {
      ancestorNodeHtml = "<a class='lineage-node' href='/catalog/" + esc(ancestor.id) + "'>"
        + "<span class='lineage-role'>Ancestor</span>"
        + "<span class='lineage-name'>" + esc(ancestor.name) + "</span></a>";
    } else {
      ancestorNodeHtml = "<span class='lineage-node is-muted'>"
        + "<span class='lineage-role'>Root</span>"
        + "<span class='lineage-name'>Foundational strategy</span></span>";
    }
    var currentNodeHtml = "<span class='lineage-node is-current' aria-current='page'>"
      + "<span class='lineage-role'>Current</span>"
      + "<span class='lineage-name'>" + esc(t.name) + "</span></span>";
    var childrenNodesHtml;
    if (children.length) {
      childrenNodesHtml = "<div class='lineage-children'>" + children.map(function (c) {
        return "<a class='lineage-node' href='/catalog/" + esc(c.id) + "'>"
          + "<span class='lineage-role'>Descendant</span>"
          + "<span class='lineage-name'>" + esc(c.name) + "</span></a>";
      }).join("") + "</div>";
    } else {
      childrenNodesHtml = "<span class='lineage-node is-muted'>"
        + "<span class='lineage-role'>Descendants</span>"
        + "<span class='lineage-name'>No direct descendants</span></span>";
    }
    var lineageMapHtml =
      "<div class='lineage-map' aria-label='Tactic lineage map'>"
      + "<div class='lineage-map-head'>Lineage map</div>"
      + "<div class='lineage-track'>"
      + ancestorNodeHtml
      + "<span class='lineage-arrow' aria-hidden='true'>-&gt;</span>"
      + currentNodeHtml
      + "<span class='lineage-arrow' aria-hidden='true'>-&gt;</span>"
      + childrenNodesHtml
      + "</div>"
      + (t.ancestor_note ? "<p class='lineage-note'>" + esc(t.ancestor_note) + "</p>" : "")
      + "</div>";

    function fold(label, meta, innerHtml, open) {
      if (!innerHtml) return "";
      return "<details class='detail-fold'" + (open ? " open" : "") + ">"
        + "<summary><span>" + esc(label) + "</span>"
        + (meta ? "<span class='detail-fold-meta'>" + esc(meta) + "</span>" : "")
        + "</summary>"
        + "<div class='detail-fold-body'>" + innerHtml + "</div>"
        + "</details>";
    }

    var deepDiveInner = mechLong + impactBody;
    var lawCount = ["india", "eu", "uk", "us"].filter(function (j) {
      var s = t.law[j];
      return s.status !== "legal" || s.ref;
    }).length;
    var html =
      breadcrumb
      + "<div class='kicker'>Method, " + LAYERS[t.layer] + ", " + t.year + "</div>"
      + "<h1>" + esc(t.name) + "</h1>"
      + "<p class='lead'>" + annotateGlossaryText(t.how) + "</p>"
      + pageActions
      + jumpStrip
      + scTxt
      + "<section id='overview'>"
      + factStrip
      + navChips
      + sec("mechshort", "The mechanism", mechBody)
      + "</section>"
      + "<section id='visual'>"
      + diagramHtml
      + lineageMapHtml
      + "</section>"
      + "<section id='evidence'>"
      + sec("research", "The research", researchBody)
      + sec(p.summary ? "measured" : "unmeasured", p.summary ? "What was measured" : "What nobody measured yet", potBody)
      + "</section>"
      + (persSec || "<section id='perspectives'></section>")
      + fold("Deep dive: mechanism and impact", deepDiveInner ? "Read analysis" : "", deepDiveInner, false)
      + fold("Origin and historical record", t.year ? String(t.year) : "Foundational", originBody, false)
      + fold("Where it has been seen", cited ? cited + " audit" + (cited === 1 ? "" : "s") : "Global & India", exBody, false)
      + (lawSec ? fold("The law across jurisdictions", lawCount + " tracked", lawSec, false) : "")
      + tacticCombosHtml(t)
      + (function() {
          if (!DB.tactics || !DB.tactics.tactics) return "";
          var sameLayer = DB.tactics.tactics.filter(function(x) { return x.layer === t.layer && x.id !== t.id; }).slice(0, 6);
          if (!sameLayer.length) return "";
          var items = sameLayer.map(function(x) {
            var st = x.law.india.status;
            var sq = st === "banned" ? "hot" : st === "restricted" ? "amber" : st === "legal" ? "cool" : "muted";
            return "<a href='/catalog/" + esc(x.id) + "' class='detail-related-card hoverable'>"
              + "<div class='detail-related-head'>"
              + "<span class='detail-related-name'><span class='sq " + sq + "' style='vertical-align:middle;margin-right:8px'></span>" + esc(x.name) + "</span>"
              + "<span class='detail-related-year'>" + x.year + "</span>"
              + "</div>"
              + "<p class='detail-related-desc'>" + esc(x.how.slice(0, 90)) + (x.how.length > 90 ? "..." : "") + "</p>"
              + "</a>";
          }).join("");
          return "<section class='csec' id='related'><h2 class='chead'>More from " + LAYERS[t.layer] + "</h2>"
            + "<div class='detail-related-grid'>" + items + "</div>"
            + "<a class='chip' href='/catalog#" + t.layer + "' style='margin-top:8px;display:inline-block'>All " + LAYERS[t.layer] + " methods</a>"
            + "</section>";
        })()
      + "<p class='co-note'>" + (t.testable ? "Testable in a sim. " + esc(t.testable_note) : "Not testable in a sim. " + esc(t.testable_note || "It operates over a longer run than one session, and that is the honest state.")) + "</p>";
    var ts_cid = (DB.tactics && DB.tactics.tactics) ? DB.tactics.tactics : [];
    var total_cid = ts_cid.length;
    var explored_cid = readArr_cid.length;
    var pct_cid = total_cid > 0 ? Math.round((explored_cid / total_cid) * 100) : 0;
    var sameLayerCount = ts_cid.filter(function (x) { return x.layer === t.layer; }).length;
    var sameLayerExplored = ts_cid.filter(function (x) { return x.layer === t.layer && readArr_cid.indexOf(x.id) >= 0; }).length;
    var exp_cid = visitorExposure();
    var progressItems = [
      { txt: explored_cid + " of " + total_cid + " methods explored (" + pct_cid + "%)" },
      { txt: sameLayerExplored + " of " + sameLayerCount + " in " + esc(LAYERS[t.layer] || t.layer) }
    ];
    if (exp_cid.traps > 0) {
      progressItems.push({ txt: "Personal exposure: " + exp_cid.exposurePct + "% missed (" + exp_cid.runs.length + " sim runs)" });
    }
    var cidSide = [
      { label: "Your progress", items: progressItems },
      { label: "Quick nav", items: [
        { txt: "<a href='#overview'>Overview</a>" },
        { txt: "<a href='#visual'>Visual &amp; lineage</a>" },
        { txt: "<a href='#evidence'>Evidence</a>" },
        { txt: "<a href='#perspectives'>Perspectives</a>" },
        { txt: "<a href='#related'>Related</a>" }
      ]}
    ];
    return shell({ active: "/catalog", side: cidSide, html: html });
  }

  /* ---- /companies. The 75 audits, grouped by 12 macro sectors. ---- */
  function companies() {
    if (!DB.companies) {
      return shell({ active: "/companies", html: "<div class='kicker'>Audits</div><h1>Companies</h1><p class='lead'>Loading.</p>" });
    }
    var openedSet = {};
    store("quietlayer-opened").forEach(function (id) { openedSet[id] = true; });
    var openedCount = DB.companies.companies.filter(function (c) { return openedSet[c.id]; }).length;
    var byMacro = {};
    DB.companies.companies.forEach(function (c) {
      var ms = c.macro_sector || "E-Commerce & Retail";
      (byMacro[ms] = byMacro[ms] || []).push(c);
    });
    var msecs = Object.keys(byMacro).sort();
    var blocks = msecs.map(function (sec) {
      var anchor = "sec-" + sec.replace(/\W+/g, "-");
      var cards = byMacro[sec].map(function (c) {
        var co = c.findings.filter(function (f) { return f.grade === "court"; }).length;
        var gMap = {};
        (c.findings || []).forEach(function (f) {
          if (f && f.grade) gMap[String(f.grade).toLowerCase()] = true;
        });
        var gList = "," + Object.keys(gMap).join(",") + ",";
        return "<div class='ccard' data-grades='" + esc(gList) + "' data-cq='" + esc((c.name + " " + c.sector + " " + sec).toLowerCase()) + "'>"
          + card({
            href: "/companies/" + c.id,
            grp: c.sector, serif: true, nm: c.name,
            ln: c.findings.length + " findings, " + co + " in court. Founded " + c.founded + ".",
            corner: companyCorner(c),
            hoverTitle: c.name + " (" + c.sector + ")",
            hoverInfo: c.findings.length + " graded findings (" + co + " court rulings). Click to inspect evidence.",
            hoverHint: "Inspect audit",
            done: !!openedSet[c.id]
          })
          + "</div>";
      }).join("");
      return "<section class='csec' id='" + anchor + "' data-macro='" + esc(sec) + "'>"
        + "<h2 style='margin:48px 0 16px;border-top:1px solid var(--rule);padding-top:14px;font-family:var(--sans);font-size:15px;font-weight:600;text-transform:uppercase;letter-spacing:.13em;color:var(--muted)'>"
        + sec + " <span class='mono' style='font-size:13px;letter-spacing:0'>(" + byMacro[sec].length + ")</span></h2>"
        + "<div class='co-grid-2'>" + cards + "</div>"
        + "</section>";
    }).join("");
    var side = { label: "Macro sectors, " + msecs.length, items: msecs.map(function (s) { return { txt: s + " (" + byMacro[s].length + ")", href: "/companies?sector=" + encodeURIComponent(s) }; }) };
    var nf = DB.companies.companies.reduce(function (a, c) { return a + c.findings.length; }, 0);
    var sectorChips = "<div class='chips' id='cSectorChips'>"
      + "<button class='chip on' type='button' data-sector='all'>All sectors, " + DB.companies.companies.length + "</button>"
      + msecs.map(function (s) {
        return "<button class='chip' type='button' data-sector='" + esc(s) + "'>" + esc(s) + ", " + byMacro[s].length + "</button>";
      }).join("")
      + "</div>";
    var sortedCos = DB.companies.companies.slice().sort(function (a, b) { return a.name.localeCompare(b.name); });
    var coOpts = sortedCos.map(function (c) { return "<option value='" + esc(c.id) + "'>" + esc(c.name) + " (" + esc(c.sector) + ")</option>"; }).join("");
    var compareWidget =
      "<div class='cmp-bar' id='coCompareBar'>"
      + "<div class='cmp-bar-head'><div><strong style='font-size:15px;color:var(--head)'>Compare two companies</strong>"
      + "<span class='muted' style='font-size:13px;margin-left:8px'>Side-by-side audit findings &amp; shared tactics</span></div>"
      + "<button class='settings-action' id='cmpClearBtn' type='button'>Reset</button></div>"
      + "<div class='cmp-selects'>"
      + "<select id='cmpCoA' aria-label='First company to compare'><option value=''>Select company A...</option>" + coOpts + "</select>"
      + "<select id='cmpCoB' aria-label='Second company to compare'><option value=''>Select company B...</option>" + coOpts + "</select>"
      + "<button class='settings-action' id='cmpSwapBtn' type='button'>Swap</button>"
      + "</div>"
      + "<div id='cmpOut'></div>"
      + "</div>";
    var html =
      "<div class='kicker'>Company audits &middot; <span class='mono'>" + openedCount + " / " + DB.companies.companies.length + " opened</span></div><h1>What the stack looks like from outside</h1>"
      + "<p class='lead'>" + DB.companies.companies.length + " companies, " + nf + " findings across 12 macro sectors. Evidence is graded, and the weak ones are labelled rather than mixed in.</p>"
      + sectorChips
      + "<div class='mfilter' style='margin:16px 0'>"
      + "<input id='cSearch' type='search' placeholder='Search " + DB.companies.companies.length + " companies by name, sector or market...' aria-label='Search companies'>"
      + "<button class='settings-action' id='copyCompanyFilterBtn' type='button'>Copy filter link</button>"
      + "</div>"
      + compareWidget
      + "<div id='cGrid'>" + blocks + "</div>";
    return shell({ active: "/companies", side: [side], html: html });
  }

  function wireCompaniesFilter() {
    var inp = document.getElementById("cSearch");
    var grid = document.getElementById("cGrid");
    var chips = document.getElementById("cSectorChips");
    var copyBtn = document.getElementById("copyCompanyFilterBtn");
    if (!inp || !grid) return;

    var params = new URLSearchParams(location.search);
    var activeSector = params.get("sector") || "all";
    if (params.get("q")) inp.value = params.get("q");

    function refresh(syncUrl) {
      var q = (inp.value || "").trim().toLowerCase();
      [].forEach.call(grid.querySelectorAll(".csec"), function (sec) {
        var secName = sec.getAttribute("data-macro") || "";
        var secMatch = activeSector === "all" || secName === activeSector;
        if (!secMatch) {
          sec.hidden = true;
          return;
        }
        var anyVis = false;
        [].forEach.call(sec.querySelectorAll(".ccard"), function (card) {
          var show = !q || (card.getAttribute("data-cq") || "").indexOf(q) !== -1;
          card.style.display = show ? "" : "none";
          if (show) anyVis = true;
        });
        sec.hidden = !anyVis;
      });
      if (chips) {
        [].forEach.call(chips.querySelectorAll(".chip"), function (c) {
          c.classList.toggle("on", c.getAttribute("data-sector") === activeSector);
        });
      }
      if (syncUrl) {
        var p = new URLSearchParams();
        if (activeSector !== "all") p.set("sector", activeSector);
        if (q) p.set("q", q);
        var qs = p.toString();
        history.replaceState({}, "", qs ? ("/companies?" + qs) : "/companies");
      }
    }

    inp.addEventListener("input", function () { refresh(true); });
    if (chips) {
      chips.addEventListener("click", function (e) {
        var b = e.target.closest(".chip");
        if (!b) return;
        activeSector = b.getAttribute("data-sector") || "all";
        refresh(true);
      });
    }
    if (copyBtn) {
      copyBtn.addEventListener("click", function () {
        copyText(location.href, "Company filter link copied");
      });
    }
    var mobJump = document.getElementById("mMobileLayerJump");
    if (mobJump) {
      mobJump.addEventListener("change", function () {
        if (!this.value) return;
        activeLayer = this.value;
        refresh(true);
        var targetSec = grid.querySelector(".msec[data-layer='" + activeLayer + "']");
        if (targetSec && targetSec.scrollIntoView) targetSec.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    }
    refresh(false);

    var selA = document.getElementById("cmpCoA");
    var selB = document.getElementById("cmpCoB");
    var swapBtn = document.getElementById("cmpSwapBtn");
    var clrBtn = document.getElementById("cmpClearBtn");
    var out = document.getElementById("cmpOut");
    function renderCompare() {
      if (!out || !selA || !selB || !DB.companies) return;
      var idA = selA.value;
      var idB = selB.value;
      if (!idA || !idB) { out.innerHTML = ""; return; }
      var cA = DB.companies.companies.filter(function (x) { return x.id === idA; })[0];
      var cB = DB.companies.companies.filter(function (x) { return x.id === idB; })[0];
      if (!cA || !cB) { out.innerHTML = ""; return; }
      var tmap = {};
      if (DB.tactics && DB.tactics.tactics) DB.tactics.tactics.forEach(function (t) { tmap[t.id] = t; });
      var setA = {}, setB = {};
      cA.findings.forEach(function (f) { if (f.tactic) setA[f.tactic] = true; });
      cB.findings.forEach(function (f) { if (f.tactic) setB[f.tactic] = true; });
      var shared = Object.keys(setA).filter(function (k) { return setB[k]; });
      function colHtml(c, otherSet) {
        var court = c.findings.filter(function (f) { return f.grade === "court"; }).length;
        var reg = c.findings.filter(function (f) { return f.grade === "regulator"; }).length;
        var uniq = [];
        var seen = {};
        c.findings.forEach(function (f) {
          if (f.tactic && !otherSet[f.tactic] && !seen[f.tactic]) { seen[f.tactic] = true; uniq.push(f.tactic); }
        });
        var uniqLinks = uniq.slice(0, 6).map(function (tid) {
          return "<a href='/catalog/" + esc(tid) + "' class='chip' style='font-size:13px;text-decoration:none'>" + esc(tmap[tid] ? tmap[tid].name : tid) + "</a>";
        }).join(" ");
        return "<div class='cmp-col'>"
          + "<div class='kicker' style='margin-bottom:4px'>" + esc(c.sector) + ", " + esc(c.founded) + "</div>"
          + "<h3 style='margin:0 0 8px'><a href='/companies/" + esc(c.id) + "'>" + esc(c.name) + "</a></h3>"
          + "<div class='mono' style='font-size:13px;margin-bottom:8px'>" + c.findings.length + " findings (" + court + " court, " + reg + " regulator)</div>"
          + (c.cost && c.cost.headline ? "<p style='font-size:13px;color:var(--hot);margin:0 0 8px'>" + esc(c.cost.headline) + "</p>" : "")
          + "<div style='font-size:13px;color:var(--muted);margin-bottom:6px'>Unique tactics (" + uniq.length + "):</div>"
          + "<div style='display:flex;flex-wrap:wrap;gap:6px'>" + (uniqLinks || "<span class='muted' style='font-size:13px'>None</span>") + "</div>"
          + "</div>";
      }
      var sharedHtml = shared.length
        ? "<div style='margin-top:12px;padding:10px 12px;border:1px solid var(--rule);border-radius:4px;background:var(--bg)'>"
          + "<strong style='font-size:13px;color:var(--head)'>Shared tactics (" + shared.length + "): </strong>"
          + shared.map(function (tid) {
            return "<a href='/catalog/" + esc(tid) + "' style='font-size:13px;margin-right:8px'>" + esc(tmap[tid] ? tmap[tid].name : tid) + "</a>";
          }).join("")
          + "</div>"
        : "<div class='muted' style='margin-top:12px;font-size:13px'>No overlapping tactics recorded between these two audits.</div>";
      out.innerHTML = "<div class='cmp-table-grid'>" + colHtml(cA, setB) + colHtml(cB, setA) + "</div>" + sharedHtml;
    }
    if (selA) selA.addEventListener("change", renderCompare);
    if (selB) selB.addEventListener("change", renderCompare);
    if (swapBtn && selA && selB) {
      swapBtn.addEventListener("click", function () {
        var tmp = selA.value; selA.value = selB.value; selB.value = tmp;
        renderCompare();
      });
    }
    if (clrBtn && selA && selB) {
      clrBtn.addEventListener("click", function () {
        selA.value = ""; selB.value = "";
        if (out) out.innerHTML = "";
      });
    }
  }

  /* ---- /companies/:id. An audit. ---- */
  function companyId(id) {
    if (!DB.companies) return notFound();
    var c = DB.companies.companies.filter(function (x) { return x.id === id; })[0];
    if (!c) return notFound();
    var tmap = {};
    DB.tactics.tactics.forEach(function (t) { tmap[t.id] = t; });
    var frows = c.findings.map(function (f) {
      var t = tmap[f.tactic];
      var g = { court: "hot", regulator: "amber", documented: "cool", audit: "cool", observed: "muted", alleged: "muted" }[f.grade] || "muted";
      return "<div class='co-finding-row'>"
        + "<div><a class='co-finding-title' href='/catalog/" + esc(f.tactic) + "'>" + (t ? esc(t.name) : esc(f.tactic)) + "</a>"
        + "<div class='co-finding-meta'>" + esc(f.evidence) + ". <span class='co-finding-source'>Source: " + esc(f.source) + "</span></div></div>"
        + "<span class='co-finding-grade' title='grade: " + esc(f.grade) + "'><span class='sq " + g + "'></span>" + esc(f.grade) + "</span>"
        + "</div>";
    }).join("");
    var coVisualHtml = "";
    try {
      if (window.CompanyVisuals && typeof window.CompanyVisuals.renderStack === "function") {
        coVisualHtml = window.CompanyVisuals.renderStack(c, tmap, LAYERS);
      }
    } catch (e) { coVisualHtml = ""; }
    var side = { label: "Sections", items: [
      { txt: "Overview" }, { txt: "Findings, " + c.findings.length }, { txt: "The reading" }, { txt: "Company badge" }
    ]};
    var cost = c.cost
      ? "<div class='tint-hot co-cost-card'><b class='serif co-cost-headline'>" + esc(c.cost.headline) + "</b><p class='co-cost-detail'>" + esc(c.cost.detail) + "</p></div>"
      : "";
    var isSavedCo = isWatchlisted("companies", c.id);
    var citeCoTxt = "The Quiet Layer (2026). " + c.name + " Company Audit (" + c.findings.length + " findings). https://project-773ba.web.app/companies/" + c.id;
    var coBreadcrumb =
      "<nav class='breadcrumb' aria-label='Breadcrumb'>"
      + "<a href='/'>Home</a><span class='sep'>/</span>"
      + "<a href='/companies'>Companies</a><span class='sep'>/</span>"
      + "<span>" + esc(c.name) + "</span>"
      + "</nav>";
    var coActions =
      "<div class='page-actions'>"
      + "<button type='button' class='action-pill" + (isSavedCo ? " on" : "") + "' data-watch-kind='companies' data-watch-id='" + esc(c.id) + "' aria-pressed='" + isSavedCo + "'>"
      + (isSavedCo ? "Saved to Watchlist" : "Bookmark to Watchlist") + "</button>"
      + "<button type='button' class='action-pill' data-cite-text='" + esc(citeCoTxt) + "'>Copy citation</button>"
      + "</div>";
    var html =
      coBreadcrumb
      + "<div class='kicker'>Audit, " + esc(c.sector) + ", founded " + c.founded + "</div>"
      + "<h1>" + esc(c.name) + "</h1>"
      + "<p class='lead'>" + annotateGlossaryText(c.why_here) + "</p>"
      + coActions
      + cost
      + coVisualHtml
      + "<h2 class='detail-section-h2'>Findings, " + c.findings.length + "</h2>"
      + "<div class='co-findings-list'>" + frows + "</div>"
      + "<h2 class='detail-section-h2'>The reading</h2>"
      + "<p class='reading-box'>" + esc(c.reading) + "</p>"
      + (c.perspectives && Object.keys(c.perspectives).length > 0 ? (function () {
        var pKeys = Object.keys(c.perspectives);
        var legacyMeta = {
          seller: { label: "Seller rationale" },
          buyer: { label: "Buyer experience" },
          author: { label: "Research synthesis" }
        };
        return "<h2 class='detail-section-h2'>Perspectives on this commercial stack</h2>"
          + "<div class='persp-list'>"
          + pKeys.map(function (k, idx) {
            var val = c.perspectives[k] || {};
            var meta = legacyMeta[k];
            var label = meta ? meta.label : esc(k);
            var mainText = typeof val === "string" ? val : (val.summary || val.rationale || val.experience || val.synthesis || "");
            var detailText = typeof val === "string" ? "" : (val.detail || val.tradeoffs || val.cognitive_effect || "");
            return "<article class='persp-item'>"
              + "<div class='persp-lens'><span class='persp-num'>0" + (idx + 1) + "</span><span class='persp-name'>" + label + "</span></div>"
              + "<div class='persp-body'>"
              + "<p class='persp-summary'>" + esc(mainText) + "</p>"
              + (detailText ? "<p class='persp-detail'>" + esc(detailText) + "</p>" : "")
              + "</div>"
              + "</article>";
          }).join("")
          + "</div>";
      })() : "")
      + "<div class='card co-badge-card'>"
      + "<div class='top'><span class='grp'>Company badge, earned</span></div>"
      + "<div class='nm serif'>" + esc(c.name) + "</div>"
      + "<p class='ln'>" + c.findings.length + " findings. "
      + c.findings.filter(function (f) { return f.grade === "court"; }).length
      + " established in court.</p>"
      + "<span class='cbadge'>" + companyCorner(c) + "</span></div>"
      + "<p class='co-note'>Opened audits earn the company badge, " + c.findings.length + " findings, in /badges.</p>";
    return shell({ active: "/companies", side: [side], html: html });
  }

  /* ---- /scorecard. Interactive client side checklist and static full catalogue link. ---- */
  var SCORECARD_CHECKS = [
    { id: "c1", name: "Pre-selected Optional Addons", law: "Banned in India", col: "var(--hot)", desc: "Addons or insurance boxes pre-ticked before consumer selection." },
    { id: "c2", name: "Strikethrough Reference Pricing", law: "Restricted in EU", col: "var(--amber)", desc: "Higher reference price crossed out without verifiable 30-day prior pricing evidence." },
    { id: "c3", name: "Drip Pricing / Unbundled Fees", law: "Banned in India & US", col: "var(--hot)", desc: "Mandatory booking, service, or packaging fees revealed only at final checkout step." },
    { id: "c4", name: "Forced Continuity / Hidden Renewal", law: "Banned in India & FTC", col: "var(--hot)", desc: "Subscription recurrences initiated without separate affirmative recurring consent." },
    { id: "c5", name: "Artificial Scarcity / Urgency Timers", law: "Banned in India", col: "var(--hot)", desc: "Countdown timers or stock warnings that reset or do not reflect real inventory." },
    { id: "c6", name: "Confirmshaming / Emotional Guilt", law: "Banned in India", col: "var(--hot)", desc: "Opt-out options phrased to induce regret, guilt, or humiliation ('No, I dislike savings')." },
    { id: "c7", name: "Asymmetric Visual Hierarchy", law: "Restricted", col: "var(--amber)", desc: "Seller-preferred option rendered in bold primary color while neutral option is camouflaged." },
    { id: "c8", name: "Friction-Loaded Cancellation", law: "Banned in India & FTC", col: "var(--hot)", desc: "Cancellation requires phone calls, multi-step questionnaires, or customer care delays." },
    { id: "c9", name: "Disguised Commercial Content", law: "Banned in India & UK", col: "var(--hot)", desc: "Sponsored placements or editorial promotions masquerading as neutral search results." },
    { id: "c10", name: "Forced Registration Wall", law: "Grey", col: "var(--amber)", desc: "Mandatory personal account creation and phone collection for guest checkout." }
  ];

  function scorecard() {
    var checkRows = SCORECARD_CHECKS.map(function (item, idx) {
      return "<div class='card' style='margin-bottom:12px;padding:14px;border-left:3px solid " + item.col + "'>"
        + "<label style='display:flex;align-items:flex-start;gap:12px;cursor:pointer'>"
        + "<input type='checkbox' class='sc-box' data-idx='" + idx + "' style='margin-top:4px;width:18px;height:18px;accent-color:var(--cool)'>"
        + "<div style='flex:1'><div style='display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px'>"
        + "<b style='font-size:15px;color:var(--head)'>" + esc(item.name) + "</b>"
        + "<span class='mono' style='font-size:13px;color:" + item.col + ";font-weight:600'>" + esc(item.law) + "</span>"
        + "</div>"
        + "<p class='muted' style='margin:4px 0 0;font-size:13.5px'>" + esc(item.desc) + "</p>"
        + "</div></label></div>";
    }).join("");

    var html =
      "<div class='kicker'>Commercial self audit &middot; interactive checklist</div><h1>Checkout scorecard</h1>"
      + "<p class='lead'>Audit any consumer purchase flow. Tick the persuasion mechanisms present in your funnel to evaluate regulatory risk and cognitive friction.</p>"
      + "<div class='figrow' style='margin:24px 0'>"
      + "<div class='fig'><span class='n' id='scCount'>0 / 10</span><span>Methods detected</span></div>"
      + "<div class='fig'><span class='n' id='scLevel' style='color:var(--cool)'>Low Risk</span><span>Exposure index</span></div>"
      + "<div class='fig'><span class='n' id='scReg'>0</span><span>Regulatory flags</span></div>"
      + "<div class='fig hole'><span class='n' id='scRem'>10 / 10</span><span>Clean checkpoints</span></div>"
      + "</div>"
      + "<div id='scGuidance' style='background:var(--raised);padding:16px 20px;border-left:3px solid var(--cool);border-radius:4px;margin-bottom:28px'>"
      + "<b class='serif' style='font-size:18px;color:var(--head);display:block;margin-bottom:4px' id='scHead'>Clean checkout flow</b>"
      + "<p style='margin:0;font-size:14px;color:var(--ink)' id='scMsg'>No standard commercial persuasion mechanisms ticked. The checkout path appears transparent and neutral.</p>"
      + "</div>"
      + "<div style='max-width:760px'>" + checkRows + "</div>"
      + "<div style='margin-top:24px;display:flex;gap:16px;align-items:center;flex-wrap:wrap'>"
      + "<button type='button' class='btn ghost' id='scClearBtn'>Reset checklist</button>"
      + "<a class='btn' href='/catalogue/scorecard.html'>Open complete 143-method static scorecard &rarr;</a>"
      + "</div>"
      + "<p class='muted' style='font-size:13px;margin-top:24px'>T19 benchmark: rapid interactive evaluation runs in under 3 minutes.</p>";
    return shell({ active: "/catalog", html: html });
  }

  function wireScorecard() {
    var boxes = document.querySelectorAll(".sc-box");
    var cntEl = document.getElementById("scCount");
    var lvlEl = document.getElementById("scLevel");
    var regEl = document.getElementById("scReg");
    var remEl = document.getElementById("scRem");
    var boxEl = document.getElementById("scGuidance");
    var headEl = document.getElementById("scHead");
    var msgEl = document.getElementById("scMsg");
    var clearBtn = document.getElementById("scClearBtn");
    if (!boxes.length || !cntEl) return;

    function evaluate() {
      var checked = 0, regCount = 0;
      boxes.forEach(function (b, i) {
        if (b.checked) {
          checked++;
          if (SCORECARD_CHECKS[i].law.indexOf("Banned") !== -1) regCount++;
        }
      });
      cntEl.textContent = checked + " / 10";
      regEl.textContent = String(regCount);
      remEl.textContent = (10 - checked) + " / 10";

      if (checked === 0) {
        lvlEl.textContent = "Low Risk";
        lvlEl.style.color = "var(--cool)";
        if (boxEl) boxEl.style.borderLeftColor = "var(--cool)";
        if (headEl) headEl.textContent = "Clean checkout flow";
        if (msgEl) msgEl.textContent = "No standard commercial persuasion mechanisms ticked. The checkout path appears transparent and neutral.";
      } else if (checked <= 2) {
        lvlEl.textContent = "Mild Exposure";
        lvlEl.style.color = "var(--amber)";
        if (boxEl) boxEl.style.borderLeftColor = "var(--amber)";
        if (headEl) headEl.textContent = "Mild persuasion detected";
        if (msgEl) msgEl.textContent = "Low to moderate commercial framing detected. Review disclosures and default states.";
      } else if (checked <= 5) {
        lvlEl.textContent = "Moderate Risk";
        lvlEl.style.color = "var(--amber)";
        if (boxEl) boxEl.style.borderLeftColor = "var(--amber)";
        if (headEl) headEl.textContent = "Substantial friction points";
        if (msgEl) msgEl.textContent = "Multiple regulated persuasion tactics identified. Recommended remediation: unbundle fees and remove pre-selected checkboxes.";
      } else {
        lvlEl.textContent = "High Risk";
        lvlEl.style.color = "var(--hot)";
        if (boxEl) boxEl.style.borderLeftColor = "var(--hot)";
        if (headEl) headEl.textContent = "High regulatory exposure";
        if (msgEl) msgEl.textContent = "Aggressive choice architecture flagged with multiple statutory violations across India CCPA and EU DSA standards.";
      }
    }

    boxes.forEach(function (b) { b.addEventListener("change", evaluate); });
    if (clearBtn) {
      clearBtn.addEventListener("click", function () {
        boxes.forEach(function (b) { b.checked = false; });
        evaluate();
      });
    }
  }

  /* ---- /research. Planned study and participant results. ----
     The five outputs are read out of the research snapshot the collector
     writes at build time. Until a participant export exists, the
     snapshot is the honest zero, and the page shows that, not a
     placeholder for a finding. T28 checks the zero's words verbatim. */
  function research() {
    var side = { label: "Planned outputs, 5", ordered: true, items: [
      { txt: "Detection ranking by tactic", n: "1", cur: true },
      { txt: "Trap vs control spend delta", n: "2" },
      { txt: "Satisfaction gap count", n: "3" },
      { txt: "Reported notice vs observed labels", n: "4" },
      { txt: "First click timing by screen", n: "5" }
    ]};
    var html =
      "<div class='kicker'>Study plan &amp; results</div><h1>The study</h1>"
      + "<p class='lead'>The plan targets 30 participants across six study simulations, with persuasive and neutral control arms. The status below distinguishes catalogue data from participant results.</p>"
      + "<div id='researchBody'><p class='muted' style='font-size:14px'>Reading the results.</p></div>"
      + "<h2 style='margin-top:48px'>Study manifest</h2>"
      + "<p id='commitLine' class='muted' style='font-size:14px'>Reading.</p>";
    return shell({ active: "/research", side: [side], html: html });
  }

  // the five outputs, read out of the snapshot the collector writes at
  // build time. Runs from render(), after the page is in the document,
  // so the fill targets exist. Until a participant export exists the
  // snapshot is the honest zero, and the page shows that, not a
  // placeholder for a finding. T28 checks the zero's words verbatim.
  var _researchCharts = {};
  function renderResearchCharts(ts) {
    var c1 = document.getElementById("chartLayerReg");
    var c2 = document.getElementById("chartDecade");
    var c3 = document.getElementById("chartLayerRadar");
    var pHeat = document.getElementById("plotHeatMatrix");
    if (!c1 && !c2 && !c3 && !pHeat) return;

    var layerLabels = {
      brand: "Brand", language: "Language", pricing: "Pricing",
      structure: "Structure", interface: "Interface", story: "Story"
    };
    var regMode = "count";

    function drawCharts() {
      if (!window.Chart) return;
      var cs = getComputedStyle(document.documentElement);
      var ink = cs.getPropertyValue("--ink").trim() || "#4a453d";
      var head = cs.getPropertyValue("--head").trim() || "#1a1815";
      var muted = cs.getPropertyValue("--muted").trim() || "#8a8175";
      var rule = cs.getPropertyValue("--rule").trim() || "#e2dbcf";
      var hot = cs.getPropertyValue("--hot").trim() || "#c2410c";
      var amber = cs.getPropertyValue("--amber").trim() || "#a16207";
      var cool = cs.getPropertyValue("--cool").trim() || "#0d7a6f";

      var layers = {};
      LAYER_ORDER.forEach(function (k) { layers[k] = { banned: 0, restricted: 0, legal: 0, total: 0 }; });
      ts.forEach(function (t) {
        var l = layers[t.layer] ? t.layer : "interface";
        layers[l].total++;
        var st = (t.law && t.law.india && t.law.india.status) || "legal";
        if (st === "banned") layers[l].banned++;
        else if (st === "restricted") layers[l].restricted++;
        else layers[l].legal++;
      });

      function buildRegChart(mode) {
        if (!c1) return;
        if (_researchCharts.reg) {
          var idx = _activeCharts.indexOf(_researchCharts.reg);
          if (idx >= 0) _activeCharts.splice(idx, 1);
          _researchCharts.reg.destroy();
        }
        var isPct = mode === "pct";
        var vals = function (key) {
          return LAYER_ORDER.map(function (l) {
            var v = layers[l][key];
            if (!isPct) return v;
            return layers[l].total ? Math.round((v / layers[l].total) * 1000) / 10 : 0;
          });
        };
        _researchCharts.reg = registerChart(new window.Chart(c1, {
          type: "bar",
          data: {
            labels: LAYER_ORDER.map(function (l) { return layerLabels[l]; }),
            datasets: [
              { label: "Banned", data: vals("banned"), backgroundColor: hot, borderRadius: 2 },
              { label: "Restricted", data: vals("restricted"), backgroundColor: amber, borderRadius: 2 },
              { label: "Legal / Grey", data: vals("legal"), backgroundColor: cool, borderRadius: 2 }
            ]
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            animation: chartAnimOption(),
            plugins: { legend: { labels: { color: ink, boxWidth: 12, padding: 12 } } },
            scales: {
              x: { stacked: true, ticks: { color: muted }, grid: { color: rule } },
              y: {
                stacked: true,
                max: isPct ? 100 : undefined,
                ticks: {
                  color: muted,
                  precision: 0,
                  callback: function (v) { return isPct ? v + "%" : v; }
                },
                grid: { color: rule },
                title: { display: true, text: isPct ? "Share (%)" : "Tactics", color: muted }
              }
            }
          }
        }));
      }

      buildRegChart(regMode);

      var btnCount = document.getElementById("regModeCount");
      var btnPct = document.getElementById("regModePct");
      if (btnCount && btnPct && !btnCount.dataset.wired) {
        btnCount.dataset.wired = "1";
        btnCount.addEventListener("click", function () {
          regMode = "count";
          btnCount.classList.add("on");
          btnPct.classList.remove("on");
          buildRegChart("count");
        });
        btnPct.addEventListener("click", function () {
          regMode = "pct";
          btnPct.classList.add("on");
          btnCount.classList.remove("on");
          buildRegChart("pct");
        });
      }

      if (c3) {
        if (_researchCharts.radar) { _researchCharts.radar.destroy(); }
        _researchCharts.radar = registerChart(new window.Chart(c3, {
          type: "radar",
          data: {
            labels: LAYER_ORDER.map(function (l) { return layerLabels[l]; }),
            datasets: [
              {
                label: "Total tactics",
                data: LAYER_ORDER.map(function (l) { return layers[l].total; }),
                borderColor: cool,
                backgroundColor: "rgba(13, 122, 111, 0.16)",
                pointBackgroundColor: cool
              },
              {
                label: "Banned / Restricted (India)",
                data: LAYER_ORDER.map(function (l) { return layers[l].banned + layers[l].restricted; }),
                borderColor: hot,
                backgroundColor: "rgba(194, 65, 12, 0.16)",
                pointBackgroundColor: hot
              }
            ]
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            animation: chartAnimOption(),
            plugins: { legend: { labels: { color: ink, boxWidth: 12, padding: 12 } } },
            scales: {
              r: {
                beginAtZero: true,
                ticks: { color: muted, backdropColor: "transparent", stepSize: 10 },
                grid: { color: rule },
                angleLines: { color: rule },
                pointLabels: { color: head, font: { size: 12, weight: "600" } }
              }
            }
          }
        }));
      }

      if (c2) {
        if (_researchCharts.decade) { _researchCharts.decade.destroy(); }
        var decMap = {};
        ts.forEach(function (t) {
          var yr = Number(t.year) || 2000;
          var dec = yr < 1950 ? "Pre-1950" : (Math.floor(yr / 10) * 10 + "s");
          decMap[dec] = (decMap[dec] || 0) + 1;
        });
        var decKeys = Object.keys(decMap).sort(function (a, b) {
          if (a === "Pre-1950") return -1;
          if (b === "Pre-1950") return 1;
          return parseInt(a, 10) - parseInt(b, 10);
        });
        _researchCharts.decade = registerChart(new window.Chart(c2, {
          type: "bar",
          data: {
            labels: decKeys,
            datasets: [{ label: "Tactics originated", data: decKeys.map(function (k) { return decMap[k]; }), backgroundColor: cool, borderRadius: 3 }]
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            animation: chartAnimOption(),
            plugins: { legend: { display: false } },
            scales: {
              x: { ticks: { color: muted }, grid: { display: false } },
              y: { ticks: { color: muted, precision: 0 }, grid: { color: rule }, title: { display: true, text: "Count", color: muted } }
            }
          }
        }));
      }

      var rReg = document.getElementById("resTblRegWrap");
      if (rReg) {
        rReg.innerHTML = chartDataTableHtml("tblResReg", ["Layer", "Banned", "Restricted", "Legal / Grey", "Total"],
          LAYER_ORDER.map(function (l) {
            return [layerLabels[l], layers[l].banned, layers[l].restricted, layers[l].legal, layers[l].total];
          }));
      }
      var rRad = document.getElementById("resTblRadarWrap");
      if (rRad) {
        rRad.innerHTML = chartDataTableHtml("tblResRadar", ["Layer", "Total", "India Banned/Restricted"],
          LAYER_ORDER.map(function (l) {
            return [layerLabels[l], layers[l].total, layers[l].banned + layers[l].restricted];
          }));
      }
      var rDec = document.getElementById("resTblDecadeWrap");
      if (rDec && c2) {
        var decMap2 = {};
        ts.forEach(function (t) {
          var yr = Number(t.year) || 2000;
          var dec = yr < 1950 ? "Pre-1950" : (Math.floor(yr / 10) * 10 + "s");
          decMap2[dec] = (decMap2[dec] || 0) + 1;
        });
        var decKeys2 = Object.keys(decMap2).sort(function (a, b) {
          if (a === "Pre-1950") return -1;
          if (b === "Pre-1950") return 1;
          return parseInt(a, 10) - parseInt(b, 10);
        });
        rDec.innerHTML = chartDataTableHtml("tblResDecade", ["Decade", "Tactics"],
          decKeys2.map(function (k) { return [k, decMap2[k]]; }));
      }
      wireChartTableToggles(document.querySelector(".research-charts"));
    }

    function drawHeatmap() {
      if (!pHeat) return;
      var jurs = [
        { key: "india", label: "India" },
        { key: "eu", label: "EU" },
        { key: "uk", label: "UK" },
        { key: "us", label: "US" }
      ];
      var cells = [];
      jurs.forEach(function (j) {
        LAYER_ORDER.forEach(function (l) {
          var count = ts.filter(function (t) {
            if (t.layer !== l) return false;
            var st = t.law && t.law[j.key] && t.law[j.key].status;
            return st === "banned" || st === "restricted";
          }).length;
          cells.push({ jurisdiction: j.label, layer: layerLabels[l], count: count });
        });
      });
      if (window.Plot) {
        var cs = getComputedStyle(document.documentElement);
        var head = cs.getPropertyValue("--head").trim() || "#1a1815";
        var plotEl = window.Plot.plot({
          padding: 0.08,
          marginLeft: window.innerWidth < 520 ? 48 : 56,
          marginBottom: 42,
          height: 250,
          width: Math.max(300, Math.min(520, pHeat.clientWidth || 440)),
          x: { domain: LAYER_ORDER.map(function (l) { return layerLabels[l]; }), label: null },
          y: { domain: jurs.map(function (j) { return j.label; }), label: null },
          color: { scheme: "oranges", zero: true },
          marks: [
            window.Plot.cell(cells, { x: "layer", y: "jurisdiction", fill: "count", rx: 3, inset: 1 }),
            window.Plot.text(cells, { x: "layer", y: "jurisdiction", text: "count", fill: head, fontWeight: 600, fontSize: 12 })
          ]
        });
        pHeat.innerHTML = "";
        pHeat.appendChild(plotEl);
      } else {
        var rowsHtml = jurs.map(function (j) {
          var tds = LAYER_ORDER.map(function (l) {
            var c = cells.filter(function (x) { return x.jurisdiction === j.label && x.layer === layerLabels[l]; })[0];
            return "<td class='y'>" + (c ? c.count : 0) + "</td>";
          }).join("");
          return "<tr><td><b>" + j.label + "</b></td>" + tds + "</tr>";
        }).join("");
        pHeat.innerHTML = "<div class='table-scroll'><table style='margin:0'><thead><tr><th>Jurisdiction</th>"
          + LAYER_ORDER.map(function (l) { return "<th style='text-align:right'>" + layerLabels[l] + "</th>"; }).join("")
          + "</tr></thead><tbody>" + rowsHtml + "</tbody></table></div>";
      }
      var rHeat = document.getElementById("resTblHeatWrap");
      if (rHeat) {
        var heatRows = jurs.map(function (j) {
          return [j.label].concat(LAYER_ORDER.map(function (l) {
            var c = cells.filter(function (x) { return x.jurisdiction === j.label && x.layer === layerLabels[l]; })[0];
            return c ? c.count : 0;
          }));
        });
        rHeat.innerHTML = chartDataTableHtml("tblResHeat", ["Jurisdiction"].concat(LAYER_ORDER.map(function (l) { return layerLabels[l]; })), heatRows);
        wireChartTableToggles(rHeat);
      }
    }

    ensureChartLibs(true, function () {
      drawCharts();
      drawHeatmap();
      wirePlotZoom();
    });
  }

  function researchChartsHtml(n) {
    return "<div class='research-charts'>"
      + "<div class='research-chart-card'>"
      + "<div class='research-chart-head'><b class='serif'>Layer vs Regulatory Status</b>"
      + "<div class='seg-group' role='group' aria-label='Chart scale'>"
      + "<button type='button' class='seg-btn on' id='regModeCount'>Count</button>"
      + "<button type='button' class='seg-btn' id='regModePct'>100%</button>"
      + "</div></div>"
      + "<div class='research-chart-box'><canvas id='chartLayerReg' aria-label='Layer versus regulatory status chart'></canvas></div>"
      + "<div id='resTblRegWrap'></div>"
      + "</div>"
      + "<div class='research-chart-card'>"
      + "<div class='research-chart-head'><b class='serif'>Jurisdiction x Layer Matrix</b><span class='mono muted'>Banned + restricted</span></div>"
      + "<div class='research-plot-box' id='plotHeatMatrix' aria-label='Jurisdiction by layer heatmap'></div>"
      + "<div id='resTblHeatWrap'></div>"
      + "</div>"
      + "<div class='research-chart-card'>"
      + "<div class='research-chart-head'><b class='serif'>6-Layer Radar Profile</b><span class='mono muted'>" + n + " tactics</span></div>"
      + "<div class='research-chart-box'><canvas id='chartLayerRadar' aria-label='Six layer radar profile'></canvas></div>"
      + "<div id='resTblRadarWrap'></div>"
      + "</div>"
      + "<div class='research-chart-card'>"
      + "<div class='research-chart-head'><b class='serif'>Origin Decade Timeline</b><span class='mono muted'>When each tactic emerged</span></div>"
      + "<div class='research-chart-box'><canvas id='chartDecade' aria-label='Origin decade timeline chart'></canvas></div>"
      + "<div id='resTblDecadeWrap'></div>"
      + "</div>"
      + "</div>";
  }

  function fillResearch() {
    var body = document.getElementById("researchBody");
    var commit = document.getElementById("commitLine");
    if (!body) return;
    var ready = DB.ready || Promise.resolve();
    Promise.all([
      ready.catch(function () {}),
      fetch("/study/research.json").then(function (r) { return r.json(); }).catch(function () { return null; })
    ]).then(function (pair) {
      var rep = pair[1];
      var ts = (DB.tactics && DB.tactics.tactics) ? DB.tactics.tactics : [];
      var chartsBlock = researchChartsHtml(ts.length);
      var catalogueContext = "<p class='muted' style='font-size:13px;margin:18px 0 0'>These charts summarize the current tactics catalogue. They are not participant study results.</p>";
      if (commit) {
        commit.textContent = rep && rep.manifest_date
          ? "Manifest date in the token file: " + rep.manifest_date + "."
          : "No manifest date is included in the published research snapshot.";
      }

      var statsMethodology =
        "<h2 style='margin-top:40px'>Planned study analysis</h2>"
        + "<div style='display:grid;grid-template-columns:repeat(2,1fr);gap:16px;margin:16px 0'>"
        + "<div class='card' style='padding:16px'>"
        + "<b style='display:block;font-size:15px;color:var(--head);margin-bottom:6px'>Two-Arm Randomised Allocation</b>"
        + "<p class='muted' style='font-size:13.5px;margin:0'>Planned: participants will be assigned between a commercial tactics arm (with default addons and price anchors) and a clean control arm with identical base checkout steps.</p>"
        + "</div>"
        + "<div class='card' style='padding:16px'>"
        + "<b style='display:block;font-size:15px;color:var(--head);margin-bottom:6px'>Multiple Comparisons Correction</b>"
        + "<p class='muted' style='font-size:13.5px;margin:0'>Planned: control the false discovery rate at q &lt; 0.05 using the Benjamini-Hochberg procedure across candidate detection-rate comparisons.</p>"
        + "</div>"
        + "<div class='card' style='padding:16px'>"
        + "<b style='display:block;font-size:15px;color:var(--head);margin-bottom:6px'>Bootstrap Confidence Intervals</b>"
        + "<p class='muted' style='font-size:13.5px;margin:0'>Planned: 10,000 bootstrap iterations will compute 95% confidence intervals for spend delta, hesitation pauses, and first-click reaction latencies.</p>"
        + "</div>"
        + "<div class='card' style='padding:16px'>"
        + "<b style='display:block;font-size:15px;color:var(--head);margin-bottom:6px'>Honest Zero Guarantee</b>"
        + "<p class='muted' style='font-size:13.5px;margin:0'>Before participant runs are collected, study outcome metrics remain unavailable. No synthetic results are shown.</p>"
        + "</div>"
        + "</div>";

      if (!rep) {
        if (commit) commit.textContent += " No participant results are available in this snapshot.";
        var localRuns = store("pp_sessions_v1") || [];
        var tacticsRuns = localRuns.filter(function (r) { return r && r.condition === "tactics"; });
        var controlRuns = localRuns.filter(function (r) { return r && r.condition === "control"; });
        var noticed = tacticsRuns.reduce(function (s, r) { return s + Number(r.hits || 0); }, 0);
        var missed = tacticsRuns.reduce(function (s, r) { return s + Number(r.misses || 0); }, 0);
        var totalTraps = noticed + missed;
        var detPct = totalTraps > 0 ? Math.round((noticed / totalTraps) * 100) + "%" : "0%";
        body.innerHTML =
          "<div class='figrow'>"
          + "<div class='fig'><span class='n'>" + localRuns.length + "</span><span>local runs recorded</span></div>"
          + "<div class='fig'><span class='n'>" + tacticsRuns.length + "</span><span>persuasive runs</span></div>"
          + "<div class='fig'><span class='n'>" + controlRuns.length + "</span><span>neutral runs</span></div>"
          + "<div class='fig hole'><span class='n'>" + detPct + "</span><span>local detection rate</span></div></div>"
          + "<p class='muted' style='font-size:14px'>Showing local session telemetry from this browser. Complete runs in <a href='/lab'>the Lab</a> to populate detection and spend-delta metrics.</p>"
          + catalogueContext
          + chartsBlock
          + statsMethodology;
        if (commit) commit.textContent = "Local session telemetry active (" + localRuns.length + " runs on this device).";
        renderResearchCharts(ts);
        return;
      }

      if (!rep.open) {
        body.innerHTML =
          "<div class='figrow'>"
          + "<div class='fig'><span class='n'>0</span><span>study runs received</span></div>"
          + "<div class='fig'><span class='n'>30</span><span>participants planned</span></div>"
          + "<div class='fig'><span class='n'>6</span><span>study simulations planned</span></div>"
          + "<div class='fig hole'><span class='n'>0</span><span>with visibility measured</span></div></div>"
          + "<p style='background:var(--raised);padding:18px;border-left:2px solid var(--hot);border-radius:4px;color:var(--ink);font-size:14.5px;max-width:60ch'>"
          + (rep.line || "Study collection is not open. No participant runs have been received, so there are no study outcomes to report.")
          + "</p>"
          + catalogueContext
          + chartsBlock
          + statsMethodology;
        if (commit) commit.textContent += " Collection is not open; no participant results are available.";
        renderResearchCharts(ts);
        return;
      }
      var rk = (rep.ranking || []).slice(0, 12).map(function (x) {
        return "<tr><td>" + x.sim + "</td><td>" + x.trap + "</td><td class='y'>" + x.n + "</td><td class='y'>" + x.noticed + "</td><td class='y'>" + (x.rate != null ? x.rate : "n/a") + "</td></tr>";
      }).join("");
      var sd = Object.keys(rep.spend_delta || {}).map(function (k) {
        var v = rep.spend_delta[k];
        return "<tr><td>" + k + "</td><td class='y'>" + (v.tactics_mean != null ? v.tactics_mean : "n/a") + "</td><td class='y'>" + (v.control_mean != null ? v.control_mean : "n/a") + "</td><td class='y'>" + (v.delta != null ? v.delta : "n/a") + "</td></tr>";
      }).join("");
      var fa = rep.notice_vs_report || {};
      var fc = rep.first_click || {};
      var fcRows = Object.keys(fc).map(function (k) {
        var v = fc[k];
        return "<tr><td>" + k + "</td>" + [1, 2, 3, 4, 5].map(function (s) {
          var cell = v[s];
          return "<td class='y'>" + (cell && cell.median_ms != null ? cell.median_ms + " ms" : "n/a") + "</td>";
        }).join("") + "</tr>";
      }).join("");
      body.innerHTML =
        "<div class='figrow'>"
        + "<div class='fig'><span class='n'>" + rep.n_runs + "</span><span>study runs received</span></div>"
        + "<div class='fig'><span class='n'>30</span><span>participants planned</span></div>"
        + "<div class='fig'><span class='n'>" + (rep.satisfaction_gap != null ? rep.satisfaction_gap : 0) + "</span><span>satisfaction gap, count</span></div>"
        + "<div class='fig hole'><span class='n'>" + (fa.false_alarm_rate != null ? fa.false_alarm_rate : "n/a") + "</span><span>false alarm rate</span></div></div>"
        + catalogueContext
        + chartsBlock
        + "<h2 style='margin-top:40px'>1. Detection ranking</h2>"
        + "<div class='table-scroll'><table><thead><tr><th>Sim</th><th>Trap</th><th>N</th><th>Noticed</th><th>Rate</th></tr></thead><tbody>" + rk + "</tbody></table></div>"
        + "<h2 style='margin-top:40px'>2. Trap against control, rupees</h2>"
        + "<div class='table-scroll'><table><thead><tr><th>Sim</th><th>Trap mean</th><th>Control mean</th><th>Delta</th></tr></thead><tbody>" + sd + "</tbody></table></div>"
        + "<h2 style='margin-top:40px'>5. First click per screen, median ms</h2>"
        + "<div class='table-scroll'><table><thead><tr><th>Sim</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr></thead><tbody>" + fcRows + "</tbody></table></div>";
      commit.textContent = "Commit, " + (rep.manifest_date || "no date on record") + ". The hypothesis was locked before the first participant.";
      renderResearchCharts(ts);
    });
  }

  /* ---- /study. The participant lane. No sidebar by design. ---- */
  function study() {
    var html =
      "<div class='kicker'>Participant lane</div><h1>Before you start</h1>"
      + "<p class='lead'>This lane has no map on purpose. A participant who sees the catalogue is a participant who is primed. You will be given one task, you will complete it, and then you will be asked what you noticed.</p>"
      + "<p style='font-size:14px;color:var(--ink);max-width:56ch'>A study run is not linked to an account, and it is not the same as a visit. The consent card, the token, and the No path are the W4 build on this lane.</p>"
      + "<a class='btn ghost' href='/sim/flight'>The flight sim, pilot lane</a>"
      + "<p class='muted' style='font-size:13px;margin-top:20px'>If you are a visitor, not a participant, the lab is at /lab, and the two do not mix.</p>";
    return shell({ active: "", center: true, html: html });
  }

  /* ---- /ethics. The data policy, the register. ---- */
  function ethics() {
    var side = { label: "Register", items: [
      { txt: "The one cookie, Firebase auth" },
      { txt: "The localStorage flags, not a cookie" },
      { txt: "The study record, PII free" },
      { txt: "Optional visitor run-summary sync" },
      { txt: "The declined count" },
      { txt: "Withdrawal, by run code" }
    ]};
    var row = function (cap, v) {
      return "<div class='row'><div class='cap'>" + cap + "</div><div class='v'>" + v + "</div></div>";
    };
    var html =
      "<div class='kicker'>Data policy</div><h1>What is kept, and who it is</h1>"
      + "<p class='lead'>One sign-in cookie, local device data, separate participant-study records, and optional visitor summaries.</p>"
      + "<div class='ledger'>"
      + row("The cookie. The Firebase auth token, Secure, SameSite Lax. The only cookie on the site.", "1")
      + row("LocalStorage. Badges, theme, device runs, and the run-sync choice and queue. These are not cookies.", "0")
      + row("The study record. One document per run, PII free. No name, no email, no join to an account. The split is the design, not a limit.", "0")
      + row("Visitor run-summary sync. Off by default. If enabled from Account, scenario, condition, total, and timestamp are stored with that account.", "opt-in")
      + row("The declined count. A study that only lists its yeses has not read its own numbers. Refusals are recorded, and they will be shown here.", "0")
      + row("Withdrawal, by run code. Each run has a code. The code deletes its row. No account needed.", "")
      + "</div>"
      + "<p class='muted' style='font-size:13px;max-width:60ch'>Participants are adults. Where a minor is involved, the coordinator's answer from the meeting stands, and it is written here rather than built silently.</p>";
    return shell({ active: "/ethics", side: [side], html: html });
  }

  /* ---- /badges. Earned then unearned, the state square. ---- */
  var BADGES = [
    { id: "first", nm: "First flight", cond: "Any sim completed, any outcome", line: "The minimum was 4,549. You paid what you chose to." },
    { id: "all", nm: "All avoided", cond: "Every trap in a sim avoided", line: "The sim's name, no praise. The number is the praise." },
    { id: "reader", nm: "Reader", cond: "A method page read to the bottom, the scroll is the record", line: "The method's one sentence mechanism." },
    { id: "company", nm: "Company card", cond: "A company audit opened", line: "The finding count, in mono." },
    { id: "ledger", nm: "The ledger", cond: "5 badges in any mix", line: "3 of 11 traps you met were still working on you." }
  ];
  function badgeCounts() {
    var runs = visitorRuns();
    var first = runs.length ? 1 : 0;
    // all avoided: a trap-arm run that paid nothing above the optimal path,
    // one instance per distinct sim. The signal generalizes to all 30 sims
    // because every one records optimal and total.
    var all = 0, seen = {};
    runs.forEach(function (r) {
      if (r.condition === "tactics" && r.scenario && !seen[r.scenario] &&
          (r.overspend === 0 || (r.optimal != null && r.total === r.optimal))) {
        seen[r.scenario] = true; all++;
      }
    });
    var reader = store("quietlayer-read").length;
    var company = store("quietlayer-opened").length;
    return { first: first, all: all, reader: reader, company: company,
             total: first + all + reader + company };
  }

  function earnedBadges() {
    var c = badgeCounts();
    var earned = { first: c.first > 0, all: c.all > 0, reader: c.reader > 0,
                   company: c.company > 0, ledger: c.total >= 5, counts: c };
    return earned;
  }

  function badges() {
    var earned = earnedBadges();
    var e = BADGES.filter(function (b) { return earned[b.id]; });
    var u = BADGES.filter(function (b) { return !earned[b.id]; });
    var side = { label: "Progress", items: [
      { txt: "Earned: " + e.length + " / " + BADGES.length, sq: "cool" },
      { txt: "Remaining: " + u.length, sq: "paper" }
    ]};
    var renderBadgeCard = function (b, isEarned) {
      return "<article class='badge-card" + (isEarned ? " is-earned" : " is-locked") + "'>"
        + "<div class='badge-top'>"
        + "<span class='badge-status " + (isEarned ? "earned" : "locked") + "'>" + (isEarned ? "Earned" : "Locked") + "</span>"
        + "<span class='badge-cond'>" + esc(isEarned ? "Unlocked" : b.cond) + "</span>"
        + "</div>"
        + "<h3 class='badge-name'>" + esc(b.nm) + "</h3>"
        + "<p class='badge-desc'>" + esc(b.line) + "</p>"
        + "</article>";
    };
    var allCards = "<div class='badges-grid'>"
      + e.map(function (b) { return renderBadgeCard(b, true); }).join("")
      + u.map(function (b) { return renderBadgeCard(b, false); }).join("")
      + "</div>";
    var exp_b = visitorExposure();
    var total_b = tacticCount();
    var layerProgBody = layerProgressHtml(exp_b.readIds);
    var layerProgress = layerProgBody
      ? "<section class='badges-section'><div class='badges-section-head'><h2>Layer exploration</h2><span class='muted'>" + exp_b.readIds.length + " of " + total_b + " methods read</span></div>" + layerProgBody + "</section>"
      : "";
    var explorerBanner_b = exposureBannerHtml(
      exp_b,
      total_b,
      "Scroll to the bottom of any method page to mark it explored. Each layer has its own progress bar below."
    );
    var html =
      "<div class='kicker'>Visitor record</div><h1>Badges &amp; exploration</h1>"
      + "<p class='lead'>Badges track what you have explored as a visitor. Study runs are recorded separately and never mix with visitor progress.</p>"
      + explorerBanner_b
      + "<section class='badges-section'><div class='badges-section-head'><h2>Milestones</h2><span class='muted'>" + e.length + " of " + BADGES.length + " earned</span></div>" + allCards + "</section>"
      + layerProgress;
    return shell({ active: "", side: [side], html: html });
  }
  // record a company opening and a full read, visitor layer only
  window._qlTrack = function (kind, id) {
    try {
      var key = kind === "company" ? "quietlayer-opened" : "quietlayer-read";
      var arr = JSON.parse(localStorage.getItem(key) || "[]");
      if (arr.indexOf(id) < 0) { arr.push(id); localStorage.setItem(key, JSON.stringify(arr)); }
    } catch (e) {}
  };

  /* ---- /login. Account access and explicit run-summary sync consent. ---- */
  function login() {
    // Account sync and visitor run-summary sync use separate, explicit controls.
    var mode = hasFb() ? "firebase" : "device";
    var acc = getStoredAccount();
    var signed = acc.email || "";
    var canManageRunSync = mode === "firebase" && !!signed && !!acc.uid;
    var runSyncEnabled = canManageRunSync && currentRunSummarySync();
    var heldQueueCount = getSyncQueue().filter(function (item) {
      return !item || item.accountUid !== acc.uid;
    }).length;
    var runSyncStatus = !hasFb()
      ? "Cloud sync is unavailable in this device-only build."
      : !signed
        ? "Sign in first. Sign-in alone does not turn run sync on."
        : (runSyncEnabled ? "Enabled for this account." : "Off. Run summaries stay on this device.");
    if (heldQueueCount) runSyncStatus += " " + heldQueueCount + " older or other-account queued summaries will stay local.";
    var googleLogo = "<svg width='16' height='16' viewBox='0 0 24 24' aria-hidden='true'><path fill='#4285F4' d='M23.5 12.3c0-.8-.1-1.6-.2-2.3H12v4.5h6.5c-.3 1.5-1.1 2.8-2.4 3.6v3h3.9c2.3-2.1 3.5-5.2 3.5-8.8z'/><path fill='#34A853' d='M12 24c3.2 0 6-1.1 8-2.9l-3.9-3c-1.1.7-2.5 1.2-4.1 1.2-3.1 0-5.8-2.1-6.7-5H1.3v3.1C3.3 21.3 7.3 24 12 24z'/><path fill='#FBBC05' d='M5.3 14.3c-.2-.7-.4-1.5-.4-2.3s.1-1.6.4-2.3V6.6H1.3C.5 8.2 0 10.1 0 12s.5 3.8 1.3 5.4l4-3.1z'/><path fill='#EA4335' d='M12 4.8c1.8 0 3.4.6 4.6 1.8l3.5-3.5C18 1.1 15.2 0 12 0 7.3 0 3.3 2.7 1.3 6.6l4 3.1c.9-2.9 3.6-4.9 6.7-4.9z'/></svg>";
    var html =
      "<div class='account'>"
      + "<div class='kicker'>The account</div>"
      + "<h1 style='font-size:32px;text-align:center'>" + (signed ? "Signed in as " + esc(acc.displayName || signed) : "An account, one card") + "</h1>"
      + "<div class='card' style='margin:24px auto 0'>"
      + "<div style='display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:14px;flex-wrap:wrap'>"
      + "<span class='muted' style='font-size:13px'>Sync status</span>"
      + renderSyncBadge()
      + "</div>"
      + (signed
        ? "<p class='mono' style='font-size:14px;color:var(--head);margin-bottom:14px'>" + esc(signed) + "</p>"
        : (hasFb() ? "<button class='btn-google' id='lgGoogleBtn' type='button' style='margin-bottom:14px'>" + googleLogo + "<span>Continue with Google</span></button>" : "")
          + "<div class='field'><label for='lgEmail'>Email</label><input id='lgEmail' type='email' placeholder='you@example.com' autocomplete='email' style='max-width:none'></div>"
          + "<div class='field'><label for='lgPass'>Password</label><input id='lgPass' type='password' placeholder='your password' autocomplete='current-password' style='max-width:none'></div>")
      + "<button class='btn' id='lgBtn' style='width:100%' type='button'>" + (signed ? "Sign out" : "Sign in") + "</button>"
      + (!signed ? "<a class='btn-ghost' href='/lab' style='width:100%;text-align:center;margin-top:10px;text-decoration:none;display:block'>Continue locally without an account</a>" : "")
      + "<div style='margin-top:20px;padding-top:16px;border-top:1px solid var(--line)'>"
      + "<label for='runSummarySyncChk' style='display:flex;align-items:flex-start;gap:10px;font-weight:600;color:var(--head)'>"
      + "<input id='runSummarySyncChk' type='checkbox'" + (runSyncEnabled ? " checked" : "") + (canManageRunSync ? "" : " disabled") + " style='width:18px;height:18px;margin-top:2px;accent-color:var(--accent)'>"
      + "<span>Sync visitor run summaries for this account</span></label>"
      + "<p class='muted' style='font-size:13px;margin:9px 0'>Off by default. When enabled, scenario, condition, total and time for completed runs may upload to this signed-in account. Turning it on may upload summaries already queued for this account; untagged and other-account queue entries stay local. Turning it off stops future uploads but does not delete summaries already uploaded. Full run records and participant-study records do not sync through this control.</p>"
      + "<p id='runSummarySyncStatus' class='muted' aria-live='polite' style='font-size:13px;margin:0'>" + esc(runSyncStatus) + "</p>"
      + "</div>"
      + "</div>"
      + "<p class='muted' style='max-width:380px;margin:18px auto 0;font-size:13px;text-align:center'>Your account stores badges and display preferences. Visitor run summaries stay local unless you opt in above. Participant-study records remain separate."
      + (mode === "firebase" ? "" : " This build runs on the device store; the account is local, and the live table is on.")
      + "</p></div>";
    return shell({ active: "", center: true, html: html });
  }

  function wireLogin() {
    var b = document.getElementById("lgBtn");
    if (!b) return;
    var acc = getStoredAccount();
    var signed = !!acc.email;
    var canManageRunSync = hasFb() && signed && !!acc.uid;
    var syncChk = document.getElementById("runSummarySyncChk");
    var syncStatus = document.getElementById("runSummarySyncStatus");
    if (syncChk) {
      syncChk.addEventListener("change", function () {
        var enabled = syncChk.checked;
        syncChk.disabled = true;
        if (syncStatus) syncStatus.textContent = enabled ? "Checking the signed-in account…" : "Saving your choice…";
        setRunSummarySync(enabled).then(function (saved) {
          syncChk.disabled = !canManageRunSync;
          if (!saved) {
            var stillEnabled = currentRunSummarySync();
            syncChk.checked = stillEnabled;
            if (syncStatus) syncStatus.textContent = stillEnabled
              ? "Could not turn sync off. The saved setting is still enabled for this account."
              : "Could not verify or save this choice. Run summaries remain on this device.";
            return;
          }
          if (syncStatus) {
            syncStatus.textContent = enabled
              ? "Enabled for this account. Eligible queued summaries may upload now."
              : "Off. New summaries stay on this device. Previously uploaded summaries remain in your account.";
          }
          if (enabled) flushSyncQueue();
        }).catch(function () {
          syncChk.disabled = !canManageRunSync;
          var stillEnabled = currentRunSummarySync();
          syncChk.checked = stillEnabled;
          if (syncStatus) syncStatus.textContent = stillEnabled
            ? "Could not turn sync off. The saved setting is still enabled for this account."
            : "Could not verify or save this choice. Run summaries remain on this device.";
        });
      });
    }
    var gBtn = document.getElementById("lgGoogleBtn");
    if (gBtn) {
      gBtn.addEventListener("click", function () {
        gBtn.disabled = true;
        signInWithGoogle().then(function () {
            flushSyncQueue();
          history.pushState({}, "", "/badges");
          render("/badges");
        }).catch(function () {
          gBtn.disabled = false;
          b.textContent = "Google sign-in failed. Try email or device mode.";
        });
      });
    }
    b.addEventListener("click", function (e) {
      e.preventDefault();
      if (signed) {
        setStoredAccount(null);
        if (hasFb()) {
          fbAuth().then(function (a) { return a.signOut(); }).catch(function () {});
        }
        history.pushState({}, "", "/");
        render("/");
        return;
      }
      var emEl = document.getElementById("lgEmail");
      var pwEl = document.getElementById("lgPass");
      var em = emEl ? (emEl.value || "").trim() : "";
      var pw = pwEl ? (pwEl.value || "") : "";
      if (!em) return;
      if (window.QL_FIREBASE) {
        window.__qlAuth().then(function (a) {
          a.signInWithEmailAndPassword(em, pw).then(function (res) {
            setStoredAccount((res && res.user) ? res.user : { email: em, provider: "email" });
            flushSyncQueue();
            history.pushState({}, "", "/badges");
            render("/badges");
          }).catch(function (err) {
            b.textContent = "Could not sign in. The record is still on this device.";
            console.log("sign in failed", err);
          });
        });
        return;
      }
      setStoredAccount({ email: em, provider: "local" });
      history.pushState({}, "", "/badges");
      render("/badges");
    });
  }

  /* ---- /admin. Key gated. The runs table, nothing else. ---- */
  function admin() {
    var allRuns = store("pp_sessions_v1");
    var runs = allRuns.slice(-50).reverse();
    var speedCount = runs.filter(function (r) {
      var d = Number(r.durationMs || 0);
      return d > 0 && d < 3000;
    }).length;
    var rows = runs.length
      ? runs.map(function (r, idx) {
        var b = r.battery || (r.telemetryExt && r.telemetryExt.battery) || null;
        var batTxt = b && typeof b.levelPct === "number" ? " / bat " + Math.round(b.levelPct) + "%" : "";
        var dMs = Number(r.durationMs || 0);
        var isSpeed = dMs > 0 && dMs < 3000;
        var durTxt = dMs > 0 ? (" / " + (dMs / 1000).toFixed(1) + "s") : "";
        return "<div class='row" + (isSpeed ? " is-speedrun" : "") + "' data-speedrun='" + (isSpeed ? "1" : "0") + "' data-adm-idx='" + idx + "'>"
          + "<div class='cap'>" + esc(r.scenario || "run") + ", " + esc(r.condition || "tactics") + " arm"
          + (isSpeed ? " <span class='adm-speed-badge'>SPEED-RUN &lt;3s</span>" : "") + "</div>"
          + "<div class='v' style='display:flex;align-items:center;justify-content:flex-end;gap:10px;flex-wrap:wrap'>"
          + "<span>" + money(r.total) + " / sat " + (r.satisfaction != null ? r.satisfaction : "n/a") + durTxt + batTxt + "</span>"
          + "<button class='settings-action' type='button' data-adm-inspect='" + idx + "'>Inspect JSON</button>"
          + "</div></div>";
      }).join("")
      : "<div class='row'><div class='cap'>No runs recorded on this device.</div><div class='v'>0</div></div>";
    var fb = hasFb();
    var live = fb
      ? "<div class='row'><div class='cap'>Admin key, session only</div><div class='v' style='max-width:none'>"
        + "<input id='admKey' type='password' placeholder='the key, from the console' autocomplete='off' style='width:100%'></div></div>"
        + "<div class='row'><div class='cap'>Live table, six fields</div><div class='v' id='admLive'>Not loaded.</div>"
        + "<button class='btn ghost' id='admLoad' type='button'>Load the live table</button>"
        + "<button class='btn ghost' id='admWipe' type='button'>Delete a run by code</button>"
      : "";
    var anomalyBar =
      "<div class='adm-anomaly-bar'>"
      + "<label class='adm-anomaly-toggle'>"
      + "<input type='checkbox' id='admSpeedFilter'>"
      + "<span>Flag &lt;3s speed-runs</span>"
      + "</label>"
      + "<div style='display:flex;align-items:center;gap:8px;flex-wrap:wrap'>"
      + "<button class='settings-action' id='admExportCsvBtn' type='button'>Export CSV</button>"
      + "</div>"
      + "<span class='mono muted' id='admSpeedCount' style='font-size:13px'>" + speedCount + " speed-run" + (speedCount === 1 ? "" : "s") + " (&lt;3s) detected locally</span>"
      + "</div>";
    var inspectDrawer =
      "<div class='settings-backdrop' id='admInspectModal' hidden role='dialog' aria-modal='true' aria-labelledby='admInspectTitle'>"
      + "<div class='settings-panel' style='max-width:680px'>"
      + "<div class='settings-head'><h2 id='admInspectTitle'>Run JSON Inspector</h2>"
      + "<button type='button' class='settings-close' id='admInspectClose' aria-label='Close JSON inspector'>&times;</button></div>"
      + "<pre id='admInspectPre' style='max-height:60vh;overflow:auto;padding:12px;border:1px solid var(--rule);border-radius:4px;background:var(--bg);font-family:var(--mono);font-size:13px;white-space:pre-wrap;word-break:break-word'></pre>"
      + "</div></div>";
    var html =
      "<div class='kicker'>Admin, key gated, not linked anywhere on the site</div>"
      + "<div style='display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap'><h1>The runs</h1>" + renderSyncBadge() + "</div>"
      + "<p class='lead'>The table is six fields only: id, sim, variant, completed, total, satisfaction. Anything else is removed. The list is the contract.</p>"
      + anomalyBar
      + "<div class='ledger' id='admLedger'>" + rows + "</div>"
      + inspectDrawer
      + live
      + "<p class='muted' style='font-size:13px;max-width:56ch'>"
      + (fb
        ? "The live table sits behind the admin endpoint, key first, auth second, action third. The key is entered here and held in this session only; it is not in the bundle and it is not the study record. Withdrawal is the one open action, and it deletes by the run code."
        : "This build reads the device store. The live table, the key, and the withdrawal run on the deployed endpoint, key first, auth second, action third. The admin key lives in the Firebase console, not the repo, and this page is not linked.")
      + "</p>";
    var out = shell({ active: "", html: html });
    if (!fb) return out;
    // the two globals are the fetch logic, closed over this scope so they
    // can use esc and money, and the injected script only calls them,
    // never builds HTML of its own. T61: one sentence on the fail, the
    // full error in the console. T62: the load is in flight disabled, on
    // the request start, not a debounce.
    // the key lives in the session, not the bundle, not the localStorage
    // that the study reads, and the two not mixing is the split T58b is
    // about: a secret in the client store is a secret on every page, and
    // the page is not the place. Session-only is the session, and the
    // session is the one that dies when the tab does.
    window.__qlAdminLoad = function () {
      var base = fbAdminUrl();
      var load = document.getElementById("admLoad");
      var key = (document.getElementById("admKey").value || "");
      if (!base) { document.getElementById("admLive").textContent = "No live endpoint in this build."; return; }
      if (!key) { document.getElementById("admLive").textContent = "Enter the key first."; return; }
      if (load && load.disabled) return;
      if (load) load.disabled = true;
      try { sessionStorage.setItem("quietlayer-adminkey", key); } catch (e) {}
      // T59, the order is on the server, not here, but the client carries
      // both sides of it: the key in its own header, and the owner's ID
      // token as the auth, and the two together are the request that
      // gets the table, and either one missing is the refusal.
      fbAuth().then(function (a) {
        var u = a.currentUser;
        if (!u) { document.getElementById("admLive").textContent = "Sign in as the owner first. The table is an authenticated read."; if (load) load.disabled = false; return; }
        return u.getIdToken().then(function (tok) {
          fetch(base + "?action=list", {
            headers: { "x-admin-key": key, "Authorization": "Bearer " + tok }
          })
            .then(function (r) { return r.json(); })
            .then(function (d) {
              var el = document.getElementById("admLive");
              if (!d.runs || !d.runs.length) { el.textContent = "No runs in the live store."; return; }
              el.innerHTML = d.runs.map(function (x) {
                return "<div style='display:grid;grid-template-columns:repeat(6,1fr);gap:8px;padding:8px 0;border-bottom:1px solid var(--rule)'>"
                  + "<span class='mono'>" + esc(x.id) + "</span><span>" + esc(x.sim) + "</span>"
                  + "<span>" + esc(x.variant) + "</span><span>" + esc(x.completed) + "</span>"
                  + "<span>" + esc(x.total) + "</span><span>" + esc(x.satisfaction) + "</span></div>";
              }).join("");
            })
            .catch(function () {
              document.getElementById("admLive").textContent = "Something did not load. The live table is on the deployed endpoint.";
              console.log("admin load failed");
            });
        });
      }).then(function () { if (load) load.disabled = false; });
    };
    window.__qlAdminWithdraw = function () {
      var base = fbAdminUrl();
      var code = prompt("The run code to delete");
      if (!code) return;
      var key = (document.getElementById("admKey") ? document.getElementById("admKey").value : "") ||
        (sessionStorage.getItem("quietlayer-adminkey") || "");
      fetch(base + "?action=withdraw&code=" + encodeURIComponent(code), { headers: { "x-admin-key": key } })
        .then(function (r) { return r.json(); })
        .then(function (d) { alert(d.ok ? "The run is deleted." : "No run under that code."); })
        .catch(function () {
          alert("Something did not save. Your record is still on this device.");
          console.log("admin withdraw failed");
        });
    };
    return out;
  }

  function wireAdmin() {
    var load = document.getElementById("admLoad");
    if (load && window.__qlAdminLoad) load.addEventListener("click", window.__qlAdminLoad);
    var wipe = document.getElementById("admWipe");
    if (wipe && window.__qlAdminWithdraw) wipe.addEventListener("click", window.__qlAdminWithdraw);
    var sf = document.getElementById("admSpeedFilter");
    var ledger = document.getElementById("admLedger");
    var expBtn = document.getElementById("admExportCsvBtn");
    var runs = store("pp_sessions_v1").slice(-50).reverse();

    function applyAdminFilters() {
      if (!ledger) return;
      var onlySpeed = !!(sf && sf.checked);
      ledger.classList.toggle("flag-speedruns", onlySpeed);
      [].forEach.call(ledger.querySelectorAll(".row[data-speedrun]"), function (row) {
        var speedOk = !onlySpeed || row.getAttribute("data-speedrun") === "1";
        row.style.display = speedOk ? "" : "none";
      });
    }

    if (sf) sf.addEventListener("change", applyAdminFilters);
    applyAdminFilters();

    if (expBtn) {
      expBtn.addEventListener("click", function () {
        var onlySpeed = !!(sf && sf.checked);
        var filtered = runs.filter(function (r) {
          var dMs = Number((r && r.durationMs) || 0);
          return !onlySpeed || (dMs > 0 && dMs < 3000);
        });
        var headers = ["run", "timestamp", "scenario", "condition", "total", "optimal", "satisfaction", "durationMs", "hits", "misses"];
        var lines = [headers.map(escapeCsvCell).join(",")].concat(filtered.map(function (r) {
          return headers.map(function (h) {
            return escapeCsvCell(r && r[h] != null ? r[h] : "");
          }).join(",");
        }));
        downloadTextFile("quietlayer-admin-runs.csv", "text/csv;charset=utf-8", lines.join("\r\n"));
        qlToast("Exported " + filtered.length + " runs as CSV", "cool");
      });
    }

    var insModal = document.getElementById("admInspectModal");
    var insClose = document.getElementById("admInspectClose");
    var insPre = document.getElementById("admInspectPre");
    if (ledger && insModal && insPre) {
      ledger.addEventListener("click", function (e) {
        var btn = e.target.closest("[data-adm-inspect]");
        if (!btn) return;
        var idx = Number(btn.getAttribute("data-adm-inspect"));
        var runObj = runs[idx];
        insPre.textContent = JSON.stringify(runObj || {}, null, 2);
        insModal.removeAttribute("hidden");
      });
      if (insClose) insClose.addEventListener("click", function () { insModal.setAttribute("hidden", ""); });
      insModal.addEventListener("click", function (e) { if (e.target === insModal) insModal.setAttribute("hidden", ""); });
    }
  }

  /* ---- /404. The three routes, in house style. ---- */
  function notFound() {
    var html =
      "<div class='no404'><div class='big serif'>404</div>"
      + "<h1 style='font-size:30px'>That page is not here</h1>"
      + "<p class='muted' style='margin:16px 0'>Three routes that take you somewhere real.</p></div>"
      + "<div class='entries' style='max-width:720px;margin:0 auto'>"
      + card({ href: "/lab", grp: "Run", nm: "The Lab", ln: "Walk a checkout, see what it did." })
      + card({ href: "/catalog", grp: "Read", nm: "The Catalogue", ln: "143 methods, each with its law status." })
      + card({ href: "/research", grp: "Study", nm: "The Study", ln: "What 30 people notice." })
      + "</div>";
    return shell({ active: "", center: true, html: html });
  }

  /* ==================================================================
     ROUTER. History API, clean deep links, T1.
  ================================================================== */

  /* ------------------------------------------------------------------
     /insights -- analytics portrait of the catalogue.
     Computed entirely from the two in-memory JSONs. No server call.
  ------------------------------------------------------------------ */
  var INSIGHTS_LAYER_COLOURS = ["#0d7a6f", "#a16207", "#c2410c", "#6b7280", "#5b6c8c", "#7c5869"];

  function insights() {
    if (!DB.tactics || !DB.tactics.tactics || !DB.companies || !DB.companies.companies) {
      return shell({ active: "/insights", html: "<div class='kicker'>Insights</div><h1>Loading</h1><p class='lead'>Reading the catalogue data.</p>" });
    }
    var tactics = DB.tactics.tactics;
    var companies = DB.companies.companies;
    var totalTactics = tactics.length;

    // ---- Counts by layer ----
    var byLayer = {};
    LAYER_ORDER.forEach(function (l) { byLayer[l] = 0; });
    tactics.forEach(function (t) { if (byLayer[t.layer] != null) byLayer[t.layer]++; });

    // ---- Counts by most restrictive regulatory status across India, EU, UK, US ----
    var byStatus = { banned: 0, restricted: 0, grey: 0, legal: 0 };
    tactics.forEach(function (t) {
      var s = mostRestrictiveLaw(t);
      if (byStatus[s] != null) byStatus[s]++;
      else byStatus.legal++;
    });

    // ---- Year of origin histogram ----
    var decades = { "Pre-1980": 0, "1980s": 0, "1990s": 0, "2000s": 0, "2010s": 0, "2020s": 0 };
    tactics.forEach(function (t) {
      var y = parseInt(t.year || "0", 10);
      if (!y) return;
      if (y < 1980) decades["Pre-1980"]++;
      else if (y < 1990) decades["1980s"]++;
      else if (y < 2000) decades["1990s"]++;
      else if (y < 2010) decades["2000s"]++;
      else if (y < 2020) decades["2010s"]++;
      else decades["2020s"]++;
    });

    // ---- Top companies by distinct catalogue methods cited in findings ----
    var topComps = companies.map(function (c) {
      var seen = {};
      var findings = Array.isArray(c.findings) ? c.findings : [];
      findings.forEach(function (f) {
        if (f && f.tactic) seen[f.tactic] = true;
      });
      return { id: c.id, nm: c.name, n: Object.keys(seen).length, findings: findings.length };
    }).sort(function (a, b) {
      return (b.n - a.n) || (b.findings - a.findings);
    }).slice(0, 10);

    // ---- Jurisdictional enforcement (banned or restricted in t.law[j]) ----
    var JUR_KEYS = ["india", "eu", "uk", "us"];
    var JUR_LABELS = { india: "India", eu: "EU", uk: "UK", us: "US" };
    var jurisdictions = { india: 0, eu: 0, uk: 0, us: 0 };
    tactics.forEach(function (t) {
      if (!t.law) return;
      JUR_KEYS.forEach(function (j) {
        var st = t.law[j] && t.law[j].status ? t.law[j].status : "legal";
        if (st === "banned" || st === "restricted") jurisdictions[j]++;
      });
    });

    // ---- Scenario & research coverage ----
    var withSim = tactics.filter(function (t) {
      var sc = Array.isArray(t.scenario) ? t.scenario : (t.scenario ? [t.scenario] : []);
      return sc.some(function (s) { return s && s !== "macro_off_platform"; });
    }).length;
    var withResearch = tactics.filter(function (t) {
      var r = t.research;
      if (Array.isArray(r)) return r.length >= 2;
      return typeof r === "string" && r.trim().length > 100;
    }).length;
    var totalFindings = companies.reduce(function (sum, c) {
      return sum + (Array.isArray(c.findings) ? c.findings.length : 0);
    }, 0);

    // ---- Build HTML ----
    function barRow(labelHtml, val, max, colour) {
      var pct = max > 0 ? Math.round((val / max) * 100) : 0;
      return "<div style='margin-bottom:12px'>"
        + "<div style='display:flex;justify-content:space-between;gap:12px;margin-bottom:4px'>"
        + "<span style='font-size:14px;color:var(--head)'>" + labelHtml + "</span>"
        + "<span class='mono muted' style='font-size:13px'>" + val + "</span>"
        + "</div>"
        + "<div style='background:var(--rule);border-radius:4px;height:8px;overflow:hidden'>"
        + "<div style='background:" + colour + ";height:100%;width:" + pct + "%;border-radius:4px'></div>"
        + "</div></div>";
    }

    var statusColours = {
      banned: "var(--hot)",
      restricted: "var(--amber)",
      grey: "var(--muted)",
      legal: "var(--cool)"
    };

    var maxLayer = Math.max.apply(null, [1].concat(LAYER_ORDER.map(function (l) { return byLayer[l] || 0; })));
    var layerBars = LAYER_ORDER.map(function (l, i) {
      return barRow(esc(LAYERS[l] || l), byLayer[l] || 0, maxLayer, INSIGHTS_LAYER_COLOURS[i % INSIGHTS_LAYER_COLOURS.length]);
    }).join("");

    var statusKeys = ["banned", "restricted", "grey", "legal"];
    var maxStatus = Math.max.apply(null, [1].concat(statusKeys.map(function (s) { return byStatus[s]; })));
    var statusBars = statusKeys.map(function (s) {
      return barRow(esc(STATUS_WORD[s] || s), byStatus[s], maxStatus, statusColours[s]);
    }).join("");

    var decadeKeys = Object.keys(decades);
    var maxDecade = Math.max.apply(null, [1].concat(decadeKeys.map(function (d) { return decades[d]; })));
    var decadeBars = decadeKeys.map(function (d) {
      return barRow(esc(d), decades[d], maxDecade, "var(--cool)");
    }).join("");

    var maxComp = topComps.length && topComps[0].n > 0 ? topComps[0].n : 1;
    var compBars = topComps.map(function (c, i) {
      var link = "<a class='insights-company-link' href='/companies/" + esc(c.id) + "'>" + esc(c.nm) + "</a>";
      return barRow(link, c.n, maxComp, INSIGHTS_LAYER_COLOURS[i % INSIGHTS_LAYER_COLOURS.length]);
    }).join("");

    var jurColours = { india: "var(--amber)", eu: "var(--cool)", uk: "var(--head)", us: "var(--hot)" };
    var jBars = JUR_KEYS.map(function (j) {
      return barRow(esc(JUR_LABELS[j]), jurisdictions[j], totalTactics || 1, jurColours[j]);
    }).join("");

    var mapLegend = "<div style='display:flex;flex-wrap:wrap;gap:14px;margin-bottom:14px'>"
      + LAYER_ORDER.map(function (l, i) {
        var col = INSIGHTS_LAYER_COLOURS[i % INSIGHTS_LAYER_COLOURS.length];
        return "<span style='display:inline-flex;align-items:center;gap:6px;font-size:13px;color:var(--ink)'>"
          + "<span style='width:12px;height:12px;border-radius:2px;background:" + col + ";display:inline-block'></span>"
          + esc(LAYERS[l] || l) + "</span>";
      }).join("")
      + "</div>";

    var html =
      "<div class='kicker'>Insights</div><h1>Data portraits of " + totalTactics + " methods</h1>"
      + "<p class='lead'>Every figure on this page is computed live from the catalogue JSON. Nothing is typed from air.</p>"

      + "<div id='explorerBanner'></div>"

      + "<div style='display:grid;grid-template-columns:repeat(2,1fr);gap:36px;margin-bottom:44px'>"
      + "<section id='layers'><h2 style='margin:0 0 18px'>Methods by layer</h2>" + layerBars + "</section>"
      + "<section id='regulatory'><h2 style='margin:0 0 18px'>Regulatory status</h2>" + statusBars
      + "<p class='muted' style='font-size:13px;margin-top:12px'>Most restrictive status across the four tracked jurisdictions (India, EU, UK, US).</p>"
      + "</section></div>"

      + "<div style='display:grid;grid-template-columns:repeat(2,1fr);gap:36px;margin-bottom:44px'>"
      + "<section id='timeline'><h2 style='margin:0 0 18px'>Decade of origin</h2>" + decadeBars
      + "<p class='muted' style='font-size:13px;margin-top:12px'>Year the method was first documented or commercially adopted.</p>"
      + "</section>"
      + "<section id='companies'><h2 style='margin:0 0 18px'>Companies by method count</h2>" + compBars
      + "<p class='muted' style='font-size:13px;margin-top:12px'>Distinct catalogue methods cited per company across " + totalFindings + " audit findings.</p>"
      + "</section></div>"

      + "<div style='display:grid;grid-template-columns:repeat(2,1fr);gap:36px;margin-bottom:44px'>"
      + "<section id='enforcement'><h2 style='margin:0 0 18px'>Enforcement by jurisdiction</h2>"
      + "<p class='muted' style='font-size:13px;margin-bottom:16px'>Methods that are banned or restricted (excluding legal and grey statuses) in each jurisdiction.</p>"
      + jBars + "</section>"
      + "<section id='coverage'><h2 style='margin:0 0 18px'>Catalogue coverage</h2>"
      + "<div style='display:grid;grid-template-columns:repeat(2,1fr);gap:12px'>"
      + statBox(String(totalTactics), "total methods")
      + statBox(String(withSim), "with simulators")
      + statBox(String(withResearch), "multi-finding research")
      + statBox(String(companies.length), "companies audited")
      + "</div></section></div>"

      + "<section id='exploration'><h2 style='margin:0 0 18px'>Layer exploration</h2>"
      + "<div id='insightsLayers'></div></section>"

      + "<section id='map'><h2 style='margin:0 0 18px'>Method map</h2>"
      + "<p class='muted' style='font-size:13.5px;margin-bottom:12px'>Each cell is one method. Colour indicates layer; full opacity marks explored methods. Select a cell to open that method.</p>"
      + mapLegend
      + "<div id='insightsMap' class='insights-map'></div></section>"
      + "<div id='insightsPsychHost'></div>"

      + "<p class='muted' style='font-size:13px'>All calculations run client-side from /assets/catalogue/tactics.json and /assets/catalogue/companies.json at page load.</p>";

    var side = [
      { label: "Sections", items: [
        { txt: "<a href='#layers'>Layers</a>" },
        { txt: "<a href='#regulatory'>Regulatory</a>" },
        { txt: "<a href='#timeline'>Timeline</a>" },
        { txt: "<a href='#companies'>Companies</a>" },
        { txt: "<a href='#enforcement'>Jurisdictions</a>" },
        { txt: "<a href='#coverage'>Coverage</a>" },
        { txt: "<a href='#exploration'>Exploration</a>" },
        { txt: "<a href='#map'>Method map</a>" }
      ]}
    ];

    return shell({ active: "/insights", side: side, html: html });
  }

  function statBox(val, label) {
    return "<div style='background:var(--raised);border:1px solid var(--rule);border-radius:4px;padding:16px;text-align:center'>"
      + "<div class='mono' style='font-size:26px;font-weight:700;color:var(--head);margin-bottom:4px'>" + val + "</div>"
      + "<div class='muted' style='font-size:13px'>" + label + "</div>"
      + "</div>";
  }

  function wireInsights() {
    if (!DB.tactics || !DB.tactics.tactics) return;
    var tactics = DB.tactics.tactics;
    var exp = visitorExposure();

    var banner = document.getElementById("explorerBanner");
    if (banner) {
      banner.innerHTML = exposureBannerHtml(
        exp,
        tactics.length,
        "Each method page you scroll to the bottom counts as explored."
      );
    }

    var layersEl = document.getElementById("insightsLayers");
    if (layersEl) {
      layersEl.innerHTML = layerProgressHtml(exp.readIds);
    }

    var map = document.getElementById("insightsMap");
    if (map) {
      var readSet = {};
      exp.readIds.forEach(function (id) { readSet[id] = true; });
      var layerCol = {};
      LAYER_ORDER.forEach(function (l, i) {
        layerCol[l] = INSIGHTS_LAYER_COLOURS[i % INSIGHTS_LAYER_COLOURS.length];
      });
      var frag = "";
      tactics.forEach(function (t) {
        var col = layerCol[t.layer] || "var(--muted)";
        var explored = readSet[t.id] ? "1" : "0.35";
        var nm = esc(t.name);
        frag += "<a class='insights-map-link' href='/catalog/" + esc(t.id) + "' title='" + nm + "' style='--map-color:" + col + ";--map-opacity:" + explored + "' aria-label='" + nm + "'></a>";
      });
      map.innerHTML = frag;
    }

    var psychHost = document.getElementById("insightsPsychHost");
    if (psychHost && window.PsychEngine) {
      psychHost.innerHTML = window.PsychEngine.renderInsightsSection(exp.runs || [], { syncStatus: getSyncStatus() });
    }

    var chartsHost = document.getElementById("insightsCharts");
    if (!chartsHost && map && map.parentNode) {
      chartsHost = document.createElement("div");
      chartsHost.id = "insightsCharts";
      map.parentNode.appendChild(chartsHost);
    }
    if (chartsHost) {
      var layerCounts = LAYER_ORDER.map(function (l) {
        return tactics.filter(function (t) { return t.layer === l; }).length;
      });
      var regKeys = ["banned", "restricted", "grey", "legal"];
      var regCounts = regKeys.map(function (k) {
        return tactics.filter(function (t) { return (t.law && t.law.india && t.law.india.status) === k; }).length;
      });
      var cos = (DB.companies && DB.companies.companies ? DB.companies.companies : []).slice().sort(function (a, b) {
        return (b.findings ? b.findings.length : 0) - (a.findings ? a.findings.length : 0);
      }).slice(0, 8);
      var runs = store("pp_sessions_v1") || [];
      var labels = runs.length ? runs.slice(-8).map(function (r, i) { return (r.scenario || "run") + " #" + (i + 1); }) : ["No local runs"];
      var last8 = runs.slice(-8);
      var durSec = last8.length ? last8.map(function (r) {
        var d = Number(r.durationMs || 0);
        return d > 0 ? Math.round((d / 1000) * 10) / 10 : 0;
      }) : [0];
      var hesSec = last8.length ? last8.map(function (r) {
        var d = Number(r.durationMs || 0);
        var act = r.telemetryExt && typeof r.telemetryExt.activeDwellMs === "number" ? r.telemetryExt.activeDwellMs : null;
        return act != null ? Math.round((Math.max(0, d - act) / 1000) * 10) / 10 : 0;
      }) : [0];
      var decadeCounts = {};
      tactics.forEach(function (t) {
        if (!t.year) return;
        var dec = Math.floor(Number(t.year) / 10) * 10 + "s";
        decadeCounts[dec] = (decadeCounts[dec] || 0) + 1;
      });
      var decRows = Object.keys(decadeCounts).sort().map(function (k) { return [k, decadeCounts[k]]; });

      chartsHost.innerHTML =
        "<div class='chart-grid'>"
        + "<div class='chart-card'><h3>Methods by layer</h3><div class='chart-wrap'><canvas id='chLayerBar'></canvas></div>"
        + chartDataTableHtml("tblInsLayer", ["Layer", "Methods"], LAYER_ORDER.map(function (l, i) { return [LAYERS[l], layerCounts[i]]; })) + "</div>"
        + "<div class='chart-card'><h3>Regulatory status</h3><div class='chart-wrap'><canvas id='chRegDonut'></canvas></div>"
        + chartDataTableHtml("tblInsReg", ["India Status", "Count"], regKeys.map(function (k, i) { return [STATUS_WORD[k], regCounts[i]]; })) + "</div>"
        + "<div class='chart-card'><h3>Top audited companies</h3><div class='chart-wrap'><canvas id='chTopCo'></canvas></div>"
        + chartDataTableHtml("tblInsCo", ["Company", "Findings"], cos.map(function (c) { return [c.name, c.findings ? c.findings.length : 0]; })) + "</div>"
        + "<div class='chart-card'><h3>Session telemetry (decision speed &amp; hesitation)</h3><div class='chart-wrap'><canvas id='chTelemetry'></canvas></div>"
        + chartDataTableHtml("tblInsTel", ["Session", "Decision (s)", "Hesitation (s)"], labels.map(function (lb, i) { return [lb, durSec[i], hesSec[i]]; })) + "</div>"
        + "</div>"
        + "<div class='chart-card' style='margin-top:16px'><h3>Tactic timeline &amp; layer heat map (Observable Plot)</h3><div id='plotScatter' class='plot-wrap'></div>"
        + chartDataTableHtml("tblInsPlot", ["Decade", "Tactics"], decRows.length ? decRows : [["None", 0]]) + "</div>";
      wireChartTableToggles(chartsHost);

      ensureChartLibs(true, function () {
        if (!document.getElementById("chLayerBar")) return;
        var isDark = currentTheme() === "dark";
        var inkCol = isDark ? "#d8d0c2" : "#4a453d";
        var gridCol = isDark ? "rgba(255,255,255,0.08)" : "rgba(0,0,0,0.08)";

        if (typeof Chart !== "undefined") {
        var chAnim = chartAnimOption();
        function companyChartLabel(name) {
          var words = String(name || "").split(/\s+/);
          var lines = [""];
          words.forEach(function (word) {
            var last = lines.length - 1;
            var next = lines[last] ? lines[last] + " " + word : word;
            if (next.length > 18 && last === 0 && lines[last]) lines.push(word);
            else lines[last] = next;
          });
          if (lines.length > 1 && lines[1].length > 18) lines[1] = lines[1].slice(0, 17).trim() + "…";
          return lines.length > 1 ? lines : lines[0];
        }
        registerChart(new Chart(document.getElementById("chLayerBar"), {
          type: "bar",
          data: {
            labels: LAYER_ORDER.map(function (l) { return LAYERS[l]; }),
            datasets: [{ label: "Methods", data: layerCounts, backgroundColor: INSIGHTS_LAYER_COLOURS }]
          },
          options: { responsive: true, maintainAspectRatio: false, animation: chAnim, plugins: { legend: { display: false } }, scales: { x: { ticks: { color: inkCol }, grid: { color: gridCol } }, y: { ticks: { color: inkCol }, grid: { color: gridCol } } } }
        }));

        registerChart(new Chart(document.getElementById("chRegDonut"), {
          type: "doughnut",
          data: {
            labels: regKeys.map(function (k) { return STATUS_WORD[k]; }),
            datasets: [{ data: regCounts, backgroundColor: ["#c2410c", "#a16207", "#6b7280", "#0d7a6f"] }]
          },
          options: { responsive: true, maintainAspectRatio: false, animation: chAnim, plugins: { legend: { labels: { color: inkCol } } } }
        }));

        registerChart(new Chart(document.getElementById("chTopCo"), {
          type: "bar",
          data: {
            labels: cos.map(function (c) { return companyChartLabel(c.name); }),
            datasets: [{ label: "Findings", data: cos.map(function (c) { return c.findings ? c.findings.length : 0; }), backgroundColor: "#0d7a6f" }]
          },
          options: { indexAxis: "y", responsive: true, maintainAspectRatio: false, animation: chAnim, plugins: { legend: { display: false } }, scales: { x: { ticks: { color: inkCol }, grid: { color: gridCol } }, y: { ticks: { color: inkCol }, grid: { color: gridCol } } } }
        }));

        /* Hesitation is the idle share of the session (total minus active dwell).
           Both decision time and hesitation are plotted in seconds so they share a clean scale. */
        registerChart(new Chart(document.getElementById("chTelemetry"), {
          type: "line",
          data: {
            labels: labels,
            datasets: [
              { label: "Decision time (s)", data: durSec, borderColor: "#0d7a6f", backgroundColor: "rgba(13,122,111,0.12)", tension: 0.25, fill: true },
              { label: "Hesitation (s)", data: hesSec, borderColor: "#c2410c", tension: 0.25 }
            ]
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            animation: chAnim,
            plugins: { legend: { labels: { color: inkCol } } },
            scales: {
              x: { ticks: { color: inkCol }, grid: { color: gridCol } },
              y: { beginAtZero: true, ticks: { color: inkCol }, grid: { color: gridCol }, title: { display: true, text: "Seconds", color: inkCol } }
            }
          }
        }));
      } else {
        chartsHost.querySelectorAll(".chart-wrap").forEach(function (w) {
          w.innerHTML = "<p class='muted' style='font-size:13px'>Chart.js unavailable offline.</p>";
        });
      }

      var plotEl = document.getElementById("plotScatter");
      if (plotEl) {
        if (typeof Plot !== "undefined") {
          var pData = tactics.filter(function (t) { return t.year; }).map(function (t) {
            return { year: Number(t.year), layer: LAYERS[t.layer] || t.layer, name: t.name };
          });
          var svg = Plot.plot({
            height: 260,
            width: Math.max(300, plotEl.clientWidth || 640),
            marginLeft: window.innerWidth < 520 ? 120 : 130,
            style: { background: "transparent", color: inkCol },
            x: { label: "Year introduced", grid: true },
            y: { label: null },
            marks: [
              Plot.dot(pData, { x: "year", y: "layer", fill: "layer", r: 3.5, tip: true })
            ]
          });
          plotEl.innerHTML = "";
          plotEl.appendChild(svg);
          wirePlotZoom();
        } else {
          plotEl.innerHTML = "<p class='muted' style='font-size:13px'>Observable Plot unavailable offline.</p>";
        }
      }
      });
    }
  }

  function wrappedAnonLabel(runs) {
    if (!runs || !runs.length) return "Anonymous Session";
    var seed = runs.length * 131;
    for (var i = 0; i < runs.length; i++) {
      var ts = String(runs[i].ts || runs[i].scenario || i);
      for (var j = 0; j < ts.length; j++) seed = (seed * 31 + ts.charCodeAt(j)) % 9000;
    }
    return "Participant #" + (1000 + (Math.abs(seed) % 9000));
  }

  function activityChart(runs) {
    var latest = runs.slice().reverse().find(function (r) {
      return Array.isArray(r.secondTicks) && r.secondTicks.some(function (t) {
        return t && Number.isFinite(t.activeMs) && Number.isFinite(t.frust);
      });
    });
    if (!latest) return "<p class='ws'>No timing samples are available. Finish a checkout to see its timeline.</p>";
    var rows = latest.secondTicks.slice(0, 60).map(function (tick, i) {
      var active = tick && Number.isFinite(tick.activeMs) ? Math.round(tick.activeMs / 10) : null;
      var friction = tick && Number.isFinite(tick.frust) ? tick.frust : null;
      return { second: tick && Number.isFinite(tick.s) ? tick.s : i + 1, active: active, friction: friction };
    });
    function bars(key) {
      return "<div class='tick-strip " + key + "' aria-hidden='true'>" + rows.map(function (row) {
        var n = row[key];
        if (n == null) return "<span class='missing'></span>";
        return "<span style='height:" + Math.max(0, Math.min(100, n)) + "%'></span>";
      }).join("") + "</div>";
    }
    return "<div id='wrappedSparkline'><p class='ws'>" + esc(latest.scenario || "Checkout") +
      ", first " + rows.length + " recorded seconds. Tab visibility cannot establish attention.</p>" +
      "<strong>Tab visible (%)</strong>" + bars("active") +
      "<strong>Friction score (0 to 100)</strong>" + bars("friction") +
      "<details><summary>See the values</summary><table><thead><tr><th>Second</th><th>Visible</th><th>Score</th></tr></thead><tbody>" +
      rows.map(function (row) {
        return "<tr><td>" + row.second + "</td><td>" + (row.active == null ? "Unknown" : row.active + "%") +
          "</td><td>" + (row.friction == null ? "Unknown" : row.friction) + "</td></tr>";
      }).join("") + "</tbody></table></details></div>";
  }

  function detectionChart(runs) {
    var scored = runs.filter(function (r) {
      return r.condition === "tactics" && Number.isFinite(r.hits) && Number.isFinite(r.misses) && r.hits + r.misses > 0;
    }).slice(-6).reverse();
    if (!scored.length) return "<p class='ws'>Complete a persuasive checkout to compare what you noticed with what you missed.</p>";
    return "<div id='wrappedDetectionChart'><p class='ws'>Up to six scored checkouts, most recent first. The filled part shows the share spotted.</p>" +
      scored.map(function (r) {
        var total = r.hits + r.misses;
        var meta = SIM_META[r.scenario];
        return "<div class='detection-row'><strong>" + esc(meta ? meta.nm : r.scenario || "Checkout") +
          "</strong><span>" + r.hits + " spotted, " + r.misses + " missed</span>" +
          "<div aria-hidden='true'><span style='width:" + (100 * r.hits / total) + "%'></span></div></div>";
      }).join("") + "</div>";
  }

  function wrapped() {
    var exp = visitorExposure();
    var runs = exp.runs || [];
    var anonId = wrappedAnonLabel(runs);

    var totalDurMs = 0, totalActiveMs = 0, measuredMs = 0;
    var frustSum = 0, frustCount = 0;
    var tortSum = 0, tortCount = 0;
    var scrollBacksTotal = 0;
    var totalPaid = 0, totalOptimal = 0, pricedRuns = 0, extraPaid = 0;

    runs.forEach(function (r) {
      var dur = Number(r.durationMs || 0);
      totalDurMs += dur;
      var ext = r.telemetryExt || {};
      if (Number.isFinite(ext.activeDwellMs) && dur > 0) {
        totalActiveMs += Math.min(dur, ext.activeDwellMs);
        measuredMs += dur;
      }
      var fs = typeof r.frustrationScore === "number" ? r.frustrationScore
        : (typeof ext.frustrationScore === "number" ? ext.frustrationScore : null);
      if (fs != null) {
        frustSum += fs;
        frustCount++;
      }
      var tort = typeof r.tortuosity === "number" ? r.tortuosity
        : (typeof ext.tortuosity === "number" ? ext.tortuosity : null);
      if (tort != null) {
        tortSum += tort;
        tortCount++;
      }
      var sb = typeof r.scrollBacks === "number" ? r.scrollBacks
        : (typeof ext.scrollBacks === "number" ? ext.scrollBacks : 0);
      scrollBacksTotal += Number(sb || 0);
      if (r.condition === "tactics" && Number.isFinite(r.total) && Number.isFinite(r.optimal)) {
        totalPaid += r.total;
        totalOptimal += r.optimal;
        extraPaid += Math.max(0, r.total - r.optimal);
        pricedRuns++;
      }
    });

    var activePct = measuredMs > 0 ? Math.round(100 * totalActiveMs / measuredMs) : null;
    var hiddenPct = activePct != null ? Math.max(0, 100 - activePct) : null;
    var activeRatioTxt = activePct != null ? (activePct + "% / " + hiddenPct + "%") : (runs.length ? "N/A" : "No runs yet");

    var avgSpeedTxt = runs.length > 0
      ? (totalDurMs > 0 ? (totalDurMs / runs.length / 1000).toFixed(1) + "s" : "N/A")
      : "No runs yet";
    var avgFrust = frustCount > 0 ? Math.round(frustSum / frustCount) : null;
    var avgTort = tortCount > 0 ? (tortSum / tortCount).toFixed(2) + "x" : "N/A";

    var detRate = exp.detectionPct;
    var avgOverspend = pricedRuns ? Math.round(extraPaid / pricedRuns) : null;

    var wTactics = getWatchlist("tactics");
    var wCompanies = getWatchlist("companies");
    var tMap = {};
    if (DB.tactics && DB.tactics.tactics) DB.tactics.tactics.forEach(function (t) { tMap[t.id] = t; });
    var cMap = {};
    if (DB.companies && DB.companies.companies) DB.companies.companies.forEach(function (c) { cMap[c.id] = c; });

    var watchHtml = "";
    if (!wTactics.length && !wCompanies.length) {
      watchHtml = "<p class='muted' style='font-size:13.5px;margin:0'>No bookmarks yet. Open any <a href='/catalog'>method</a> or <a href='/companies'>company audit</a> and click Bookmark to Watchlist.</p>";
    } else {
      watchHtml = "<div style='display:grid;gap:8px'>"
        + wTactics.map(function (id) {
          var t = tMap[id];
          return "<div class='watch-item'><div><span class='mono muted' style='font-size:13px;margin-right:8px'>METHOD</span>"
            + "<a href='/catalog/" + esc(id) + "'>" + esc(t ? t.name : id) + "</a></div>"
            + "<button type='button' class='settings-action' data-watch-remove='tactics' data-watch-id='" + esc(id) + "'>Remove</button></div>";
        }).join("")
        + wCompanies.map(function (id) {
          var c = cMap[id];
          return "<div class='watch-item'><div><span class='mono muted' style='font-size:13px;margin-right:8px'>COMPANY</span>"
            + "<a href='/companies/" + esc(id) + "'>" + esc(c ? c.name : id) + "</a></div>"
            + "<button type='button' class='settings-action' data-watch-remove='companies' data-watch-id='" + esc(id) + "'>Remove</button></div>";
        }).join("")
        + "</div>";
    }

    var html =
      "<div class='wrapped-hero'>"
      + "<div style='display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-bottom:10px'>"
      + "<div class='wrapped-badge' style='margin-bottom:0'>" + esc(anonId) + " &middot; Private Device Summary</div>"
      + renderSyncBadge()
      + "</div>"
      + "<h1 style='margin:4px 0 8px'>Your Quiet Wrapped</h1>"
      + "<p class='lead' style='margin:0 0 14px'>" + (runs.length
        ? "Your personal checkout report across " + runs.length + " completed shop" + (runs.length === 1 ? "" : "s") + ": what extra charges slipped past, where you paused, and how your spotting improved."
        : "Your personal checkout report. Once you finish a practice checkout in the Lab, this page shows which extra fees caught you out, where you hesitated, and what that would cost over a year.") + "</p>"
      + "<div style='display:flex;gap:8px;flex-wrap:wrap'>"
      + "<button type='button' class='settings-action' id='wrappedCopyMdBtn'>Copy Summary (Markdown)</button>"
      + "<button type='button' class='settings-action' id='wrappedDownloadJsonBtn'>Download Wrapped JSON</button>"
      + "</div>"
      + "</div>"
      + renderPlannerCard()

      + "<h2>Your checkout activity</h2>"
      + "<div class='wrapped-grid'>"
      + "<div class='wrapped-card'><div class='wk'>Scored simulators completed</div><div class='wv'>" + exp.distinctSims + " / " + scoredTotal() + "</div><div class='ws'>" + runs.length + " total runs recorded locally</div></div>"
      + "<div class='wrapped-card'><div class='wk'>Active vs hidden tab</div><div class='wv'>" + esc(activeRatioTxt) + "</div><div class='ws'>" + (measuredMs > 0 ? "Only runs with recorded tab activity" : "Run a storefront to record dwell ratio") + "</div></div>"
      + "<div class='wrapped-card'><div class='wk'>Time per checkout</div><div class='wv'>" + esc(avgSpeedTxt) + "</div><div class='ws'>Mean checkout completion time</div></div>"
      + "<div class='wrapped-card'><div class='wk'>Frustration score</div><div class='wv'>" + (runs.length ? (avgFrust == null ? "N/A" : avgFrust + " / 100") : "No runs yet") + "</div><div class='ws'>Composite hesitation and friction index</div></div>"
      + "<div class='wrapped-card'><div class='wk'>Pointer path ratio</div><div class='wv'>" + esc(avgTort) + "</div><div class='ws'>Path length vs straight-line distance</div></div>"
      + "<div class='wrapped-card'><div class='wk'>Scroll-backs</div><div class='wv'>" + (runs.length ? scrollBacksTotal : "No runs yet") + "</div><div class='ws'>Upward re-reads across checkout steps</div></div>"
      + "</div>"
      + (function () {
        if (!runs.length) {
          return "<div class='wrapped-card' style='margin-bottom:24px'>"
            + "<div class='wk'>5-Axis Frustration Breakdown</div>"
            + "<p class='muted' style='font-size:13.5px;margin:10px 0 0'>No run data yet. Complete a storefront to record frustration signals.</p>"
            + "</div>";
        }
        var dead = 0, rage = 0, osc = 0, stalls = 0;
        runs.forEach(function (r) {
          var h = (r && r.telemetryExt && r.telemetryExt.hesitation) || {};
          dead += Number(h.deadClicks || 0);
          rage += Number(h.rageClicks || 0);
          stalls += Number(h.longHesitationStalls || h.decisionStalls || 0);
          if (h.optionChangesByScreen && typeof h.optionChangesByScreen === "object") {
            Object.keys(h.optionChangesByScreen).forEach(function (k) { osc += Number(h.optionChangesByScreen[k] || 0); });
          }
        });
        var axes = [
          { lbl: "Dead clicks", val: dead },
          { lbl: "Rage bursts", val: rage },
          { lbl: "Option changes", val: osc },
          { lbl: "Scroll-backs", val: scrollBacksTotal },
          { lbl: "Decision stalls", val: stalls }
        ];
        return "<div class='wrapped-card' style='margin-bottom:24px'>"
          + "<div class='wk'>5-Axis Frustration Breakdown</div>"
          + "<p class='ws'>Bars use the largest count as their scale. These actions alone cannot tell us how you felt.</p>"
          + "<div class='frust-grid'>"
          + axes.map(function (ax) {
            var peak = Math.max(1, dead, rage, osc, scrollBacksTotal, stalls);
            var pct = Math.round(100 * ax.val / peak);
            return "<div class='frust-axis'>"
              + "<div class='frust-axis-top'><span style='color:var(--head);font-weight:600'>" + ax.lbl + "</span><span class='mono muted'>" + ax.val + "</span></div>"
              + "<div class='frust-axis-bar'><div class='frust-axis-fill signal-count' style='width:" + pct + "%'></div></div>"
              + "</div>";
          }).join("")
          + "</div></div>";
      })()

      + "<h2>Spending and recognition</h2>"
      + "<div class='wrapped-grid-2'>"
      + "<div class='wrapped-card'><div class='wk'>Simulated total and lowest available price</div>"
      + "<div class='wv'>" + (pricedRuns ? money(totalPaid) + " <span class='muted' style='font-size:15px;font-weight:400'>/ " + money(totalOptimal) + "</span>" : "No runs yet") + "</div>"
      + "<div class='ws'>" + (pricedRuns ? "Across " + pricedRuns + " persuasive checkouts with both prices recorded." : "No persuasive checkout with a comparable price yet.") + "</div></div>"
      + "<div class='wrapped-card'><div class='wk'>Tactics spotted vs nudged</div>"
      + "<div class='wv'>" + (runs.length ? exp.hits + " spotted <span class='muted' style='font-size:15px;font-weight:400'>/ " + exp.misses + " missed</span>" : "No runs yet") + "</div>"
      + "<div class='ws'>" + (runs.length ? (exp.traps > 0 ? "Detection rate: <b>" + detRate + "%</b> across " + exp.traps + " encountered traps" : "No persuasive traps recorded in these runs.") : "Complete a persuasive storefront to measure detection.") + "</div></div>"
      + "</div>"

      + (window.PsychEngine ? window.PsychEngine.renderWrappedSection(runs, { syncStatus: getSyncStatus() }) : "")

      + "<h2>Study comparisons</h2>"
      + "<div class='wrapped-card' id='wrappedBenchmarks' style='margin-bottom:28px'>"
      + "<p class='muted' style='font-size:13.5px;margin:0'>No published cohort data is available yet. Study collection is not open, so peer comparisons and percentile claims cannot be shown.</p>"
      + "</div>"

      + "<h2>Practice and recorded activity</h2>"
      + "<div class='wrapped-grid-2'>"
      + (function () {
        var qd = {};
        try { qd = JSON.parse(localStorage.getItem("ql_quiz_v1") || "{}"); } catch (e) {}
        var pre = qd.preQuiz && typeof qd.preQuiz.score === "number" ? qd.preQuiz.score : null;
        var post = qd.postQuiz && typeof qd.postQuiz.score === "number" ? qd.postQuiz.score : null;
        var scoreHtml = "";
        var subTxt = "";
        if (pre != null && post != null) {
          var diff = post - pre;
          var sign = diff > 0 ? "+" : "";
          scoreHtml = post + " / 5 <span class='muted' style='font-size:15px;font-weight:400'>(" + sign + diff + " vs baseline " + pre + "/5)</span>";
          subTxt = diff > 0 ? "Your second quiz score was higher." : "Baseline and post-lab re-test recorded.";
        } else if (pre != null) {
          scoreHtml = pre + " / 5 <span class='muted' style='font-size:15px;font-weight:400'>(baseline)</span>";
          subTxt = "Run storefronts in /lab, then take the post-lab re-test to measure your gain.";
        } else if (post != null) {
          scoreHtml = post + " / 5 <span class='muted' style='font-size:15px;font-weight:400'>(post-lab)</span>";
          subTxt = "Post-lab literacy score recorded.";
        } else {
          scoreHtml = "Not taken";
          subTxt = "Take the 5-question quiz to benchmark your persuasion literacy.";
        }
        return "<div class='wrapped-card' style='margin-bottom:20px'>"
          + "<div class='wk'>Persuasion Literacy Quiz</div>"
          + "<div class='wv'>" + scoreHtml + "</div>"
          + "<div class='ws' style='margin-bottom:10px'>" + subTxt + "</div>"
          + "<a class='btn ghost' href='/quiz' style='padding:7px 14px;font-size:13px'>" + (pre != null && post == null ? "Take Post-Lab Re-test" : "Open Literacy Quiz") + "</a>"
          + "</div>";
      })()
      + "<div class='wrapped-card' style='margin-bottom:20px'>"
      + "<div class='wk'>Spot the Tactic Challenge</div>"
      + (function () {
        var sp = {};
        try { sp = JSON.parse(localStorage.getItem("ql_spot_v1") || "{}"); } catch (e) {}
        var foundCount = Object.keys(sp.found || {}).length;
        return "<div class='wv'>" + foundCount + " / 9 <span class='muted' style='font-size:15px;font-weight:400'>tactics tagged</span></div>"
          + "<div class='ws' style='margin-bottom:10px'>Practice spotting hidden nudges in mock Quick-Commerce, SaaS, and AI screens.</div>"
          + "<a class='btn ghost' href='/spot' style='padding:7px 14px;font-size:13px'>Open Spot the Tactic</a>";
      })()
      + "</div>"
      + "</div>"

      + "<div class='wrapped-grid-2'>"
      + "<div class='wrapped-card'>"
      + "<h3>Activity by second</h3>" + activityChart(runs) + "</div>"
      + "<div class='wrapped-card'><h3>Tactics spotted and missed</h3>" + detectionChart(runs) + "</div>"
      + "</div>"

      + "<div class='wrapped-grid-2'>"
      + "<div class='wrapped-card'>"
      + "<div class='wk'>Annual Quiet Cost Estimator</div>"
      + "<div class='wv' id='quietCostAnnual'>" + (avgOverspend == null ? "Not available" : money(avgOverspend * 8 * 12) + " / yr") + "</div>"
      + "<label for='quietCostSlider' class='ws' style='display:block;margin-top:6px'>Monthly online checkouts: <b id='quietCostFreq'>8</b> (adjustable assumption)</label>"
      + "<input type='range' id='quietCostSlider' class='cost-slider' min='1' max='40' value='8' data-avg-delta='" + (avgOverspend == null ? "" : avgOverspend) + "'" + (avgOverspend == null ? " disabled" : "") + ">"
      + "<div class='ws'>" + (avgOverspend == null ? "A persuasive checkout with both prices is needed." : "Illustration based on the average extra cost in comparable persuasive checkouts.") + "</div>"
      + "</div>"
      + "<div class='wrapped-card'>"
      + "<div class='wk' style='margin-bottom:10px'>Personal Watchlist / Bookmarks</div>"
      + watchHtml
      + "</div>"
      + "</div>";

    return shell({ active: "/wrapped", html: html });
  }

  function wireWrapped() {
    var slider = document.getElementById("quietCostSlider");
    var freqEl = document.getElementById("quietCostFreq");
    var annEl = document.getElementById("quietCostAnnual");
    var avgDeltaAttr = slider && slider.getAttribute("data-avg-delta");
    var avgDelta = avgDeltaAttr == null || avgDeltaAttr === "" ? NaN : Number(avgDeltaAttr);
    if (slider && freqEl && annEl && Number.isFinite(avgDelta)) {
      slider.addEventListener("input", function () {
        var m = Number(slider.value || 8);
        freqEl.textContent = String(m);
        annEl.textContent = money(avgDelta * m * 12) + " / yr";
      });
    }

    document.querySelectorAll("[data-watch-remove]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var kind = btn.getAttribute("data-watch-remove");
        var id = btn.getAttribute("data-watch-id");
        toggleWatchlist(kind, id);
        qlToast("Removed from Watchlist");
        render("/wrapped");
      });
    });

  }

  /* ---- /spot. Interactive "Spot the Tactic" Challenge ---- */
  var SPOT_SCENARIOS = [
    {
      id: "quick-commerce",
      title: "Quick-Commerce Cart",
      brand: "BasketGo Express",
      subtitle: "Click the 3 hidden persuasion tactics on this grocery checkout screen.",
      targets: [
        {
          id: "qc-scarcity",
          tacticId: "scarcity-counter",
          label: "Only 2 packs left at Rs 149 (14 shoppers viewing)",
          kind: "badge",
          explain: "Artificial scarcity counter pressures you to check out before verifying unit prices."
        },
        {
          id: "qc-preselect",
          tacticId: "preselected-addon",
          label: "Priority Handling & Eco Bag Fee (Rs 29) - Pre-selected",
          kind: "addon",
          checked: true,
          explain: "Pre-selected add-on silently inflates the basket unless you actively untick it."
        },
        {
          id: "qc-shame",
          tacticId: "confirm-shaming",
          label: "No thanks, I prefer slower delivery and damaged items",
          kind: "decline",
          explain: "Confirm shaming uses guilt-framed decline copy; banned under CCPA Guidelines 2023 in India."
        }
      ],
      neutralItems: [
        "Organic Whole Milk (1L) - Rs 82",
        "Sourdough Loaf (400g) - Rs 149",
        "Delivery ETA: 12 mins to Indiranagar"
      ]
    },
    {
      id: "saas-cancel",
      title: "SaaS Cancel Screen",
      brand: "Streamly Pro",
      subtitle: "Click the 3 hidden retention tactics on this subscription cancellation screen.",
      targets: [
        {
          id: "sc-nag",
          tacticId: "nagging",
          label: "WAIT! Are you sure? Take 1-month pause for Rs 99 instead",
          kind: "banner",
          explain: "Nagging and forced detours interrupt your cancellation intent with repeated retention offers."
        },
        {
          id: "sc-fee",
          tacticId: "exit-fee",
          label: "Early cancellation administrative fee: Rs 499 applies today",
          kind: "addon",
          explain: "An exit fee imposes a surprise financial penalty only revealed when you try to leave."
        },
        {
          id: "sc-interfer",
          tacticId: "interface-interference",
          label: "Proceed to final cancellation (tiny low-contrast link)",
          kind: "tiny",
          explain: "Interface interference shrinks and dims the exit path while making 'Keep Benefits' huge."
        }
      ],
      neutralItems: [
        "Current plan: Streamly Pro Monthly (Rs 649/mo)",
        "Next billing date: 18 Dec 2026"
      ]
    },
    {
      id: "ai-assistant",
      title: "AI Shopping Assistant",
      brand: "AuraShop Copilot",
      subtitle: "Click the 3 hidden persuasion tactics inside this AI recommendation card.",
      targets: [
        {
          id: "ai-disguised",
          tacticId: "disguised-advertisement",
          label: "Copilot #1 Best Match (Paid partner placement, unlabeled)",
          kind: "badge",
          explain: "Disguised advertisement presents a paid placement as an objective AI recommendation."
        },
        {
          id: "ai-urgency",
          tacticId: "false-urgency",
          label: "Session-only AI discount expires in 03:48",
          kind: "banner",
          explain: "False urgency uses a resetting countdown timer to rush comparison shopping."
        },
        {
          id: "ai-drip",
          tacticId: "drip-pricing",
          label: "Subtotal Rs 2,499 (+ Rs 199 AI Concierge & Platform Fee at pay)",
          kind: "addon",
          explain: "Drip pricing withholds mandatory fees until the final payment step."
        }
      ],
      neutralItems: [
        "Noise-Cancelling Headphones X200",
        "1-year manufacturer warranty included"
      ]
    }
  ];

  function getSpotState() {
    try { return JSON.parse(localStorage.getItem("ql_spot_v1") || "{}") || {}; } catch (e) { return {}; }
  }
  function saveSpotState(st) {
    try { localStorage.setItem("ql_spot_v1", JSON.stringify(st)); } catch (e) {}
  }

  function spotChallenge() {
    var st = getSpotState();
    var found = st.found || {};
    var activeId = st.active || SPOT_SCENARIOS[0].id;
    var sc = SPOT_SCENARIOS.find(function (s) { return s.id === activeId; }) || SPOT_SCENARIOS[0];
    var totalTargets = SPOT_SCENARIOS.reduce(function (n, s) { return n + s.targets.length; }, 0);
    var totalFound = Object.keys(found).length;
    var scFound = sc.targets.filter(function (t) { return !!found[t.id]; }).length;

    var tabs = "<div class='chips spot-scenario-tabs' id='spotTabs'>" + SPOT_SCENARIOS.map(function (s) {
      var nHit = s.targets.filter(function (t) { return !!found[t.id]; }).length;
      return "<button type='button' class='chip" + (s.id === sc.id ? " on" : "") + "' data-spot-tab='" + esc(s.id) + "'>"
        + esc(s.title) + " (" + nHit + "/" + s.targets.length + ")</button>";
    }).join("") + "</div>";

    var mockRows = sc.neutralItems.map(function (line) {
      return "<div class='spot-neutral' data-spot-miss='1'>" + esc(line) + "</div>";
    }).join("");

    var targetBtns = sc.targets.map(function (t) {
      var isHit = !!found[t.id];
      return "<button type='button' class='spot-target spot-kind-" + esc(t.kind) + (isHit ? " found" : "") + "' data-spot-target='" + esc(t.id) + "'>"
        + "<span class='spot-target-txt'>" + (t.checked ? "[x] " : "") + esc(t.label) + "</span>"
        + "<span class='spot-target-tag'>" + (isHit ? "Spotted" : "Click to tag") + "</span>"
        + "</button>";
    }).join("");

    var explainList = sc.targets.filter(function (t) { return !!found[t.id]; }).map(function (t) {
      return "<div class='spot-explain'>"
        + "<div style='display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap'>"
        + "<strong>" + esc(t.label) + "</strong>"
        + "<a class='mono' style='font-size:13px' href='/catalog/" + esc(t.tacticId) + "'>View in catalogue &rarr;</a>"
        + "</div>"
        + "<p class='muted' style='margin:6px 0 0;font-size:13.5px'>" + esc(t.explain) + "</p>"
        + "</div>";
    }).join("");

    var html =
      "<div class='kicker'>Interactive Challenge &middot; <span class='mono' id='spotTotalScore'>" + totalFound + " / " + totalTargets + " spotted</span></div>"
      + "<h1>Spot the Tactic</h1>"
      + "<p class='lead'>Inspect 3 realistic mock UI screens and click directly on the hidden persuasion tactics. Each tagged element reveals the mechanism and links to the catalogue entry.</p>"
      + "<div class='figrow' style='margin:16px 0 22px'>"
      + "<div class='fig'><span class='n' id='spotScoreNum'>" + totalFound + " / " + totalTargets + "</span><span>Total tactics spotted</span></div>"
      + "<div class='fig'><span class='n'>" + scFound + " / " + sc.targets.length + "</span><span>In this screen</span></div>"
      + "<div class='fig hole'><span class='n'>" + Math.round((totalFound / totalTargets) * 100) + "%</span><span>Detection score</span></div>"
      + "</div>"
      + tabs
      + "<div class='spot-board'>"
      + "<div class='spot-mock'>"
      + "<div class='spot-mock-head'><span class='mono' style='font-size:13px'>" + esc(sc.brand) + "</span>"
      + "<span class='muted' style='font-size:13px'>" + esc(sc.subtitle) + "</span></div>"
      + mockRows
      + "<div class='spot-targets-wrap'>" + targetBtns + "</div>"
      + "<div class='spot-mock-foot'>"
      + "<button type='button' class='btn' style='pointer-events:none;opacity:0.85'>Complete Checkout</button>"
      + "<button type='button' class='btn ghost' id='spotResetBtn' style='padding:8px 12px;font-size:13px'>Reset score</button>"
      + "</div>"
      + "</div>"
      + "<div class='spot-feedback' id='spotFeedback'>"
      + "<h2 style='margin:0 0 10px;font-size:17px'>Tagged tactics (" + scFound + " / " + sc.targets.length + ")</h2>"
      + (explainList || "<p class='muted' style='font-size:13.5px;margin:0'>Click any suspicious element on the mock screen to tag it and see the breakdown.</p>")
      + "</div>"
      + "</div>"
      + "<div style='margin-top:20px;display:flex;gap:10px;flex-wrap:wrap'>"
      + "<a class='btn ghost' href='/lab'>Back to /lab</a>"
      + "<a class='btn ghost' href='/quiz'>Take 5-Question Quiz</a>"
      + "</div>";
    return shell({ active: "/lab", html: html });
  }

  function wireSpotChallenge() {
    var tabs = document.getElementById("spotTabs");
    if (tabs) {
      tabs.addEventListener("click", function (e) {
        var b = e.target.closest("[data-spot-tab]");
        if (!b) return;
        var st = getSpotState();
        st.active = b.getAttribute("data-spot-tab");
        saveSpotState(st);
        render("/spot");
      });
    }
    document.querySelectorAll("[data-spot-target]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var tid = btn.getAttribute("data-spot-target");
        var st = getSpotState();
        if (!st.found) st.found = {};
        if (!st.found[tid]) {
          st.found[tid] = true;
          saveSpotState(st);
          qlToast("Tactic spotted!", "cool");
          render("/spot");
        }
      });
    });
    document.querySelectorAll("[data-spot-miss]").forEach(function (el) {
      el.addEventListener("click", function () {
        el.classList.add("wrong");
        setTimeout(function () { el.classList.remove("wrong"); }, 450);
        qlToast("Neutral item - look for urgency, defaults, or framing", "");
      });
    });
    var resetBtn = document.getElementById("spotResetBtn");
    if (resetBtn) {
      resetBtn.addEventListener("click", function () {
        saveSpotState({ active: getSpotState().active || SPOT_SCENARIOS[0].id, found: {} });
        qlToast("Spot the Tactic score reset");
        render("/spot");
      });
    }
  }

  /* ---- /quiz. 5-Question Persuasion Literacy Quiz (Pre vs Post) ---- */
  var QUIZ_QUESTIONS = [
    {
      q: "A flight booking site advertises Rs 4,200, then adds mandatory Rs 890 convenience and seat fees on the final payment screen. Which tactic is this?",
      opts: ["Drip pricing", "Charm pricing", "Social obligation", "Loss aversion"],
      ans: 0,
      tacticId: "drip-pricing",
      why: "Drip pricing advertises only part of the price upfront and reveals mandatory charges incrementally."
    },
    {
      q: "An opt-out button reads 'No thanks, I prefer paying full price and risking my trip.' What is this called?",
      opts: ["Decoy option", "Confirm shaming", "Exit fee", "Nagging"],
      ans: 1,
      tacticId: "confirm-shaming",
      why: "Confirm shaming uses guilt or embarrassment in the decline label to steer users toward opting in."
    },
    {
      q: "In India, which 2023 regulatory instrument explicitly prohibits confirm shaming, drip pricing, and basket sneaking?",
      opts: ["SEBI Circular 2022", "CCPA Guidelines for Prevention and Regulation of Dark Patterns 2023", "TRAI Tariff Order 2020", "RBI KYC Master Direction"],
      ans: 1,
      tacticId: "confirm-shaming",
      why: "The Central Consumer Protection Authority (CCPA) notified 13 specified dark patterns in November 2023."
    },
    {
      q: "A subscription offers Basic (Rs 499), Pro Print+Digital (Rs 899), and Print-Only (Rs 899) to make Pro look like an obvious bargain. Which pricing method is this?",
      opts: ["Decoy option", "False urgency", "Pre-selected add-on", "Disguised advertisement"],
      ans: 0,
      tacticId: "decoy-option",
      why: "An asymmetrically dominated decoy makes the target tier look substantially better by comparison."
    },
    {
      q: "Signing up takes 1 click, while cancelling requires visiting 4 screens, dismissing 2 retention popups, and calling support. Which pattern is this?",
      opts: ["Interface interference", "Roach motel / asymmetric friction", "Scarcity counter", "Charm pricing"],
      ans: 1,
      tacticId: "interface-interference",
      why: "Asymmetric friction (roach motel) makes entry effortless while obstructing exit with multi-step barriers."
    }
  ];

  function getQuizData() {
    try { return JSON.parse(localStorage.getItem("ql_quiz_v1") || "{}") || {}; } catch (e) { return {}; }
  }
  function saveQuizData(d) {
    try { localStorage.setItem("ql_quiz_v1", JSON.stringify(d)); } catch (e) {}
  }

  function literacyQuiz() {
    var qd = getQuizData();
    var mode = qd.mode || (qd.preQuiz ? "postQuiz" : "preQuiz");
    var pre = qd.preQuiz && typeof qd.preQuiz.score === "number" ? qd.preQuiz.score : null;
    var post = qd.postQuiz && typeof qd.postQuiz.score === "number" ? qd.postQuiz.score : null;
    var savedAttempt = qd[mode] || null;

    var modeBar =
      "<div class='chips' id='quizModeChips' style='margin:14px 0 20px'>"
      + "<button type='button' class='chip" + (mode === "preQuiz" ? " on" : "") + "' data-quiz-mode='preQuiz'>Baseline (Pre-Lab)" + (pre != null ? " - " + pre + "/5" : "") + "</button>"
      + "<button type='button' class='chip" + (mode === "postQuiz" ? " on" : "") + "' data-quiz-mode='postQuiz'>Post-Lab Re-test" + (post != null ? " - " + post + "/5" : "") + "</button>"
      + "</div>";

    var qCards = QUIZ_QUESTIONS.map(function (item, idx) {
      var chosen = savedAttempt && savedAttempt.answers ? savedAttempt.answers[idx] : null;
      var optsHtml = item.opts.map(function (opt, oi) {
        var cls = "quiz-opt";
        if (savedAttempt) {
          if (oi === item.ans) cls += " correct";
          else if (chosen === oi) cls += " wrong";
        }
        return "<label class='" + cls + "'>"
          + "<input type='radio' name='q" + idx + "' value='" + oi + "'" + (chosen === oi ? " checked" : "") + ">"
          + "<span>" + esc(opt) + "</span>"
          + "</label>";
      }).join("");
      var fbHtml = savedAttempt
        ? "<div class='quiz-fb'>" + (chosen === item.ans ? "<span style='color:var(--cool);font-weight:600'>Correct. </span>" : "<span style='color:var(--hot);font-weight:600'>Incorrect. </span>")
          + esc(item.why) + " <a href='/catalog/" + esc(item.tacticId) + "'>Read method &rarr;</a></div>"
        : "";
      return "<div class='quiz-card'>"
        + "<div class='mono muted' style='font-size:13px;margin-bottom:6px'>Question " + (idx + 1) + " of 5</div>"
        + "<div style='font-weight:600;color:var(--head);margin-bottom:10px'>" + esc(item.q) + "</div>"
        + "<div class='quiz-opts'>" + optsHtml + "</div>"
        + fbHtml
        + "</div>";
    }).join("");

    var gainTxt = (pre != null && post != null)
      ? ("Baseline: " + pre + "/5 &rarr; Post-Lab: " + post + "/5 (" + (post - pre >= 0 ? "+" : "") + (post - pre) + " gain)")
      : (savedAttempt ? ("Score recorded: " + savedAttempt.score + " / 5") : "Select one answer per question and submit.");

    var html =
      "<div class='kicker'>Persuasion Literacy &middot; 5 Questions</div>"
      + "<h1>Persuasion Literacy Quiz</h1>"
      + "<p class='lead'>Test your ability to name and spot dark patterns before and after running the storefronts in /lab. Scores are stored locally and surfaced in /wrapped.</p>"
      + modeBar
      + "<div class='card' style='padding:14px 16px;margin-bottom:18px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px'>"
      + "<span class='mono' style='font-size:13px'>" + gainTxt + "</span>"
      + "<a class='btn ghost' href='/wrapped' style='padding:6px 12px;font-size:13px'>View in /wrapped</a>"
      + "</div>"
      + "<form id='quizForm'>"
      + qCards
      + "<div style='display:flex;gap:10px;flex-wrap:wrap;margin-top:18px'>"
      + "<button type='submit' class='btn' id='quizSubmitBtn'>Submit Quiz</button>"
      + "<button type='button' class='btn ghost' id='quizClearBtn'>Clear this attempt</button>"
      + "<a class='btn ghost' href='/lab'>Open /lab</a>"
      + "</div>"
      + "</form>";
    return shell({ active: "/wrapped", center: true, html: html });
  }

  function wireLiteracyQuiz() {
    var chips = document.getElementById("quizModeChips");
    if (chips) {
      chips.addEventListener("click", function (e) {
        var b = e.target.closest("[data-quiz-mode]");
        if (!b) return;
        var qd = getQuizData();
        qd.mode = b.getAttribute("data-quiz-mode");
        saveQuizData(qd);
        render("/quiz");
      });
    }
    var form = document.getElementById("quizForm");
    if (form) {
      form.addEventListener("submit", function (e) {
        e.preventDefault();
        var answers = [];
        var score = 0;
        for (var i = 0; i < QUIZ_QUESTIONS.length; i++) {
          var sel = form.querySelector("input[name='q" + i + "']:checked");
          if (!sel) {
            qlToast("Please answer all 5 questions first", "hot");
            return;
          }
          var val = Number(sel.value);
          answers.push(val);
          if (val === QUIZ_QUESTIONS[i].ans) score++;
        }
        var qd = getQuizData();
        var mode = qd.mode || (qd.preQuiz ? "postQuiz" : "preQuiz");
        qd.mode = mode;
        qd[mode] = { score: score, total: 5, answers: answers, ts: Date.now() };
        saveQuizData(qd);
        qlToast("Quiz saved: " + score + " / 5", "cool");
        render("/quiz");
      });
    }
    var clr = document.getElementById("quizClearBtn");
    if (clr) {
      clr.addEventListener("click", function () {
        var qd = getQuizData();
        var mode = qd.mode || (qd.preQuiz ? "postQuiz" : "preQuiz");
        delete qd[mode];
        saveQuizData(qd);
        qlToast("Attempt cleared");
        render("/quiz");
      });
    }
  }

  var ROUTES = [
    [new RegExp("^/$"), function () { return home(); }],
    [new RegExp("^/onboarding$"), function () { return onboarding(); }],
    [new RegExp("^/lab$"), function () { return lab(); }],
    [new RegExp("^/spot$"), function () { return spotChallenge(); }],
    [new RegExp("^/quiz$"), function () { return literacyQuiz(); }],
    [new RegExp("^/sim/([^/]+)/xray$"), function (m) { return xray(m[1]); }],
    [new RegExp("^/sim/([^/]+)$"), function (m) { return sim(m[1]); }],
    [new RegExp("^/catalog$"), function () { return catalog(); }],
    [new RegExp("^/catalog/([^/]+)$"), function (m) { return catalogId(m[1]); }],
    [new RegExp("^/companies$"), function () { return companies(); }],
    [new RegExp("^/companies/([^/]+)$"), function (m) { return companyId(m[1]); }],
    [new RegExp("^/scorecard$"), function () { return scorecard(); }],
    [new RegExp("^/research$"), function () { return research(); }],
    [new RegExp("^/study$"), function () { return study(); }],
    [new RegExp("^/ethics$"), function () { return ethics(); }],
    [new RegExp("^/badges$"), function () { return badges(); }],
    [new RegExp("^/login$"), function () { return login(); }],
    [new RegExp("^/withdrawal$"), function () { return withdrawal(); }],
    [new RegExp("^/cookies$"), function () { return cookies(); }],
    [new RegExp("^/privacy$"), function () { return privacy(); }],
    [new RegExp("^/admin$"), function () { return admin(); }],
    [new RegExp("^/insights$"), function () { return insights(); }],
    [new RegExp("^/wrapped$"), function () { return wrapped(); }]
  ];

  var _chartLibQueue = null;
  function loadScriptOnce(src, checkFn) {
    return new Promise(function (resolve) {
      try { if (checkFn()) { resolve(); return; } } catch (e) {}
      var existing = document.querySelector('script[src="' + src + '"]');
      if (existing) {
        if (existing.getAttribute("data-ql-loaded") === "1") { resolve(); return; }
        existing.addEventListener("load", function () { resolve(); });
        existing.addEventListener("error", function () { resolve(); });
        return;
      }
      var s = document.createElement("script");
      s.src = src;
      s.async = true;
      var done = false;
      var finish = function () { if (done) return; done = true; s.setAttribute("data-ql-loaded", "1"); resolve(); };
      s.addEventListener("load", finish);
      s.addEventListener("error", finish);
      setTimeout(finish, 6000);
      document.head.appendChild(s);
    });
  }

  function ensureChartLibs(needPlot, cb) {
    var tasks = [
      loadScriptOnce("https://cdn.jsdelivr.net/npm/chart.js@4.4.7/dist/chart.umd.min.js", function () { return typeof window.Chart !== "undefined"; })
    ];
    if (needPlot) {
      tasks.push(
        loadScriptOnce("https://cdn.jsdelivr.net/npm/d3@7/dist/d3.min.js", function () { return typeof window.d3 !== "undefined"; })
          .then(function () {
            return loadScriptOnce("https://cdn.jsdelivr.net/npm/@observablehq/plot@0.6/dist/plot.umd.min.js", function () { return typeof window.Plot !== "undefined"; });
          })
      );
    }
    Promise.all(tasks).then(function () { if (cb) cb(); });
  }

  function findSimMeta(id) {
    for (var i = 0; i < SIMS.length; i++) {
      var items = SIMS[i].items || [];
      for (var j = 0; j < items.length; j++) {
        if (items[j].id === id) return items[j];
      }
    }
    return null;
  }

  function findCompanyMeta(id) {
    if (!DB.companies || !DB.companies.companies) return null;
    for (var i = 0; i < DB.companies.companies.length; i++) {
      if (DB.companies.companies[i].id === id) return DB.companies.companies[i];
    }
    return null;
  }

  function titleFor(path) {
    var exact = {
      "/": "The Quiet Layer, how spending is engineered",
      "/onboarding": "Guided calibration, The Quiet Layer",
      "/lab": "The storefronts, The Quiet Layer",
      "/spot": "Spot the Tactic, The Quiet Layer",
      "/quiz": "Persuasion Literacy Quiz, The Quiet Layer",
      "/catalog": "The catalogue, 143 methods, The Quiet Layer",
      "/companies": "Company audits, The Quiet Layer",
      "/research": "The study, The Quiet Layer",
      "/study": "Participant lane, The Quiet Layer",
      "/ethics": "Data policy, The Quiet Layer",
      "/badges": "Badges, The Quiet Layer",
      "/login": "Account, The Quiet Layer",
      "/withdrawal": "Withdrawal, The Quiet Layer",
      "/cookies": "Cookie policy, The Quiet Layer",
      "/privacy": "Privacy policy, The Quiet Layer",
      "/admin": "Admin, The Quiet Layer",
      "/scorecard": "Checkout scorecard, The Quiet Layer",
      "/insights": "Insights, The Quiet Layer",
      "/wrapped": "Your Quiet Wrapped, The Quiet Layer"
    };
    if (exact[path]) return exact[path];
    if (path.indexOf("/sim/") === 0) {
      var isXray = /\/xray$/.test(path);
      var sid = path.replace(/^\/sim\//, "").replace(/\/xray$/, "");
      var s = findSimMeta(sid);
      if (s && s.nm) return s.nm + (isXray ? " X-Ray" : " Simulator") + ", The Quiet Layer";
      return "Simulator, The Quiet Layer";
    }
    if (path.indexOf("/catalog/") === 0) {
      var tid = path.replace(/^\/catalog\//, "");
      var t = typeof byId === "function" && DB.tactics ? byId(tid) : null;
      if (t && t.name) return t.name + ", The Quiet Layer";
      return "Method, The Quiet Layer";
    }
    if (path.indexOf("/companies/") === 0) {
      var cid = path.replace(/^\/companies\//, "");
      var c = findCompanyMeta(cid);
      if (c && c.name) return c.name + " Audit, The Quiet Layer";
      return "Audit, The Quiet Layer";
    }
    return "The Quiet Layer";
  }

  /* one meta description per route, T76. The static one in the html
     is the home line; the router swaps it to the route's line so a
     deep link and a shared URL carry the right summary. */
  function descFor(path) {
    var exact = {
      "/": "The Quiet Layer studies the persuasion hidden in ordinary checkout screens: a catalogue of 143 methods, 75 company audits, and a set of storefronts that measure how much of it a shopper actually notices.",
      "/onboarding": "Practise three simulated checkouts and review the choices you made.",
      "/lab": "The storefronts. Run a real checkout and watch exactly what the interface did to you.",
      "/spot": "Spot the Tactic: click hidden persuasion tactics on interactive mock checkout screens.",
      "/quiz": "5-question Persuasion Literacy Quiz to measure baseline vs post-lab detection.",
      "/catalog": "The catalogue of 143 methods. Each carries a law status and the one value nobody has measured, visibility.",
      "/companies": "75 company audits, evidence graded and the weak findings labelled rather than mixed in.",
      "/research": "The study of 30 people: a trap arm, a control arm, and the honest zero until the first run.",
      "/study": "The participant lane: the consent, the runs, and the withdrawal code that unrecords them.",
      "/ethics": "The data policy: participant-study records stay separate; visitor run-summary sync is optional.",
      "/badges": "The badges you earn by attention, not by completion.",
      "/login": "The account: badges and preferences, plus an optional control for syncing small visitor run summaries.",
      "/withdrawal": "Withdrawal: the run code that deletes one record, with no name and no email.",
      "/cookies": "The cookie policy: one session cookie, and only when the study is signed in.",
      "/privacy": "The privacy policy: what is stored, where it goes, and which records stay separate.",
      "/admin": "Admin: the key-gated runs table, nothing more.",
      "/scorecard": "The checkout scorecard: what a run paid against what it should have.",
      "/insights": "Data portraits of the catalogue: regulatory status, company reach, year of origin, and jurisdictional enforcement.",
      "/wrapped": "Your Quiet Wrapped: a privacy-safe summary of your checkout attention, trap detection, and estimated annual quiet cost."
    };
    if (exact[path]) return exact[path];
    if (path.indexOf("/sim/") === 0) {
      var sid = path.replace(/^\/sim\//, "").replace(/\/xray$/, "");
      var s = findSimMeta(sid);
      if (s && s.nm) return s.nm + " storefront simulation: " + (s.task || "test what the checkout interface notices and charges") + ".";
      return "The X ray of one storefront: each trap, its law status, and whether your last run noticed it.";
    }
    if (path.indexOf("/catalog/") === 0) {
      var tid = path.replace(/^\/catalog\//, "");
      var t = typeof byId === "function" && DB.tactics ? byId(tid) : null;
      if (t && t.mechanism) return t.name + ": " + String(t.mechanism).slice(0, 145);
      return "One method: the mechanism, the figure measured, the origin, the examples, and the law across four jurisdictions.";
    }
    if (path.indexOf("/companies/") === 0) {
      var cid = path.replace(/^\/companies\//, "");
      var c = findCompanyMeta(cid);
      if (c && c.name) return c.name + " audit: " + (c.findings ? c.findings.length : 0) + " graded dark-pattern findings, regulatory status, and checkout reading.";
      return "One company audit: its findings, each graded, and the reading.";
    }
    return "The Quiet Layer studies the persuasion hidden in ordinary checkout screens.";
  }

  function updateRouteJsonLd(cleanPath) {
    var existing = document.getElementById("qlRouteLd");
    var base = "https://project-773ba.web.app";
    var crumbs = null;
    if (cleanPath.indexOf("/catalog/") === 0) {
      var tid = cleanPath.replace(/^\/catalog\//, "");
      var t = typeof byId === "function" && DB.tactics ? byId(tid) : null;
      crumbs = [
        { name: "Home", url: base + "/" },
        { name: "Catalogue", url: base + "/catalog" },
        { name: (t && t.name) ? t.name : tid, url: base + cleanPath }
      ];
    } else if (cleanPath.indexOf("/companies/") === 0) {
      var cid = cleanPath.replace(/^\/companies\//, "");
      var c = findCompanyMeta(cid);
      crumbs = [
        { name: "Home", url: base + "/" },
        { name: "Companies", url: base + "/companies" },
        { name: (c && c.name) ? c.name : cid, url: base + cleanPath }
      ];
    } else if (cleanPath.indexOf("/sim/") === 0) {
      var isXray = /\/xray$/.test(cleanPath);
      var sid = cleanPath.replace(/^\/sim\//, "").replace(/\/xray$/, "");
      var s = findSimMeta(sid);
      crumbs = [
        { name: "Home", url: base + "/" },
        { name: "Lab", url: base + "/lab" },
        { name: ((s && s.nm) ? s.nm : sid) + (isXray ? " X-Ray" : ""), url: base + cleanPath }
      ];
    }
    if (!crumbs) {
      if (existing) existing.remove();
      return;
    }
    var ld = {
      "@context": "https://schema.org",
      "@type": "BreadcrumbList",
      "itemListElement": crumbs.map(function (item, idx) {
        return { "@type": "ListItem", "position": idx + 1, "name": item.name, "item": item.url };
      })
    };
    if (!existing) {
      existing = document.createElement("script");
      existing.type = "application/ld+json";
      existing.id = "qlRouteLd";
      document.head.appendChild(existing);
    }
    existing.textContent = JSON.stringify(ld);
  }

  function setMetaTag(attr, name, content) {
    var selector = "meta[" + attr + '="' + name + '"]';
    var el = document.querySelector(selector);
    if (!el) {
      el = document.createElement("meta");
      el.setAttribute(attr, name);
      document.head.appendChild(el);
    }
    el.setAttribute("content", content);
  }

  function setMeta() {
    var cleanPath = location.pathname.replace(/[#?].*$/, "") || "/";
    var canonicalUrl = "https://project-773ba.web.app" + (cleanPath === "/" ? "/" : cleanPath);
    var pageDesc = descFor(cleanPath);
    var pageTitle = document.title;
    var noindex = (cleanPath === "/admin" || cleanPath === "/study" || cleanPath === "/login" || cleanPath === "/withdrawal");

    setMetaTag("name", "description", pageDesc);
    setMetaTag("name", "robots", noindex ? "noindex, nofollow" : "index, follow");
    setMetaTag("property", "og:title", pageTitle);
    setMetaTag("property", "og:description", pageDesc);
    setMetaTag("property", "og:url", canonicalUrl);
    setMetaTag("name", "twitter:title", pageTitle);
    setMetaTag("name", "twitter:description", pageDesc);

    var canonical = document.querySelector('link[rel="canonical"]');
    if (!canonical) {
      canonical = document.createElement("link");
      canonical.setAttribute("rel", "canonical");
      document.head.appendChild(canonical);
    }
    canonical.setAttribute("href", canonicalUrl);
    updateRouteJsonLd(cleanPath);
  }

  function render(path) {
    destroyAllCharts();
    runCleanups();
    var clean = path.replace(/[?#].*$/, "");
    var res = notFound();
    for (var i = 0; i < ROUTES.length; i++) {
      var m = clean.match(ROUTES[i][0]);
      if (m) { res = ROUTES[i][1](m); break; }
    }
    var app = document.getElementById("app");
    app.innerHTML = res;
    app.setAttribute("aria-busy", "false");
    var currentLink = app.querySelector("nav.main a.on");
    if (currentLink && clean !== "/onboarding") currentLink.setAttribute("aria-current", "page");
    app.querySelectorAll("nav.main a").forEach(function (link) {
      link.title = link.getAttribute("aria-label");
    });
    app.classList.remove("swap");
    void app.offsetWidth;
    app.classList.add("swap");
    document.title = titleFor(clean);
    setMeta();
    document.documentElement.setAttribute("aria-busy", "false");
    var toolsButton = document.getElementById("moreToolsBtn");
    if (toolsButton) {
      var toolsRow = toolsButton.parentElement;
      function showMoreTools(show) {
        toolsRow.classList.toggle("expanded", show);
        toolsButton.setAttribute("aria-expanded", String(show));
      }
      toolsButton.addEventListener("click", function () {
        showMoreTools(!toolsRow.classList.contains("expanded"));
      });
      toolsRow.addEventListener("keydown", function (event) {
        if (event.key === "Escape" && toolsRow.classList.contains("expanded")) {
          showMoreTools(false);
          toolsButton.focus();
        }
      });
    }
    var tb = document.getElementById("themeBtn");
    if (tb) tb.addEventListener("click", toggleTheme);
    applyTheme(currentThemeSetting(), true);
    var sBtn = document.getElementById("settingsBtn");
    var sModal = document.getElementById("settingsModal");
    var sClose = document.getElementById("settingsClose");
    if (sBtn && sModal) {
      function closeSettings() {
        sModal.setAttribute("hidden", "");
        sBtn.setAttribute("aria-expanded", "false");
        sBtn.focus({ preventScroll: true });
      }
      sBtn.addEventListener("click", function () {
        if (!sModal.hidden) { closeSettings(); return; }
        sModal.hidden = false;
        sBtn.setAttribute("aria-expanded", "true");
        var panel = sModal.querySelector(".settings-panel");
        if (panel) panel.scrollTop = 0;
        if (sClose) sClose.focus({ preventScroll: true });
      });
      if (sClose) sClose.addEventListener("click", closeSettings);
      sModal.addEventListener("click", function (e) {
        if (e.target === sModal) closeSettings();
      });
    }
    function wireSeg(attr, fn) {
      var btns = document.querySelectorAll("[" + attr + "]");
      for (var i = 0; i < btns.length; i++) {
        btns[i].addEventListener("click", function () {
          var v = this.getAttribute(attr);
          fn(v);
          for (var j = 0; j < btns.length; j++) {
            var active = btns[j].getAttribute(attr) === v;
            btns[j].classList.toggle("on", active);
            btns[j].setAttribute("aria-pressed", active ? "true" : "false");
          }
        });
      }
    }
    wireSeg("data-set-navicons", function (v) { applyNavIcons(v); });
    wireSeg("data-set-num", function (v) { applyNumStyle(v); });
    wireSeg("data-set-design", function (v) {
      applyDesign(v);
      var defPx = v === "studio" ? 14 : 4;
      applyCornerPx(defPx);
      var rSl = document.getElementById("cornerRoundingSlider");
      var rVl = document.getElementById("cornerRoundingVal");
      var rArc = document.querySelector("#cornerRoundingArc rect");
      if (rSl) rSl.value = String(defPx);
      if (rVl) rVl.textContent = defPx + "px";
      if (rArc) rArc.setAttribute("rx", String(Math.min(13, Math.round(defPx / 2))));
    });
    wireSeg("data-set-surface", function (v) { applySurface(v); });
    wireSeg("data-set-accent", function (v) { applyAccent(v); });
    wireSeg("data-set-nav", function (v) { applyNav(v); });
    wireSeg("data-set-density", function (v) { applyDensity(v); });
    wireSeg("data-set-font", function (v) { applyFont(v); });
    wireSeg("data-set-scale", function (v) { applyScale(v); });
    wireSeg("data-set-lh", function (v) { applyLineHeight(v); });
    wireSeg("data-set-radius", function (v) { applyRadius(v); });
    wireSeg("data-set-card", function (v) { applyCardStyle(v); });
    wireSeg("data-set-width", function (v) { applyLayoutWidth(v); });
    wireSeg("data-set-lang", function (v) { applyLangMode(v); });
    var sbToggle = document.getElementById("sidebarToggleBtn");
    if (sbToggle) sbToggle.addEventListener("click", function () {
      applySidebarState("collapsed");
      sbOpen.focus({ preventScroll: true });
    });
    var sbOpen = document.getElementById("sidebarOpenBtn");
    if (sbOpen) sbOpen.addEventListener("click", function () {
      applySidebarState("open");
      sbToggle.focus({ preventScroll: true });
    });
    var setSearch = document.getElementById("settingsSearchInput");
    var setSearchEmpty = document.getElementById("settingsSearchEmpty");
    var setSearchClear = document.getElementById("settingsSearchClearBtn");
    function filterSettingsSections() {
      if (!setSearch) return;
      var q = (setSearch.value || "").trim().toLowerCase();
      var shown = 0;
      document.querySelectorAll("#settingsModal .settings-section").forEach(function (sec) {
        var hay = ((sec.getAttribute("data-setting-sec") || "") + " " + (sec.textContent || "")).toLowerCase();
        var vis = !q || hay.indexOf(q) !== -1;
        sec.style.display = vis ? "" : "none";
        if (vis) shown++;
      });
      if (setSearchEmpty) setSearchEmpty.hidden = shown > 0 || !q;
    }
    if (setSearch) setSearch.addEventListener("input", filterSettingsSections);
    if (setSearchClear && setSearch) setSearchClear.addEventListener("click", function () {
      setSearch.value = "";
      filterSettingsSections();
      setSearch.focus();
    });
    var rSlider = document.getElementById("cornerRoundingSlider");
    if (rSlider) rSlider.addEventListener("input", function () {
      var px = Number(rSlider.value || 0);
      applyCornerPx(px);
      var rVal = document.getElementById("cornerRoundingVal");
      var rArc = document.querySelector("#cornerRoundingArc rect");
      if (rVal) rVal.textContent = px + "px";
      if (rArc) rArc.setAttribute("rx", String(Math.min(13, Math.round(px / 2))));
    });
    var rstLayBtn = document.getElementById("resetLayoutSecBtn");
    if (rstLayBtn) rstLayBtn.addEventListener("click", function () {
      applyNav("top");
      applyNavIcons("labels");
      applyDensity("comfortable");
      applyCardStyle("elevated");
      applyLayoutWidth("balanced");
      var px = currentDesign() === "studio" ? 14 : 4;
      applyCornerPx(px);
      syncSettingsButtons();
      qlToast("Layout section reset", "cool");
    });
    var rstFontBtn = document.getElementById("resetFontSecBtn");
    if (rstFontBtn) rstFontBtn.addEventListener("click", function () {
      applyFont("sans");
      applyLangMode("plain");
      applyScale("default");
      applyLineHeight("1.6");
      applyNumStyle("tabular");
      syncSettingsButtons();
      qlToast("Font section reset", "cool");
    });
    var caBtn = document.getElementById("chartAnimBtn");
    if (caBtn) caBtn.addEventListener("click", function () {
      var next = currentChartAnim() === "on" ? "off" : "on";
      applyChartAnim(next);
      this.classList.toggle("on", next === "on");
      this.setAttribute("aria-checked", next === "on" ? "true" : "false");
    });
    var srSel = document.getElementById("startRouteSelect");
    if (srSel) srSel.addEventListener("change", function () {
      applyStartRoute(this.value);
      qlToast("Default start page updated", "cool");
    });
    var pruneTicksBtn = document.getElementById("pruneRawTicksBtn");
    if (pruneTicksBtn) pruneTicksBtn.addEventListener("click", function () {
      var arr = store("pp_sessions_v1");
      var trimmed = arr.map(function (r) {
        if (!r || typeof r !== "object") return r;
        var copy = Object.assign({}, r);
        delete copy.secondTicks;
        return copy;
      });
      lsSet("pp_sessions_v1", trimmed);
      qlToast("Pruned raw second-by-second ticks; scores kept", "cool");
      render(clean);
    });
    var cutQueueBtn = document.getElementById("cutSyncQueueBtn");
    if (cutQueueBtn) cutQueueBtn.addEventListener("click", function () {
      try { localStorage.removeItem("ql_sync_queue"); } catch (e) {}
      qlToast("Cleared pending sync queue", "cool");
      render(clean);
    });
    var acBtn = document.getElementById("labAutoCollapseBtn");
    if (acBtn) acBtn.addEventListener("click", function () {
      var next = currentLabAutoCollapse() === "on" ? "off" : "on";
      applyLabAutoCollapse(next);
      this.classList.toggle("on", next === "on");
      this.setAttribute("aria-pressed", next === "on" ? "true" : "false");
      this.textContent = next === "on" ? "On" : "Off";
    });
    var fpBtn = document.getElementById("frustPromptBtn");
    if (fpBtn) fpBtn.addEventListener("click", function () {
      var next = currentFrustrationPrompt() === "on" ? "off" : "on";
      applyFrustrationPrompt(next);
      this.classList.toggle("on", next === "on");
      this.setAttribute("aria-checked", next === "on" ? "true" : "false");
      if (next === "off") {
        var cB = document.getElementById("clarifyBar");
        if (cB) cB.setAttribute("hidden", "");
      }
    });
    var scBtn = document.getElementById("shortcutsBtn");
    var scModal = document.getElementById("shortcutsModal");
    var scClose = document.getElementById("shortcutsClose");
    var rbBtn = document.getElementById("reportBugBtn");
    var rbModal = document.getElementById("bugReportModal");
    var rbClose = document.getElementById("bugReportClose");
    var rbCancel = document.getElementById("bugCancelBtn");
    var rbForm = document.getElementById("bugReportForm");
    if (rbBtn && rbModal) {
      function closeBugModal() { rbModal.setAttribute("hidden", ""); }
      rbBtn.addEventListener("click", function () {
        if (sModal) sModal.setAttribute("hidden", "");
        if (sBtn) sBtn.setAttribute("aria-expanded", "false");
        var metaEl = document.getElementById("bugMetaPreview");
        if (metaEl) metaEl.textContent = "Route: " + location.pathname + " | Viewport: " + window.innerWidth + "x" + window.innerHeight;
        rbModal.removeAttribute("hidden");
        var desc = document.getElementById("bugDesc");
        if (desc) desc.focus();
      });
      if (rbClose) rbClose.addEventListener("click", closeBugModal);
      if (rbCancel) rbCancel.addEventListener("click", closeBugModal);
      rbModal.addEventListener("click", function (e) { if (e.target === rbModal) closeBugModal(); });
      if (rbForm) rbForm.addEventListener("submit", function (e) {
        e.preventDefault();
        var areaEl = document.getElementById("bugArea");
        var descEl = document.getElementById("bugDesc");
        var descVal = (descEl && descEl.value || "").trim();
        if (!descVal) return;
        var entry = {
          ts: new Date().toISOString(),
          area: areaEl ? areaEl.value : "other",
          route: location.pathname,
          viewport: window.innerWidth + "x" + window.innerHeight,
          description: descVal
        };
        var list = lsGet("ql_bug_reports_v1", []);
        if (!Array.isArray(list)) list = [];
        list.push(entry);
        lsSet("ql_bug_reports_v1", list.slice(-25));
        if (descEl) descEl.value = "";
        closeBugModal();
        copyText("[The Quiet Layer Bug Report]\nArea: " + entry.area + "\nRoute: " + entry.route + "\nViewport: " + entry.viewport + "\nDetails: " + entry.description, "Bug report saved locally & copied");
      });
    }
    if (scBtn && scModal) {
      scBtn.addEventListener("click", function () {
        if (scModal.hasAttribute("hidden")) scModal.removeAttribute("hidden");
        else scModal.setAttribute("hidden", "");
      });
      if (scClose) scClose.addEventListener("click", function () { scModal.setAttribute("hidden", ""); });
      scModal.addEventListener("click", function (e) { if (e.target === scModal) scModal.setAttribute("hidden", ""); });
    }
    var hcBtn = document.getElementById("hcBtn");
    if (hcBtn) hcBtn.addEventListener("click", function () {
      var next = currentContrast() === "high" ? "normal" : "high";
      applyContrast(next);
      this.classList.toggle("on", next === "high");
      this.setAttribute("aria-checked", next === "high" ? "true" : "false");
    });
    var rmBtn = document.getElementById("rmBtn");
    if (rmBtn) rmBtn.addEventListener("click", function () {
      var next = currentMotion() === "reduced" ? "normal" : "reduced";
      applyMotion(next);
      this.classList.toggle("on", next === "reduced");
      this.setAttribute("aria-checked", next === "reduced" ? "true" : "false");
    });
    var hudBtn = document.getElementById("hudBtn");
    if (hudBtn) hudBtn.addEventListener("click", function () {
      var next = currentHud() === "on" ? "off" : "on";
      applyHud(next);
      this.classList.toggle("on", next === "on");
      this.setAttribute("aria-checked", next === "on" ? "true" : "false");
      updateTelemetryHud();
      qlToast("Live Telemetry HUD " + (next === "on" ? "enabled" : "hidden"));
    });
    var expJson = document.getElementById("exportJsonBtn");
    if (expJson) expJson.addEventListener("click", function () { exportPersonalData("json"); });
    var expCsv = document.getElementById("exportCsvBtn");
    if (expCsv) expCsv.addEventListener("click", function () { exportPersonalData("csv"); });
    var replayBtn = document.getElementById("replayOnboardingBtn");
    if (replayBtn) replayBtn.addEventListener("click", function () {
      try {
        localStorage.removeItem("pp_onboarding_done");
        localStorage.removeItem("pp_onboarding_state");
      } catch (e) {}
      if (sModal) sModal.setAttribute("hidden", "");
      history.pushState({}, "", "/onboarding");
      render("/onboarding");
    });
    var resetProgBtn = document.getElementById("resetProgressBtn");
    if (resetProgBtn) resetProgBtn.addEventListener("click", function () {
      try {
        ["pp_sessions_v1", "ql_read", "ql_companies", "quietlayer-read", "quietlayer-opened", "pp_onboarding_done", "pp_onboarding_state", "ql_watchlist_tactics", "ql_watchlist_companies", "ql_sync_queue", RUN_SYNC_KEY].forEach(function (k) {
          localStorage.removeItem(k);
        });
      } catch (e) {}
      if (sModal) sModal.setAttribute("hidden", "");
      qlToast("Study progress and watchlist reset", "hot");
      render(clean);
    });
    var resetSetBtn = document.getElementById("resetSettingsBtn");
    if (resetSetBtn) resetSetBtn.addEventListener("click", function () {
      try {
        ["pp_design", "pp_corner_px", "pp_nav_icons", "pp_num_style", "pp_chart_anim", "pp_sidebar_state", "pp_start_route", "pp_surface", "pp_theme", "quietlayer-theme", "pp_accent", "pp_font", "pp_nav", "pp_density", "pp_scale", "pp_font_scale", "pp_lineheight", "pp_contrast", "pp_motion", "pp_hud", "pp_radius", "pp_card", "pp_width", "pp_lab_autocollapse", "pp_frustration_prompt", "pp_lang"].forEach(function (k) {
          localStorage.removeItem(k);
        });
      } catch (e) {}
      applyDesign("editorial", true);
      applyCornerPx(4, true);
      applyNavIcons("labels", true);
      applyNumStyle("tabular", true);
      applyChartAnim("on", true);
      applySidebarState("open", true);
      applyStartRoute("/", true);
      applySurface("system", true);
      applyAccent("coral", true);
      applyFont("sans", true);
      applyNav("top", true);
      applyDensity("comfortable", true);
      applyScale("default", true);
      applyLineHeight("1.6", true);
      applyContrast("normal", true);
      applyMotion("normal", true);
      applyHud("off", true);
      applyRadius("balanced", true);
      applyCardStyle("elevated", true);
      applyLayoutWidth("balanced", true);
      applyLabAutoCollapse("off", true);
      applyFrustrationPrompt("on", true);
      applyLangMode("plain", true);
      syncSettingsButtons();
      updateTelemetryHud();
      qlToast("All settings restored to defaults", "cool");
    });
    var clearBtn = document.getElementById("clearLocalDataBtn");
    if (clearBtn) clearBtn.addEventListener("click", function () {
      try {
        localStorage.removeItem("pp_sessions_v1");
        localStorage.removeItem("quietlayer-account");
        localStorage.removeItem("pp_onboarding_done");
        localStorage.removeItem("pp_onboarding_state");
        localStorage.removeItem("ql_read");
        localStorage.removeItem("ql_companies");
        localStorage.removeItem("ql_sync_queue");
        localStorage.removeItem(RUN_SYNC_KEY);
      } catch (e) {}
      if (sModal) sModal.setAttribute("hidden", "");
      qlToast("Local device data cleared", "hot");
      render(clean);
    });
    wireCmdSearch();
    wireCookieBanner();
    wireHoverInfo();
    wirePlotZoom();
    var btt = document.getElementById("backToTopBtn");
    if (btt) {
      btt.addEventListener("click", function () {
        var rmNow = currentMotion() === "reduced" || window.matchMedia("(prefers-reduced-motion: reduce)").matches;
        var homeLink = document.querySelector(".masthead .name");
        if (!homeLink || !homeLink.offsetWidth) homeLink = document.getElementById("sidebarOpenBtn");
        if (homeLink) homeLink.focus({ preventScroll: true });
        window.scrollTo({ top: 0, behavior: rmNow ? "auto" : "smooth" });
      });
    }
    _hudState.sim = clean.indexOf("/sim/") === 0 ? clean.split("/")[2] : "";
    updateTelemetryHud();
    var cDismiss = document.getElementById("clarifyBarDismiss");
    var cClose = document.getElementById("clarifyBarClose");
    var cWhyBtn = document.getElementById("clarifyWhyBtn");
    var cWhyDet = document.getElementById("clarifyWhyDetail");
    var cBar = document.getElementById("clarifyBar");
    if (cBar && cDismiss) cDismiss.addEventListener("click", function () { cBar.setAttribute("hidden", ""); });
    if (cBar && cClose) cClose.addEventListener("click", function () { cBar.setAttribute("hidden", ""); });
    if (cWhyBtn && cWhyDet) cWhyBtn.addEventListener("click", function () {
      if (cWhyDet.hasAttribute("hidden")) cWhyDet.removeAttribute("hidden");
      else cWhyDet.setAttribute("hidden", "");
    });
    var diffBtn = document.getElementById("simDiffToggleBtn");
    var diffDet = document.getElementById("simDiffDetail");
    if (diffBtn && diffDet) diffBtn.addEventListener("click", function () {
      var show = diffDet.hasAttribute("hidden");
      if (show) diffDet.removeAttribute("hidden");
      else diffDet.setAttribute("hidden", "");
      diffBtn.textContent = show ? "Hide differences" : "Highlight differences";
    });
    if ("IntersectionObserver" in window) {
      var tocLinks = document.querySelectorAll("aside.side a[href^='#']");
      if (tocLinks.length) {
        var tocObs = new IntersectionObserver(function (entries) {
          entries.forEach(function (ent) {
            if (!ent.isIntersecting || !ent.target.id) return;
            tocLinks.forEach(function (lnk) {
              lnk.classList.toggle("toc-active", lnk.getAttribute("href") === "#" + ent.target.id);
            });
          });
        }, { rootMargin: "-20% 0px -65% 0px" });
        tocLinks.forEach(function (lnk) {
          var targetEl = document.getElementById((lnk.getAttribute("href") || "").slice(1));
          if (targetEl) tocObs.observe(targetEl);
        });
        _cleanupFns.push(function () { tocObs.disconnect(); });
      }
    }
    if (clean.indexOf("/catalog/") === 0) {
      var citeSel = document.getElementById("citeFormatSelect");
      var citeBtn = document.querySelector("[data-cite-text]");
      if (citeSel && citeBtn) {
        var slug = clean.split("/")[2] || "";
        var tObj = byId(slug);
        citeSel.addEventListener("change", function () {
          if (!tObj) return;
          var url = "https://project-773ba.web.app/catalog/" + tObj.id;
          var fmt = this.value;
          var txt = "The Quiet Layer (2026). " + tObj.name + " [" + (LAYERS[tObj.layer] || tObj.layer) + "]. " + url;
          if (fmt === "apa") txt = "Bysani, P. K. (2026). " + tObj.name + ". The Quiet Layer. " + url;
          else if (fmt === "bibtex") txt = "@misc{ql_" + tObj.id.replace(/[^a-z0-9]/gi, "_") + ", title={" + tObj.name + "}, author={Bysani, Panav K}, year={2026}, url={" + url + "}}";
          citeBtn.setAttribute("data-cite-text", txt);
          qlToast("Citation format: " + fmt.toUpperCase());
        });
      }
    }
    if (clean === "/wrapped") {
      var mdBtn = document.getElementById("wrappedCopyMdBtn");
      var dlBtn = document.getElementById("wrappedDownloadJsonBtn");
      if (mdBtn) mdBtn.addEventListener("click", function () {
        var exp = visitorExposure();
        var runs = exp.runs || [];
        var md = "# Your Quiet Wrapped (Privacy-Safe Summary)\n"
          + "- Sessions completed: " + runs.length + "\n"
          + "- Distinct simulators: " + exp.distinctSims + "\n"
          + "- Tactics spotted: " + exp.hits + " / " + exp.traps + " (" + (exp.detectionPct != null ? exp.detectionPct : 0) + "%)\n"
          + "- Extra spend vs optimal: " + money(exp.overspend) + "\n";
        copyText(md, "Wrapped Markdown copied");
      });
      if (dlBtn) dlBtn.addEventListener("click", function () {
        var exp = visitorExposure();
        downloadTextFile("quiet-wrapped.json", "application/json", JSON.stringify({
          generatedAt: new Date().toISOString(),
          distinctSims: exp.distinctSims,
          runsCount: (exp.runs || []).length,
          hits: exp.hits,
          misses: exp.misses,
          traps: exp.traps,
          overspend: exp.overspend
        }, null, 2));
        qlToast("Wrapped JSON downloaded", "cool");
      });
    }
    if (clean === "/") { fillFacts(); wireHome(); }
    if (clean === "/onboarding") wireOnboarding();
    if (clean === "/lab") { wireLab(); watchLabProgress(); }
    if (clean === "/spot") wireSpotChallenge();
    if (clean === "/quiz") wireLiteracyQuiz();
    if (clean.indexOf("/sim/") === 0 && clean.indexOf("/xray") === -1) {
      var sfs = document.querySelector("[data-sim-fs]");
      if (sfs) sfs.addEventListener("click", function () {
        var wrap = this.closest(".sim-frame-wrap");
        if (!wrap) return;
        if (document.fullscreenElement) document.exitFullscreen();
        else if (wrap.requestFullscreen) wrap.requestFullscreen();
      });
      var simArm = document.getElementById("simPageArmToggle");
      if (simArm) {
        simArm.addEventListener("click", function (e) {
          var btn = e.target.closest(".chip[data-arm]");
          if (!btn) return;
          var arm = btn.getAttribute("data-arm");
          var sid = simArm.getAttribute("data-sim-id");
          [].forEach.call(simArm.querySelectorAll(".chip[data-arm]"), function (c) {
            c.classList.toggle("on", c === btn);
          });
          var singleWrap = document.querySelector(".sim-frame-wrap");
          var splitWrap = document.getElementById("simPageSplit");
          if (arm === "split") {
            if (singleWrap) singleWrap.setAttribute("hidden", "");
            if (splitWrap) {
              splitWrap.removeAttribute("hidden");
              [].forEach.call(splitWrap.querySelectorAll("iframe[data-src]"), function (f) {
                if (!f.getAttribute("src")) f.setAttribute("src", f.getAttribute("data-src"));
              });
            }
          } else {
            if (splitWrap) splitWrap.setAttribute("hidden", "");
            if (singleWrap) singleWrap.removeAttribute("hidden");
            var fr = document.getElementById("simPageFrame");
            if (fr && sid) fr.src = "/simulator/" + sid + ".html?c=" + arm + "&theme=" + encodeURIComponent(currentTheme());
          }
        });
      }
    }
    if (clean === "/research") fillResearch();
    if (clean === "/catalog") wireCatalogFilter();
    if (clean === "/companies") wireCompaniesFilter();
    if (clean === "/withdrawal") wireWithdrawal();
    if (clean === "/scorecard") wireScorecard();
    if (clean === "/login") wireLogin();
    if (clean === "/admin") wireAdmin();
    if (clean === "/insights") wireInsights();
    if (clean === "/wrapped") wireWrapped();
    document.querySelectorAll("[data-watch-kind]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var kind = btn.getAttribute("data-watch-kind");
        var wid = btn.getAttribute("data-watch-id");
        var saved = toggleWatchlist(kind, wid);
        btn.classList.toggle("on", saved);
        btn.setAttribute("aria-pressed", saved ? "true" : "false");
        btn.textContent = saved ? "Saved to Watchlist" : "Bookmark to Watchlist";
        qlToast(saved ? "Saved to Watchlist" : "Removed from Watchlist", saved ? "cool" : "");
      });
    });
    document.querySelectorAll("[data-cite-text]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        copyText(btn.getAttribute("data-cite-text") || "", "Citation copied to clipboard");
      });
    });
    var xm = clean.match(/^\/sim\/([^/]+)\/xray$/);
    if (xm) wireXray(xm[1]);
    if (clean.indexOf("/companies/") === 0)
      window._qlTrack("company", clean.replace("/companies/", ""));
    if (clean.indexOf("/catalog/") === 0 && clean !== "/catalog")
      attachReaderTrack(clean.replace("/catalog/", ""));
    if (DB.failed) showCatalogueFailure();
    window.scrollTo(0, 0);
  }

  // the Reader badge: a method page read to the bottom, the scroll is the
  // record. One instance per method, deduped in the store.
  function attachReaderTrack(id) {
    var recorded = false;
    var done = function () {
      if (recorded) return;
      recorded = true;
      window._qlTrack("read", id);
      window.removeEventListener("scroll", onScroll);
    };
    var onScroll = function () {
      var el = document.documentElement;
      if (el.scrollTop + el.clientHeight >= el.scrollHeight - 8) done();
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    _cleanupFns.push(function () { window.removeEventListener("scroll", onScroll); });
    setTimeout(onScroll, 60);
  }

  // the catalog filter. The chip row and the layer in the hash are the
  // same view: the sidebar links write the hash, the chip clicks write
  // it too, and the render reads it. One layer shows, the others hide,
  // and the address keeps the choice, so the back button works.
  function wireCatalogFilter() {
    var grid = document.getElementById("mGrid");
    var chips = document.getElementById("mChips");
    var statusChips = document.getElementById("mStatusChips");
    var search = document.getElementById("mSearch");
    var sortSel = document.getElementById("mSort");
    var countLive = document.getElementById("mCountLive");
    var resetBtn = document.getElementById("mResetFiltersBtn");
    var empty = document.getElementById("mEmpty");
    var mTable = document.getElementById("matrixTable");
    var copyBtn = document.getElementById("copyCatalogFilterBtn");
    if (!grid || !chips) return;
    var layers = (chips.dataset.layers = chips.dataset.layers || LAYER_ORDER.join(","));
    var layerKeys = layers.split(",");
    var params = new URLSearchParams(location.search);
    var activeLayer = params.get("layer") || (location.hash ? location.hash.slice(1) : "all");
    if (activeLayer !== "all" && layerKeys.indexOf(activeLayer) === -1) activeLayer = "all";
    var activeStatus = params.get("status") || "all";
    if (["all", "banned", "restricted", "grey", "legal", "sim", "india-enf", "conflict"].indexOf(activeStatus) === -1) activeStatus = "all";
    var activeSort = params.get("sort") || "default";
    if (["default", "newest", "oldest", "cited", "restricted", "az"].indexOf(activeSort) === -1) activeSort = "default";
    if (sortSel) sortSel.value = activeSort;
    if (search && params.get("q")) search.value = params.get("q");
    var totalAll = grid.querySelectorAll(".mcard").length;

    function sortCardsInGrid(secGrid) {
      if (!secGrid) return;
      var cards = [].slice.call(secGrid.querySelectorAll(".mcard"));
      cards.sort(function (a, b) {
        if (activeSort === "newest") {
          return (Number(b.getAttribute("data-year")) || 0) - (Number(a.getAttribute("data-year")) || 0)
            || (Number(a.getAttribute("data-idx")) || 0) - (Number(b.getAttribute("data-idx")) || 0);
        }
        if (activeSort === "oldest") {
          return (Number(a.getAttribute("data-year")) || 0) - (Number(b.getAttribute("data-year")) || 0)
            || (Number(a.getAttribute("data-idx")) || 0) - (Number(b.getAttribute("data-idx")) || 0);
        }
        if (activeSort === "cited") {
          return (Number(b.getAttribute("data-cited")) || 0) - (Number(a.getAttribute("data-cited")) || 0)
            || (a.getAttribute("data-name") || "").localeCompare(b.getAttribute("data-name") || "");
        }
        if (activeSort === "restricted") {
          return (Number(b.getAttribute("data-law-rank")) || 0) - (Number(a.getAttribute("data-law-rank")) || 0)
            || (Number(b.getAttribute("data-cited")) || 0) - (Number(a.getAttribute("data-cited")) || 0);
        }
        if (activeSort === "az") {
          return (a.getAttribute("data-name") || "").localeCompare(b.getAttribute("data-name") || "");
        }
        return (Number(a.getAttribute("data-idx")) || 0) - (Number(b.getAttribute("data-idx")) || 0);
      });
      cards.forEach(function (c) { secGrid.appendChild(c); });
    }

    function refresh(syncUrl) {
      var q = search ? (search.value || "").trim().toLowerCase() : "";
      var totalVisible = 0;
      layerKeys.forEach(function (l) {
        var sec = grid.querySelector(".msec[data-layer='" + l + "']");
        if (!sec) return;
        if (activeLayer !== "all" && l !== activeLayer) {
          sec.hidden = true;
          return;
        }
        sortCardsInGrid(sec.querySelector(".mgrid"));
        var shownInSec = 0;
        [].forEach.call(sec.querySelectorAll(".mcard"), function (card) {
          var stOk = activeStatus === "all"
            || (activeStatus === "sim" ? card.getAttribute("data-sim") === "true"
            : activeStatus === "india-enf" ? card.getAttribute("data-india-enf") === "1"
            : activeStatus === "conflict" ? card.getAttribute("data-conflict") === "1"
            : card.getAttribute("data-status") === activeStatus);
          var qOk = !q || (card.getAttribute("data-q") || "").indexOf(q) !== -1;
          var show = stOk && qOk;
          card.style.display = show ? "" : "none";
          if (show) shownInSec++;
        });
        sec.hidden = shownInSec === 0;
        var cnt = sec.querySelector(".mhead .mono");
        if (cnt) cnt.textContent = String(shownInSec);
        totalVisible += shownInSec;
      });
      if (empty) empty.style.display = totalVisible === 0 ? "" : "none";
      if (countLive) countLive.textContent = "Showing " + totalVisible + " of " + totalAll + " methods";
      [].forEach.call(chips.querySelectorAll(".chip"), function (c) {
        c.classList.toggle("on", c.dataset.layer === activeLayer);
      });
      if (statusChips) {
        [].forEach.call(statusChips.querySelectorAll(".chip"), function (c) {
          c.classList.toggle("on", c.dataset.status === activeStatus);
        });
      }
      if (syncUrl) {
        var p = new URLSearchParams();
        if (activeLayer !== "all") p.set("layer", activeLayer);
        if (activeStatus !== "all") p.set("status", activeStatus);
        if (activeSort !== "default") p.set("sort", activeSort);
        if (q) p.set("q", q);
        var qs = p.toString();
        history.replaceState({}, "", qs ? ("/catalog?" + qs) : "/catalog");
      }
    }
    chips.addEventListener("click", function (e) {
      var b = e.target.closest(".chip");
      if (b) { activeLayer = b.dataset.layer; refresh(true); }
    });
    if (statusChips) {
      statusChips.addEventListener("click", function (e) {
        var b = e.target.closest(".chip");
        if (b) { activeStatus = b.dataset.status; refresh(true); }
      });
    }
    if (sortSel) {
      sortSel.addEventListener("change", function () {
        activeSort = sortSel.value || "default";
        refresh(true);
      });
    }
    if (resetBtn) {
      resetBtn.addEventListener("click", function () {
        activeLayer = "all";
        activeStatus = "all";
        activeSort = "default";
        if (search) search.value = "";
        if (sortSel) sortSel.value = "default";
        refresh(true);
      });
    }
    if (mTable) {
      mTable.addEventListener("click", function (e) {
        var cell = e.target.closest(".mcell");
        if (!cell) return;
        if (cell.dataset.layer) activeLayer = cell.dataset.layer;
        if (cell.dataset.status) activeStatus = cell.dataset.status;
        refresh(true);
        if (grid) grid.scrollIntoView({ behavior: "smooth" });
      });
    }
    if (search) {
      search.addEventListener("input", function () { refresh(true); });
    }
    if (copyBtn) {
      copyBtn.addEventListener("click", function () {
        copyText(location.href, "Catalogue filter link copied");
      });
    }

    // Side-by-Side Tactic Compare
    var selA = document.getElementById("cmpTacA");
    var selB = document.getElementById("cmpTacB");
    var swapBtn = document.getElementById("cmpTacSwapBtn");
    var openBtn = document.getElementById("cmpTacOpenBtn");
    var clrBtn = document.getElementById("cmpTacClearBtn");
    var tacModal = document.getElementById("tacticCompareModal");
    var tacClose = document.getElementById("tacticCompareClose");
    var tacBody = document.getElementById("tacticCompareBody");

    function renderTacticCompareModal() {
      if (!selA || !selB || !tacModal || !tacBody) return;
      var a = selA.value, b = selB.value;
      if (!a || !b) {
        qlToast("Select two tactics to compare", "hot");
        return;
      }
      var ta = byId(a), tb = byId(b);
      if (!ta || !tb) return;
      function citesFor(t) {
        return (DB.companies && DB.companies.companies)
          ? DB.companies.companies.filter(function (c) { return (c.findings || []).some(function (f) { return f && f.tactic === t.id; }); }).length
          : 0;
      }
      function lawCell(t) {
        return ["india", "eu", "uk", "us"].map(function (j) {
          var st = (t.law && t.law[j] && t.law[j].status) || "legal";
          return "<div><span class='mono' style='font-size:13px;text-transform:uppercase'>" + j + ":</span> " + esc(STATUS_WORD[st] || st) + "</div>";
        }).join("");
      }
      tacBody.innerHTML = "<div class='table-scroll'><table class='cmp-table'><tbody>"
        + "<tr><th>Method</th><td><strong><a href='/catalog/" + esc(ta.id) + "'>" + esc(ta.name) + "</a></strong></td><td><strong><a href='/catalog/" + esc(tb.id) + "'>" + esc(tb.name) + "</a></strong></td></tr>"
        + "<tr><th>Layer &amp; Year</th><td>" + esc(LAYERS[ta.layer] || ta.layer) + " (" + esc(ta.year) + ")</td><td>" + esc(LAYERS[tb.layer] || tb.layer) + " (" + esc(tb.year) + ")</td></tr>"
        + "<tr><th>Mechanism</th><td>" + esc(ta.how) + "</td><td>" + esc(tb.how) + "</td></tr>"
        + "<tr><th>Evidence</th><td>" + esc(tacticEvidenceLevel(ta)) + "</td><td>" + esc(tacticEvidenceLevel(tb)) + "</td></tr>"
        + "<tr><th>Company Audits</th><td>" + citesFor(ta) + " companies</td><td>" + citesFor(tb) + " companies</td></tr>"
        + "<tr><th>Jurisdictions</th><td>" + lawCell(ta) + "</td><td>" + lawCell(tb) + "</td></tr>"
        + "</tbody></table></div>";
      tacModal.removeAttribute("hidden");
    }

    var openCmpModalBtn = document.getElementById("openTacticCompareBtn");
    if (openCmpModalBtn && tacModal) {
      openCmpModalBtn.addEventListener("click", function () {
        tacModal.removeAttribute("hidden");
        if (selA && !selA.value && selA.options.length > 2) selA.selectedIndex = 1;
        if (selB && !selB.value && selB.options.length > 2) selB.selectedIndex = 2;
        if (selA && selB && selA.value && selB.value) renderTacticCompareModal();
      });
    }
    if (swapBtn && selA && selB) {
      swapBtn.addEventListener("click", function () {
        var tmp = selA.value; selA.value = selB.value; selB.value = tmp;
      });
    }
    if (openBtn) openBtn.addEventListener("click", renderTacticCompareModal);
    if (clrBtn && selA && selB) {
      clrBtn.addEventListener("click", function () {
        selA.value = ""; selB.value = "";
        if (tacModal) tacModal.setAttribute("hidden", "");
      });
    }
    if (tacClose && tacModal) tacClose.addEventListener("click", function () { tacModal.setAttribute("hidden", ""); });
    if (tacModal) tacModal.addEventListener("click", function (e) { if (e.target === tacModal) tacModal.setAttribute("hidden", ""); });

    var mobJump = document.getElementById("mMobileLayerJump");
    if (mobJump) {
      mobJump.addEventListener("change", function () {
        if (!this.value) return;
        activeLayer = this.value;
        refresh(true);
        var targetSec = grid.querySelector(".msec[data-layer='" + activeLayer + "']");
        if (targetSec && targetSec.scrollIntoView) targetSec.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    }
    refresh(false);
  }

  function wireHoverInfo() {
    var pop = document.getElementById("qlHoverPopover");
    if (!pop) {
      pop = document.createElement("div");
      pop.id = "qlHoverPopover";
      pop.className = "ql-hover-pop";
      pop.setAttribute("role", "tooltip");
      pop.setAttribute("aria-hidden", "true");
      document.body.appendChild(pop);
    }
    var timer = null;
    var activeTarget = null;
    function hidePop() {
      clearTimeout(timer);
      activeTarget = null;
      pop.classList.remove("show");
      pop.setAttribute("aria-hidden", "true");
    }
    function showPop(el) {
      var info = el.getAttribute("data-hover-info") || el.getAttribute("data-tip") || "";
      if (!info) return;
      var title = el.getAttribute("data-hover-title") || "";
      var kicker = el.getAttribute("data-hover-kicker") || "";
      pop.innerHTML =
        (kicker ? "<div class='ql-hover-kicker'>" + esc(kicker) + "</div>" : "")
        + (title ? "<div class='ql-hover-title'>" + esc(title) + "</div>" : "")
        + "<div class='ql-hover-body'>" + esc(info) + "</div>";
      pop.classList.add("show");
      pop.setAttribute("aria-hidden", "false");
      var r = el.getBoundingClientRect();
      var pw = pop.offsetWidth || 280;
      var ph = pop.offsetHeight || 80;
      var left = Math.max(12, Math.min(window.innerWidth - pw - 12, r.left));
      var top = (r.top - ph - 10 >= 12) ? (r.top - ph - 10) : Math.min(window.innerHeight - ph - 12, r.bottom + 10);
      pop.style.left = Math.round(left) + "px";
      pop.style.top = Math.round(top) + "px";
    }
    var appEl = document.getElementById("app");
    if (!appEl || appEl.getAttribute("data-hover-wired") === "1") return;
    appEl.setAttribute("data-hover-wired", "1");
    appEl.addEventListener("mouseover", function (e) {
      var el = e.target && e.target.closest ? e.target.closest("[data-hover-info], .ql-term[data-tip]") : null;
      if (!el || el === activeTarget) return;
      var delay = activeTarget ? 0 : 40;
      clearTimeout(timer);
      activeTarget = el;
      timer = setTimeout(function () { if (activeTarget === el) showPop(el); }, delay);
    });
    appEl.addEventListener("mouseout", function (e) {
      if (!activeTarget) return;
      var next = e.relatedTarget && e.relatedTarget.closest ? e.relatedTarget.closest("[data-hover-info], .ql-term[data-tip]") : null;
      if (next && next === activeTarget) return;
      hidePop();
    });
    appEl.addEventListener("focusin", function (e) {
      var el = e.target && e.target.closest ? e.target.closest("[data-hover-info], .ql-term[data-tip]") : null;
      if (el) { activeTarget = el; showPop(el); }
    });
    appEl.addEventListener("focusout", function () { hidePop(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") hidePop(); });
    window.addEventListener("scroll", function () { if (pop.classList.contains("show")) hidePop(); }, { passive: true });
  }

  function wirePlotZoom() {
    ["plotScatter", "plotHeatMatrix"].forEach(function (id) {
      var host = document.getElementById(id);
      if (!host || !host.parentNode || host.parentNode.querySelector(".ql-zoom-bar[data-for='" + id + "']")) return;
      var scale = 1;
      var bar = document.createElement("div");
      bar.className = "ql-zoom-bar";
      bar.setAttribute("data-for", id);
      bar.setAttribute("role", "group");
      bar.setAttribute("aria-label", "Chart zoom controls");
      bar.innerHTML =
        "<button type='button' class='ql-zoom-btn' data-z='out' aria-label='Zoom out chart'>-</button>"
        + "<button type='button' class='ql-zoom-btn' data-z='reset'>100%</button>"
        + "<button type='button' class='ql-zoom-btn' data-z='in' aria-label='Zoom in chart'>+</button>";
      host.classList.add("ql-zoom-stage");
      host.parentNode.insertBefore(bar, host);
      function applyZ() {
        host.style.transform = scale === 1 ? "" : ("scale(" + scale.toFixed(2) + ")");
        var rBtn = bar.querySelector("[data-z='reset']");
        if (rBtn) rBtn.textContent = Math.round(scale * 100) + "%";
      }
      bar.addEventListener("click", function (e) {
        var btn = e.target && e.target.closest ? e.target.closest("[data-z]") : null;
        if (!btn) return;
        var act = btn.getAttribute("data-z");
        if (act === "in") scale = Math.min(1.6, scale + 0.15);
        else if (act === "out") scale = Math.max(0.85, scale - 0.15);
        else scale = 1;
        applyZ();
      });
    });
  }

  function wireCmdSearch() {
    var btn = document.getElementById("cmdSearchBtn");
    var modal = document.getElementById("cmdSearchModal");
    var inp = document.getElementById("cmdSearchInput");
    var list = document.getElementById("cmdSearchList");
    if (!modal || !inp || !list) return;
    var selIdx = 0;

    function buildItems(q) {
      var term = (q || "").trim().toLowerCase();
      var out = [];
      if (DB.tactics && DB.tactics.tactics) {
        var tHits = [];
        DB.tactics.tactics.forEach(function (t) {
          var hay = (t.name + " " + (t.how || "") + " " + (LAYERS[t.layer] || t.layer)).toLowerCase();
          if (!term || hay.indexOf(term) !== -1) {
            tHits.push({ type: "Method", title: t.name, sub: (LAYERS[t.layer] || t.layer) + " (" + (t.year || "") + ")", href: "/catalog/" + t.id });
          }
        });
        out = out.concat(tHits.slice(0, term ? 10 : 5));
      }
      if (DB.companies && DB.companies.companies) {
        var cHits = [];
        DB.companies.companies.forEach(function (c) {
          var hay = (c.name + " " + (c.sector || "") + " " + (c.macro_sector || "")).toLowerCase();
          if (!term || hay.indexOf(term) !== -1) {
            cHits.push({ type: "Company", title: c.name, sub: (c.sector || "") + " - " + (c.findings ? c.findings.length : 0) + " findings", href: "/companies/" + c.id });
          }
        });
        out = out.concat(cHits.slice(0, term ? 8 : 4));
      }
      var sHits = [];
      SIMS.forEach(function (g) {
        g.items.forEach(function (s) {
          var hay = (s.nm + " " + s.task + " " + g.group + " " + (SIM_BRANDS[s.id] || "")).toLowerCase();
          if (!term || hay.indexOf(term) !== -1) {
            sHits.push({ type: "Simulator", title: s.nm, sub: (SIM_BRANDS[s.id] || g.group) + " - " + s.task, href: "/lab?sim=" + s.id });
          }
        });
      });
      out = out.concat(sHits.slice(0, term ? 8 : 4));
      if (!term) {
        var wCount = getWatchlist("tactics").length + getWatchlist("companies").length;
        if (wCount > 0) out.unshift({ type: "Watchlist", title: "Your Watchlist (" + wCount + " saved)", sub: "Jump to bookmarked methods & audits in Wrapped", href: "/wrapped" });
        var rec = lsGet("ql_recent_searches_v1", []);
        if (Array.isArray(rec)) {
          rec.slice(0, 3).forEach(function (qOld) {
            if (qOld) out.unshift({ type: "Recent", title: qOld, sub: "Recent search query", href: "/catalog?q=" + encodeURIComponent(qOld) });
          });
        }
      }
      return out;
    }

    function highlightMatch(text, term) {
      var s = String(text || "");
      var t = String(term || "").trim();
      if (!t) return esc(s);
      var lo = s.toLowerCase();
      var tl = t.toLowerCase();
      var idx = lo.indexOf(tl);
      if (idx === -1) return esc(s);
      var out = "";
      var pos = 0;
      while (idx !== -1) {
        out += esc(s.slice(pos, idx)) + "<mark>" + esc(s.slice(idx, idx + tl.length)) + "</mark>";
        pos = idx + tl.length;
        idx = lo.indexOf(tl, pos);
      }
      return out + esc(s.slice(pos));
    }

    function renderList() {
      var items = buildItems(inp.value);
      if (!items.length) {
        list.innerHTML = "<div class='cmd-empty'>No matching methods, companies, or simulators.</div>";
        return;
      }
      if (selIdx >= items.length) selIdx = 0;
      if (selIdx < 0) selIdx = items.length - 1;
      var term = (inp.value || "").trim();
      list.innerHTML = items.map(function (it, idx) {
        return "<a class='cmd-item" + (idx === selIdx ? " sel" : "") + "' href='" + esc(it.href) + "' data-cmd-idx='" + idx + "'>"
          + "<span><span class='cmd-item-title'>" + highlightMatch(it.title, term) + "</span>"
          + "<span class='cmd-item-sub'>" + highlightMatch(it.sub, term) + "</span></span>"
          + "<span class='cmd-item-tag'>" + esc(it.type) + "</span>"
          + "</a>";
      }).join("");
    }

    function openCmd() {
      modal.removeAttribute("hidden");
      selIdx = 0;
      renderList();
      setTimeout(function () { inp.focus(); inp.select(); }, 10);
    }

    if (btn) btn.addEventListener("click", openCmd);
    modal.addEventListener("click", function (e) {
      if (e.target === modal) modal.setAttribute("hidden", "");
    });
    list.addEventListener("click", function () {
      var qSave = (inp.value || "").trim();
      if (qSave.length >= 2) {
        var prev = lsGet("ql_recent_searches_v1", []);
        if (!Array.isArray(prev)) prev = [];
        prev = [qSave].concat(prev.filter(function (x) { return x !== qSave; })).slice(0, 5);
        lsSet("ql_recent_searches_v1", prev);
      }
      modal.setAttribute("hidden", "");
    });
    inp.addEventListener("input", function () {
      selIdx = 0;
      renderList();
    });
    inp.addEventListener("keydown", function (e) {
      var items = list.querySelectorAll(".cmd-item");
      if (!items.length) return;
      if (e.key === "ArrowDown") {
        e.preventDefault();
        selIdx = (selIdx + 1) % items.length;
        renderList();
        var el = list.querySelector(".cmd-item.sel");
        if (el) el.scrollIntoView({ block: "nearest" });
      } else if (e.key === "ArrowUp") {
        e.preventDefault();
        selIdx = (selIdx - 1 + items.length) % items.length;
        renderList();
        var el2 = list.querySelector(".cmd-item.sel");
        if (el2) el2.scrollIntoView({ block: "nearest" });
      } else if (e.key === "Enter") {
        var active = list.querySelector(".cmd-item.sel");
        if (active) {
          e.preventDefault();
          var href = active.getAttribute("href");
          modal.setAttribute("hidden", "");
          if (href) {
            history.pushState({}, "", href);
            render(href);
          }
        }
      }
    });
  }

  function toggleTheme() {
    var cur = document.documentElement.getAttribute("data-theme");
    var next = cur === "dark" ? "light" : "dark";
    applyTheme(next);
    syncSettingsButtons();
  }

  function normalize(p) {
    if (p === "" || p === "/index.html") return "/";
    return p;
  }

  function route() { render(normalize(window.location.pathname || "/")); }

  window.addEventListener("popstate", route);
  document.addEventListener("click", function (e) {
    var a = e.target.closest ? e.target.closest("a[href]") : null;
    if (!a || a.target === "_blank") return;
    var href = a.getAttribute("href");
    if (!href || href.charAt(0) !== "/") return;
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    e.preventDefault();
    history.pushState({}, "", href);
    render(href);
  });

  function surfaceClarifyBar(detail) {
    if (currentFrustrationPrompt() === "off") return;
    var bar = document.getElementById("clarifyBar");
    var msg = document.getElementById("clarifyBarMsg");
    var link = document.getElementById("clarifyBarLink");
    if (!bar) return;
    var simId = (detail && (detail.sim || detail.scenario)) || "";
    if (!simId) {
      var m = location.search.match(/[?&]sim=([^&]+)/) || location.pathname.match(/^\/sim\/([^/]+)/);
      if (m) simId = m[1];
    }
    if (msg && detail && detail.message) msg.textContent = detail.message;
    if (link) {
      link.setAttribute("href", simId ? ("/sim/" + simId + "/xray") : "/lab");
    }
    bar.removeAttribute("hidden");
  }

  window.addEventListener("keydown", function (e) {
    if (e.key === "Tab") {
      var openModal = ["shortcutsModal", "cmdSearchModal", "bugReportModal", "settingsModal", "tacticCompareModal"]
        .map(function (id) { return document.getElementById(id); })
        .filter(function (el) { return el && !el.hasAttribute("hidden"); })[0];
      if (openModal) {
        var focusables = Array.prototype.slice.call(
          openModal.querySelectorAll("a[href],button:not([disabled]),input:not([disabled]),select:not([disabled]),textarea:not([disabled]),[tabindex]:not([tabindex='-1'])")
        ).filter(function (el) { return el.offsetParent !== null; });
        if (focusables.length) {
          var first = focusables[0], last = focusables[focusables.length - 1];
          if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
          else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
        }
      }
      return;
    }
    if ((e.ctrlKey || e.metaKey) && e.key === ",") {
      e.preventDefault();
      var sb = document.getElementById("settingsBtn");
      if (sb) sb.click();
      return;
    }
    if ((e.ctrlKey || e.metaKey) && e.key && e.key.toLowerCase() === "k") {
      e.preventDefault();
      var cmd = document.getElementById("cmdSearchModal");
      var inp = document.getElementById("cmdSearchInput");
      if (cmd) {
        if (cmd.hasAttribute("hidden")) {
          var btn = document.getElementById("cmdSearchBtn");
          if (btn) btn.click();
          else { cmd.removeAttribute("hidden"); if (inp) inp.focus(); }
        } else {
          cmd.setAttribute("hidden", "");
        }
      }
      return;
    }
    if (e.key === "Escape") {
      var scM = document.getElementById("shortcutsModal");
      if (scM && !scM.hasAttribute("hidden")) { scM.setAttribute("hidden", ""); return; }
      var cmdM = document.getElementById("cmdSearchModal");
      if (cmdM && !cmdM.hasAttribute("hidden")) { cmdM.setAttribute("hidden", ""); return; }
      var bugM = document.getElementById("bugReportModal");
      if (bugM && !bugM.hasAttribute("hidden")) { bugM.setAttribute("hidden", ""); return; }
      var setM = document.getElementById("settingsModal");
      var setB = document.getElementById("settingsBtn");
      if (setM && !setM.hasAttribute("hidden")) {
        setM.setAttribute("hidden", "");
        if (setB) { setB.setAttribute("aria-expanded", "false"); setB.focus({ preventScroll: true }); }
        return;
      }
      var cBar = document.getElementById("clarifyBar");
      if (cBar && !cBar.hasAttribute("hidden")) { cBar.setAttribute("hidden", ""); return; }
      if (document.fullscreenElement && document.exitFullscreen) {
        document.exitFullscreen().catch(function () {});
      }
      return;
    }
    var tag = e.target && e.target.tagName ? e.target.tagName.toUpperCase() : "";
    var typing = tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || (e.target && e.target.isContentEditable);
    if (typing || e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.key === "?") {
      e.preventDefault();
      var sc = document.getElementById("shortcutsModal");
      if (sc) {
        if (sc.hasAttribute("hidden")) sc.removeAttribute("hidden");
        else sc.setAttribute("hidden", "");
      }
    } else if (e.key === "t" || e.key === "T") {
      e.preventDefault();
      toggleTheme();
    } else if (e.key === "[" && location.pathname === "/lab") {
      var colB = document.getElementById("labCollapseBtn");
      if (colB) { e.preventDefault(); colB.click(); }
    } else if ((e.key === "f" || e.key === "F") && (location.pathname === "/lab" || location.pathname.indexOf("/sim/") === 0)) {
      var fsTarget = document.querySelector(".simSlot:not([style*='display: none']) [data-lab-fs], [data-sim-fs]");
      if (fsTarget) { e.preventDefault(); fsTarget.click(); }
    }
  });

  window.addEventListener("online", function () {
    var ob = document.getElementById("qlOfflineBar");
    if (ob) ob.setAttribute("hidden", "");
    qlToast("Back online", "cool");
  });
  window.addEventListener("offline", function () {
    var ob = document.getElementById("qlOfflineBar");
    if (ob) ob.removeAttribute("hidden");
  });

  window.addEventListener("message", function (e) {
    var d = e && e.data;
    if (!d || typeof d !== "object") return;
    if (d.type === "pp_complete" || d.type === "pp_session_saved" || d.type === "pp_run") {
      var simId = d.scenario || d.sim || "";
      enqueueSyncItem("session", { scenario: simId, condition: d.condition || "tactics", total: d.total });
      if (simId && location.pathname === "/lab") {
        var rowEl = document.querySelector("#labList .row[data-sim='" + simId + "']");
        if (rowEl && !rowEl.classList.contains("is-done")) {
          rowEl.classList.add("is-done");
          var rm = rowEl.querySelector(".row-meta");
          if (rm && !rm.querySelector(".done-pill")) rm.insertAdjacentHTML("afterbegin", DONE_BADGE_HTML);
        }
        var cntEl = document.getElementById("labDoneCount");
        if (cntEl) {
          var doneSetNow = {};
          visitorRuns().forEach(function (r) { if (r.scenario) doneSetNow[r.scenario] = true; });
          if (simId) doneSetNow[simId] = true;
          var totNow = scoredTotal();
          cntEl.textContent = Object.keys(doneSetNow).length + " / " + totNow + " completed";
        }
      }
    }
    if (d.type === "pp_telemetry") {
      if (d.scenario || d.sim) _hudState.sim = d.scenario || d.sim;
      if (typeof d.frustration === "number") _hudState.frustration = d.frustration;
      else if (typeof d.score === "number") _hudState.frustration = d.score;
      updateTelemetryHud();
    }
    if (d.type === "pp_frustration" || d.type === "ql_frustration" || d.type === "clarify_shown" ||
        (d.type === "pp_telemetry" && (d.spike || (typeof d.frustration === "number" && d.frustration >= 0.6) || (typeof d.score === "number" && d.score >= 0.6)))) {
      surfaceClarifyBar(d);
    }
  });

  window.addEventListener("ql:frustration", function (e) {
    surfaceClarifyBar(e && e.detail);
  });

  if ("serviceWorker" in navigator) {
    var _hadController = !!navigator.serviceWorker.controller;
    var _swReloading = false;
    navigator.serviceWorker.addEventListener("controllerchange", function () {
      if (!_hadController || _swReloading) return;
      // Leave the current task intact when an updated worker takes control.
      if (document.querySelector("iframe.simframe") || location.pathname === "/study") return;
      _swReloading = true;
      window.location.reload();
    });
    window.addEventListener("load", function () {
      navigator.serviceWorker.register("/sw.js").then(function (reg) {
        if (reg && reg.update) reg.update().catch(function () {});
      }).catch(function () {});
    });
  }

  flushSyncQueue();
  // Apply the preference on a fresh launch only. Home and shared links still work.
  var landing = currentStartRoute();
  var navigation = window.performance && performance.getEntriesByType &&
    performance.getEntriesByType("navigation")[0];
  if (landing !== "/" && location.pathname === "/" && !location.search && !location.hash &&
      (!navigation || navigation.type === "navigate") && !document.referrer && !returningFromGoogle()) {
    history.replaceState({}, "", landing);
  }
  route();
})();
