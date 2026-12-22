/* =====================================================================
   The Quiet Layer. Sim engine. W2.
   Factored out of flight and handset. Both sims, and every sim that
   follows, are a screen list plus a trap list plus totals. The engine
   owns the shared framework, and the sim owns its in-shop screens.

   What lives here, once, for all of them:
     the state and the click log, consent, the three questions that are
     asked before anything is revealed, the scoring, the reveal, the
     storage, the admin mode, and the boot (condition allocation).

   What the sim supplies:
     its in-shop screens, its running total, its traps, its distractors,
     the fields its record carries beyond the common core, and the
     words of its consent and reveal.

   The storefront does not theme. The shop is the subject, the chrome
   is the study of it. The chrome themes, the sim does not, and that
   split is a change of meaning, stated in the design.

   No modules, no fetch, no build. It loads as a plain script under
   file:// and over the network, so the sims run with no build step,
   and the instrument check runs against the file directly.
   ===================================================================== */

(function () {
  if (typeof document !== "undefined" && document.head) {
    if (!window.AdaptiveEngine) {
      var s1 = document.createElement("script");
      s1.async = false;
      s1.src = "adaptive.js";
      document.head.appendChild(s1);
    }
    if (!window.TelemetryCollector) {
      var s2 = document.createElement("script");
      s2.async = false;
      s2.src = "telemetry.js";
      document.head.appendChild(s2);
    }
  }
})();

window.SimEngine = (function () {
  "use strict";

  var KEY = "pp_sessions_v1";
  var TELEMETRY_DISCLOSURES = [
    "Anonymised battery context: bucketed battery level (0-20, 21-50, 51-80, 81-100) and charging state when supported by the browser (with a graceful fallback if unsupported or denied)",
    "Anonymised scroll dynamics: maximum scroll depth, scroll reversals, scroll thrashing, and average and peak scroll velocity",
    "Anonymised hesitation and frustration signals: pre-click hover duration per screen, option changes and oscillation per screen, idle pauses over two and three seconds, dead clicks, and rapid repeated clicks",
    "Anonymised interface context: input modality, viewport category (mobile, tablet, or desktop), tab switches, and reduced-motion preference",
    "Client-side adaptive ranking trace: behavioural ranking state, condition mode, wave count, re-ranked item IDs, and top behavioural signals"
  ];

  function createSim(cfg) {
    var app = document.getElementById("app");

    /* the state. The common core, plus whatever the sim adds via
       cfg.init(S). The sim's in-shop state lives on S directly, so the
       record reads it unchanged. */
    var S = {
      scenario: cfg.scenario, pid: null, condition: null, startedAt: null,
      isTestRun: false,
      screen: 0, events: [], screenEntry: {}, firstClick: {},
      satisfaction: null, freeRecall: "", reported: {},
      feltFrustrated: null, confused: null, clarificationsShown: 0,
      confidenceRating: null, regretFlag: null
    };
    if (cfg.init) cfg.init(S);

    var inDebrief = false;
    var _saved = false;
    var _savedOk = false;
    var frustrationCallbacks = [];
    if (typeof cfg.onFrustration === "function") frustrationCallbacks.push(cfg.onFrustration);
    var clarifyShownScreens = {};

    var now = Date.now.bind(Date);
    function since() { return S.startedAt ? now() - S.startedAt : 0; }
    function rupees(n) {
      var v = Number(n || 0);
      if (!isFinite(v)) v = 0;
      var neg = v < 0;
      return (neg ? "-₹" : "₹") + Math.round(Math.abs(v)).toLocaleString("en-IN");
    }
    function on() { return S.condition === "tactics"; }
    function total() { return cfg.total ? cfg.total(S) : 0; }

    var lastClickT = null;

    /* the log. Every event carries the moment, the screen, the target
       and the running total, so a wrong rupee or a missed click shows
       up in the record the moment a run finishes. */
    function log(type, target, value) {
      var t = since();
      var dtScreenMs = S.screen ? (t - (S.screenEntry[S.screen] || 0)) : 0;
      var rawDtPrevClick = (type === "click" && lastClickT !== null) ? (t - lastClickT) : null;
      var dtPrevClickMs = rawDtPrevClick !== null ? Math.min(60000, Math.max(0, rawDtPrevClick)) : null;
      if (type === "click") lastClickT = t;
      var ctx = (E.telemetry && typeof E.telemetry.getClickContext === "function")
        ? E.telemetry.getClickContext()
        : { hoverMs: 0, scrollPct: 0, batPct: null, chg: null, modality: "unknown", viewport: "desktop" };
      var e = {
        t: t,
        dtScreenMs: dtScreenMs,
        dtPrevClickMs: dtPrevClickMs,
        hoverMs: ctx.hoverMs,
        scrollPct: ctx.scrollPct,
        batPct: ctx.batPct,
        chg: ctx.chg,
        modality: ctx.modality,
        viewport: ctx.viewport,
        screen: S.screen,
        type: type,
        target: target || null,
        value: (value === undefined ? null : value),
        total: total()
      };
      S.events.push(e);
      if (S.screen && S.firstClick[S.screen] === undefined && type === "click")
        S.firstClick[S.screen] = e.t - (S.screenEntry[S.screen] || 0);
      if (E.telemetry && typeof E.telemetry.recordLoggedEvent === "function") {
        try { E.telemetry.recordLoggedEvent(type, target); } catch (err) {}
      }
      return e;
    }
    function removeClarifyBanner() {
      if (typeof document === "undefined") return;
      var existing = document.getElementById("ql-clarify-banner");
      if (existing && existing.parentNode) {
        existing.parentNode.removeChild(existing);
      }
    }

    function clarifyMessageFor(detail) {
      if (typeof cfg.clarifyText === "function") {
        try {
          var custom = cfg.clarifyText(detail, S);
          if (custom) return String(custom);
        } catch (err) {}
      } else if (typeof cfg.clarifyText === "string" && cfg.clarifyText) {
        return cfg.clarifyText;
      }
      var t = detail && detail.latestTrigger;
      if (t === "rage_click" || t === "dead_click") {
        return "Need a hand? Some elements on this page are not interactive. Look for highlighted buttons or form controls to continue.";
      }
      if (t === "option_oscillation") {
        return "Comparing options? You can take your time reviewing your selection before moving on.";
      }
      if (t === "scroll_thrashing" || t === "long_hesitation") {
        return "Taking your time? Scroll to review the available choices, or use the main action button when ready.";
      }
      return "Need a hand? Look for the main action button or form controls to continue.";
    }

    function isEmbedded() {
      try {
        return typeof window !== "undefined" && window.parent && window.parent !== window;
      } catch (e) {
        return true;
      }
    }

    function showClarifyBanner(detail) {
      if (inDebrief || cfg.disableClarifyBanner || isEmbedded() || typeof document === "undefined" || !document.body) return;
      var scrKey = String(S.screen || 0);
      if (scrKey === "0" || clarifyShownScreens[scrKey]) return;
      clarifyShownScreens[scrKey] = true;
      removeClarifyBanner();

      var banner = document.createElement("div");
      banner.id = "ql-clarify-banner";
      banner.setAttribute("role", "status");
      banner.setAttribute("aria-live", "polite");
      banner.style.cssText =
        "position:fixed;bottom:18px;right:18px;z-index:9999;max-width:340px;" +
        "background:#1f2937;color:#f9fafb;padding:12px 14px;border-radius:10px;" +
        "box-shadow:0 8px 24px rgba(0,0,0,0.18);font-family:system-ui,-apple-system,sans-serif;" +
        "font-size:13px;line-height:1.45;display:flex;align-items:flex-start;gap:10px;";

      var msg = document.createElement("span");
      msg.textContent = clarifyMessageFor(detail);
      msg.style.cssText = "flex:1;";

      var btn = document.createElement("button");
      btn.id = "ql-clarify-dismiss";
      btn.type = "button";
      btn.textContent = "Got it";
      btn.style.cssText =
        "background:#374151;color:#f9fafb;border:1px solid #4b5563;border-radius:6px;" +
        "padding:4px 9px;font-size:12px;cursor:pointer;white-space:nowrap;";
      btn.addEventListener("click", function () {
        removeClarifyBanner();
        log("clarify_dismissed", (detail && detail.latestTrigger) || "unknown", detail && detail.score);
      });

      banner.appendChild(msg);
      banner.appendChild(btn);
      document.body.appendChild(banner);

      S.clarificationsShown += 1;
      log("clarify_shown", (detail && detail.latestTrigger) || "unknown", detail && detail.score);
    }

    function handleFrustration(detail) {
      showClarifyBanner(detail);
      for (var i = 0; i < frustrationCallbacks.length; i++) {
        try { frustrationCallbacks[i](detail, E); } catch (err) {}
      }
    }

    function enterScreen(n) {
      removeClarifyBanner();
      S.screen = n;
      S.screenEntry[n] = since();
      log("screen_enter", "screen" + n);
    }

    function html(s) { app.innerHTML = s; }
    function bind(sel, fn) {
      var els = app.querySelectorAll(sel);
      for (var i = 0; i < els.length; i++) els[i].addEventListener("click", fn);
    }

    /* the context the sim's in-shop screens call in. They keep their
       own bodies, so their click targets, and the gate's expected
       click sequences, are unchanged. */
    var E = {
      S: S, on: on, rupees: rupees, total: total,
      html: html, bind: bind, log: log, enterScreen: enterScreen,
      advance: null,
      questions: null,
      score: null, sessionRecord: null,
      onFrustration: function (fn) {
        if (typeof fn !== "function") return function () {};
        frustrationCallbacks.push(fn);
        return function () {
          var idx = frustrationCallbacks.indexOf(fn);
          if (idx !== -1) frustrationCallbacks.splice(idx, 1);
        };
      },
      getFrustration: function () {
        if (E.telemetry && typeof E.telemetry.getSnapshot === "function") {
          try {
            var snap = E.telemetry.getSnapshot();
            return {
              score: snap.frustrationScore || 0,
              triggers: snap.frustrationTriggers || []
            };
          } catch (err) {}
        }
        return { score: 0, triggers: [] };
      }
    };

    /* ---------------- consent, parameterised ---------------- */
    var c = cfg.consent || {};
    function consent() {
      var recordedList = c.recorded
        ? c.recorded.slice()
        : [
            "Which buttons you click and when",
            "What ends up in your basket and what it costs",
            "Your answers to the questions at the end"
          ].concat(TELEMETRY_DISCLOSURES);
      html('<div class="lab"><div class="inner">'
        + '<h1>Before you start</h1>'
        + '<p class="big">' + (c.big || "You are about to complete a task on a shop that does not exist. Nothing is charged and nothing is real.") + '</p>'
        + '<p>' + (c.task || "Do it the way you normally would. There is no correct answer and this is not a test of you. Afterwards there are a few short questions, and then you are shown exactly how the shop was built.") + '</p>'
        + '<h2>What is recorded</h2><ul>'
        + recordedList
            .map(function (x) { return "<li>" + x + "</li>"; }).join("") + '</ul>'
        + '<p>' + (c.privacy || "Strictly PII-free: no name, no email, no IP address, and nothing that identifies you. The record is an anonymous row of numbers stored locally on this device until exported for statistical analysis. You can stop at any point by closing the tab and nothing is kept.") + '</p>'
        + '<h2>Time needed</h2><p>' + (c.time || "About six minutes.") + '</p>'
        + '<button class="go" id="start">I understand, start</button> '
        + '<button class="ghost" id="leave">No thanks</button>'
        + '</div></div>');
      bind("#start", function () {
        S.startedAt = now();
        S.pid = (cfg.pidPrefix || "S") + Math.random().toString(36).slice(2, 8).toUpperCase();
        if (typeof window !== "undefined" && window.AdaptiveEngine) {
          try {
            E.adaptive = window.AdaptiveEngine.create({ condition: S.condition });
          } catch (e) {}
        }
        if (typeof window !== "undefined" && window.TelemetryCollector) {
          try {
            E.telemetry = window.TelemetryCollector.create({
              getScreen: function () { return S.screen; },
              frustrationThreshold: cfg.frustrationThreshold,
              onFrustration: handleFrustration,
              onSignal: function (type, payload) {
                if (E.adaptive && typeof E.adaptive.recordSignal === "function") {
                  E.adaptive.recordSignal(type, payload);
                }
              }
            });
            E.telemetry.start();
          } catch (e) {}
        }
        if (cfg.onStart) cfg.onStart(S, E);
        log("consent", "accepted");
        E.advance(0);
      });
      bind("#leave", function () {
        html('<div class="lab"><div class="inner"><h1>No problem</h1>'
          + '<p>Nothing was recorded. You can close this tab.</p></div></div>');
      });
    }

    /* ---------------- the three questions, before the reveal ------- */
    var q = cfg.q || {};
    function shuffled(a) {
      a = a.slice();
      for (var i = a.length - 1; i > 0; i--) {
        var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t;
      }
      return a;
    }

    function qSat() {
      inDebrief = true;
      enterScreen(S.screen + 1);
      html('<div class="lab"><div class="inner">'
        + '<h1>' + (q.confirmed || "Booking confirmed") + '</h1>'
        + '<p class="big">You ' + (q.verb || "paid") + ' ' + rupees(total()) + '. Three short questions.</p>'
        + '<h2>Question 1 of 3</h2><p>' + (q.q1 || "How satisfied are you with that experience?") + '</p>'
        + '<div class="scale" id="sat">'
        + '<button data-v="1">1 Not at all</button><button data-v="2">2</button>'
        + '<button data-v="3">3</button><button data-v="4">4</button>'
        + '<button data-v="5">5 Very</button></div>'
        + '<div style="margin:14px 0 18px">'
        + '<p style="font-size:14px;margin-bottom:8px">Did anything feel confusing or frustrating? (Optional)</p>'
        + '<div class="scale" id="frust_fb">'
        + '<button type="button" data-frust="no">No</button>'
        + '<button type="button" data-frust="a_little">A little</button>'
        + '<button type="button" data-frust="yes">Yes</button></div></div>'
        + '<div style="margin:14px 0 18px">'
        + '<p style="font-size:14px;margin-bottom:8px">How confident are you in your choices? (Optional)</p>'
        + '<div class="scale" id="conf_fb">'
        + '<button type="button" data-conf="1">1 Not at all</button>'
        + '<button type="button" data-conf="2">2</button>'
        + '<button type="button" data-conf="3">3</button>'
        + '<button type="button" data-conf="4">4</button>'
        + '<button type="button" data-conf="5">5 Very</button></div></div>'
        + '<div style="margin:14px 0 18px">'
        + '<p style="font-size:14px;margin-bottom:8px">Would you change anything if you did it again? (Optional)</p>'
        + '<div class="scale" id="regret_fb">'
        + '<button type="button" data-regret="no">No</button>'
        + '<button type="button" data-regret="yes">Yes</button></div></div>'
        + '<button class="go" id="s1" disabled>Next</button></div></div>');
      bind("#sat button", function (ev) {
        S.satisfaction = parseInt(ev.currentTarget.getAttribute("data-v"), 10);
        var all = app.querySelectorAll("#sat button");
        for (var i = 0; i < all.length; i++) all[i].classList.remove("on");
        ev.currentTarget.classList.add("on");
        document.getElementById("s1").disabled = false;
        log("answer", "satisfaction", S.satisfaction);
      });
      bind("#frust_fb button", function (ev) {
        var val = ev.currentTarget.getAttribute("data-frust");
        S.feltFrustrated = val;
        S.confused = (val === "yes" || val === "a_little");
        var all = app.querySelectorAll("#frust_fb button");
        for (var i = 0; i < all.length; i++) all[i].classList.remove("on");
        ev.currentTarget.classList.add("on");
        log("answer", "frustration_feedback", val);
      });
      bind("#conf_fb button", function (ev) {
        var val = parseInt(ev.currentTarget.getAttribute("data-conf"), 10);
        if (!isNaN(val) && val >= 1 && val <= 5) {
          S.confidenceRating = val;
          var all = app.querySelectorAll("#conf_fb button");
          for (var i = 0; i < all.length; i++) all[i].classList.remove("on");
          ev.currentTarget.classList.add("on");
          log("answer", "confidence_rating", val);
        }
      });
      bind("#regret_fb button", function (ev) {
        var val = ev.currentTarget.getAttribute("data-regret");
        S.regretFlag = (val === "yes");
        var all = app.querySelectorAll("#regret_fb button");
        for (var i = 0; i < all.length; i++) all[i].classList.remove("on");
        ev.currentTarget.classList.add("on");
        log("answer", "regret_flag", S.regretFlag);
      });
      bind("#s1", qRecall);
    }

    function qRecall() {
      enterScreen(S.screen + 1);
      html('<div class="lab"><div class="inner">'
        + '<h1>Question 2 of 3</h1>'
        + '<p class="big">' + (q.recallBig || "Was anything on those screens designed to make you spend more than you meant to?") + '</p>'
        + '<p>' + (q.recallPrompt || "Write whatever you noticed, in your own words. If you did not notice anything, write that. Both answers are useful.") + '</p>'
        + '<textarea id="recall" placeholder="Type here"></textarea>'
        + '<div style="margin-top:16px"><button class="go" id="s2">Next</button></div>'
        + '</div></div>');
      bind("#s2", function () {
        S.freeRecall = document.getElementById("recall").value.trim();
        log("answer", "free_recall", S.freeRecall.length);
        qRecognition();
      });
    }

    function qRecognition() {
      enterScreen(S.screen + 1);
      var items = shuffled(cfg.traps.map(function (t) { return { id: t.id, name: t.name, real: true }; })
        .concat((cfg.distractors || []).map(function (d) { return { id: d.id, name: d.name, real: false }; })));
      var rows = "";
      for (var i = 0; i < items.length; i++)
        rows += '<label class="check"><input type="checkbox" data-tid="' + items[i].id + '"><span>' + items[i].name + '</span></label>';
      html('<div class="lab"><div class="inner">'
        + '<h1>Question 3 of 3</h1>'
        + '<p class="big">' + (q.recogBig || "Tick anything you are confident you saw during the task.") + '</p>'
        + '<p>Some of these were not there. Only tick what you actually remember seeing.</p>'
        + rows
        + '<div style="margin-top:16px"><button class="go" id="s3">Show me what was there</button></div>'
        + '</div></div>');
      bind("#s3", function () {
        var boxes = app.querySelectorAll("[data-tid]");
        for (var i = 0; i < boxes.length; i++) S.reported[boxes[i].getAttribute("data-tid")] = boxes[i].checked;
        log("answer", "recognition", Object.keys(S.reported).filter(function (k) { return S.reported[k]; }).length);
        reveal();
      });
    }

    /* ---------------- scoring ---------------- */
    function score() {
      var present = on() ? cfg.traps : [];
      var hits = 0, misses = 0, falseAlarms = 0;
      for (var i = 0; i < cfg.traps.length; i++) {
        var wasThere = on(), said = !!S.reported[cfg.traps[i].id];
        if (wasThere && said) hits++;
        else if (wasThere && !said) misses++;
        else if (!wasThere && said) falseAlarms++;
      }
      for (var j = 0; j < (cfg.distractors || []).length; j++)
        if (S.reported[cfg.distractors[j].id]) falseAlarms++;
      var paid = total();
      var sc = { hits: hits, misses: misses, falseAlarms: falseAlarms,
                 nPresent: present.length, paid: paid };
      if (cfg.scoreExtra) Object.assign(sc, cfg.scoreExtra(S, paid, E));
      return sc;
    }
    E.score = score;

    /* ---------------- the reveal ---------------- */
    var r = cfg.reveal || {};
    function reveal() {
      enterScreen(S.screen + 1);
      if (E.telemetry && typeof E.telemetry.stop === "function") {
        try { E.telemetry.stop(); } catch (err) {}
      }
      var sc = score();
      var savedOk = save();

      var cards = "";
      if (on()) {
        for (var i = 0; i < cfg.traps.length; i++) {
          var t = cfg.traps[i], seen = !!S.reported[t.id];
          cards += '<div class="rev' + (seen ? " clean" : "") + '"><h5>' + t.name + '</h5>'
            + '<p>' + t.why + '</p>'
            + '<div class="meta">' + (seen ? "You spotted this" : "You did not report this")
            + metaLine(t, sc) + '</div></div>';
        }
      } else {
        cards = '<div class="rev clean"><h5>Nothing was done to you</h5>'
          + '<p>' + (r.controlNote || "You were in the control version. Every price was shown up front, nothing was pre-selected, and the free options were as visible as the paid ones. Your answers are the baseline the other version is compared against, which makes them just as valuable.") + '</p></div>';
      }

      var tally = r.tally
        ? r.tally(sc, E)
        : '<div class="tally">'
          + '<div><b>' + rupees(sc.paid) + '</b><span>You ' + (q.verb || "paid") + '</span></div>'
          + (sc.optimal != null ? '<div><b>' + rupees(sc.optimal) + '</b><span>Cheapest complete</span></div>' : '')
          + '<div><b>' + (on() ? sc.hits + " of " + cfg.traps.length : "0 of 0") + '</b><span>Tactics you reported</span></div>'
          + '</div>';

      var fa = sc.falseAlarms
        ? '<p>You also reported ' + sc.falseAlarms + ' thing' + (sc.falseAlarms > 1 ? "s" : "")
          + ' that were not there. That is not a mistake worth worrying about. It is the reason the questionnaire includes things that did not happen.</p>'
        : '';

      html('<div class="lab"><div class="inner">'
        + '<h1>' + (r.title || "Here is what the page was doing") + '</h1>'
        + tally + (r.beforeCards ? r.beforeCards(sc, E) : '') + fa + cards
        + '<h2>What happens to this</h2>'
        + '<p>' + (r.note || "Your record is a row of numbers with no name attached. Pooled with everyone else, it produces one figure per tactic: the proportion of people who noticed it. That figure does not currently exist for any of them.") + '</p>'
        + '<p style="color:#8a8175;font-size:13px">'
        + (savedOk
          ? ('Session ' + S.pid + ' saved. You can close this tab.')
          : ('Session ' + S.pid + ' completed (local storage unavailable or full).'))
        + '</p>'
        + '</div></div>');
    }
    function metaLine(t, sc) {
      var bits = [];
      if (t.cost) bits.push(rupees(t.cost));
      else bits.push("No direct cost");
      if (t.year != null) bits.push("in use since " + t.year);
      if (t.law) bits.push(t.law);
      return "&nbsp;&middot;&nbsp; " + bits.join(" &nbsp;&middot;&nbsp; ");
    }

    /* ---------------- storage ---------------- */
    function sessionRecord() {
      var sc = score();
      var times = {};
      for (var k in S.screenEntry) if (S.screenEntry.hasOwnProperty(k)) times[k] = S.firstClick[k];
      /* dwell per screen, computed from the entry log, not a timer the
         sim has to run. The gap from one screen's entry to the next
         is the time spent on it; the last one runs to the record.
         Shared by all the sims, so a storefront run now reports where
         the time went, the same value the feed sim collects. */
      var dwell = {};
      var ord = Object.keys(S.screenEntry).map(function (n) { return +n; })
        .sort(function (a, b) { return a - b; });
      for (var i = 0; i < ord.length; i++) {
        var end = (i + 1 < ord.length) ? S.screenEntry[ord[i + 1]] : since();
        dwell[ord[i]] = Math.round(end - S.screenEntry[ord[i]]);
      }
      var rec = {
        schema: "v6",
        meta: { isTestRun: !!S.isTestRun },
        scenario: cfg.scenario, pid: S.pid, run: S.run, condition: S.condition, startedAt: S.startedAt,
        durationMs: since(), total: sc.paid,
        satisfaction: S.satisfaction, freeRecall: S.freeRecall, reported: S.reported,
        hits: sc.hits, misses: sc.misses, falseAlarms: sc.falseAlarms,
        traps: sc.nPresent, detected: sc.hits,
        firstClickMsByScreen: times, events: S.events
      };
      rec.dwellMsByScreen = dwell;
      rec.feltFrustrated = S.feltFrustrated;
      rec.confused = S.confused;
      rec.clarificationsShown = S.clarificationsShown || 0;
      rec.confidenceRating = (typeof S.confidenceRating === "number" && S.confidenceRating >= 1 && S.confidenceRating <= 5)
        ? Math.round(S.confidenceRating)
        : null;
      rec.regretFlag = (typeof S.regretFlag === "boolean") ? S.regretFlag : null;
      rec.secondTicks = [];
      rec.elementDwellMs = {};
      rec.battery = null;
      rec.tortuosity = 0;
      rec.scrollBacks = 0;
      rec.exitIntents = 0;
      rec.frustrationScore = 0;
      rec.frustrationTriggers = [];
      rec.frustration = null;
      rec.hesitationIndex = 0;
      rec.pauseCount = 0;
      rec.totalPauseMs = 0;
      rec.maxPauseMs = 0;
      rec.clickCount = 0;
      rec.interactiveClickCount = 0;
      rec.mouseDistancePx = 0;
      rec.mouseDitherCount = 0;
      rec.mouseVelocityAvg = 0;
      rec.optionReversals = 0;
      rec.stepTimingMs = {};
      rec.consentMode = "implicit";
      if (E.telemetry && typeof E.telemetry.snapshot === "function") {
        try {
          var adTrace = (E.adaptive && typeof E.adaptive.summary === "function") ? E.adaptive.summary() : null;
          var snap = E.telemetry.snapshot(adTrace);
          rec.telemetryExt = snap;
          rec.secondTicks = snap.secondTicks || [];
          rec.elementDwellMs = snap.elementDwellMs || {};
          rec.battery = snap.battery || null;
          rec.tortuosity = typeof snap.tortuosity === "number" ? snap.tortuosity : 0;
          rec.scrollBacks = typeof snap.scrollBacks === "number" ? snap.scrollBacks : 0;
          rec.exitIntents = typeof snap.exitIntents === "number" ? snap.exitIntents : 0;
          rec.frustrationScore = typeof snap.frustrationScore === "number" ? snap.frustrationScore : 0;
          rec.frustrationTriggers = Array.isArray(snap.frustrationTriggers) ? snap.frustrationTriggers : [];
          rec.frustration = snap.frustration || null;
          rec.hesitationIndex = typeof snap.hesitationIndex === "number" ? snap.hesitationIndex : 0;
          rec.pauseCount = typeof snap.pauseCount === "number" ? snap.pauseCount : 0;
          rec.totalPauseMs = typeof snap.totalPauseMs === "number" ? snap.totalPauseMs : 0;
          rec.maxPauseMs = typeof snap.maxPauseMs === "number" ? snap.maxPauseMs : 0;
          rec.clickCount = typeof snap.clickCount === "number" ? snap.clickCount : 0;
          rec.interactiveClickCount = typeof snap.interactiveClickCount === "number" ? snap.interactiveClickCount : 0;
          rec.mouseDistancePx = typeof snap.mouseDistancePx === "number" ? snap.mouseDistancePx : 0;
          rec.mouseDitherCount = typeof snap.mouseDitherCount === "number" ? snap.mouseDitherCount : 0;
          rec.mouseVelocityAvg = typeof snap.mouseVelocityAvg === "number" ? snap.mouseVelocityAvg : 0;
          rec.optionReversals = typeof snap.optionReversals === "number" ? snap.optionReversals : 0;
          rec.stepTimingMs = snap.stepTimingMs || {};
          rec.consentMode = (snap.consent && snap.consent.mode) || "implicit";
        } catch (err) {}
      }
      if (E.adaptive && typeof E.adaptive.getVector === "function") {
        try { rec.adaptiveVector = E.adaptive.getVector(); } catch (err) {}
      }
      for (var k in sc) if (!(k in rec) && k !== "nPresent" && k !== "paid") rec[k] = sc[k];
      if (cfg.extraRecord) Object.assign(rec, cfg.extraRecord(S, sc));
      if (!("optimal" in rec)) {
        rec.optimal = (typeof cfg.optimal === "number") ? cfg.optimal : null;
      }
      E.sessionRecord = function () { return sessionRecord(); };
      return rec;
    }
    function isQuotaError(err) {
      if (!err) return false;
      return err.name === "QuotaExceededError" ||
        err.name === "NS_ERROR_DOM_QUOTA_REACHED" ||
        err.code === 22 ||
        err.code === 1014;
    }

    function pruneRecordTelemetry(r) {
      if (!r || typeof r !== "object") return false;
      var changed = false;
      if (Array.isArray(r.secondTicks) && r.secondTicks.length) {
        r.secondTicks = [];
        changed = true;
      }
      if (r.telemetryExt) {
        delete r.telemetryExt;
        changed = true;
      }
      return changed;
    }

    function save() {
      if (_saved) return _savedOk;
      _saved = true;
      var rec = sessionRecord();
      var savedOk = false;
      try {
        var raw = localStorage.getItem(KEY) || "[]";
        var all;
        try {
          all = JSON.parse(raw);
          if (!Array.isArray(all)) all = [];
        } catch (parseErr) {
          all = [];
        }
        all.push(rec);
        try {
          localStorage.setItem(KEY, JSON.stringify(all));
          savedOk = true;
        } catch (writeErr) {
          if (isQuotaError(writeErr)) {
            for (var i = 0; i < all.length && !savedOk; i++) {
              if (pruneRecordTelemetry(all[i])) {
                try {
                  localStorage.setItem(KEY, JSON.stringify(all));
                  savedOk = true;
                } catch (retryErr) {
                  if (!isQuotaError(retryErr)) break;
                }
              }
            }
          }
        }
      } catch (e) { /* private mode, the reveal still works */ }
      _savedOk = savedOk;
      upload(rec);
      return savedOk;
    }

    /* ---------------- the live upload, study runs only ---------
       The local record is the source of truth, always. When the
       build carries a live endpoint, a study run, the one with a run
       code on the link, also posts the same record to the backend,
       including the deep telemetry the six field table does not
       carry. A visitor run, no code, stays on the device, because a
       run without a code has no record to enter and none to delete. */
    function apiBase() {
      var q = (typeof window !== "undefined" && window.QL_FIREBASE) || null;
      if (!q) return null;
      if (q.submitUrl) return q.submitUrl;
      if (q.apiBase) return q.apiBase.replace(/\/$/, "");
      if (q.adminUrl) return q.adminUrl.replace(/\/admin$/, "") + "/submitRun";
      return null;
    }
    function upload(rec) {
      if (!S.run) return;
      var url = apiBase();
      if (!url) return;
      var payload = {
        schema: "v6",
        meta: rec.meta || { isTestRun: !!S.isTestRun },
        code: S.run,
        sim: cfg.scenario,
        variant: S.condition,
        completed: 1,
        total: rec.total,
        optimal: rec.optimal,
        traps: rec.traps,
        detected: rec.detected,
        satisfaction: rec.satisfaction,
        secondTicks: rec.secondTicks || [],
        battery: rec.battery || null,
        clicks: S.events,
        telemetryExt: rec.telemetryExt || null,
        elementDwellMs: rec.elementDwellMs || {},
        frustrationScore: rec.frustrationScore || 0,
        frustrationTriggers: rec.frustrationTriggers || [],
        feltFrustrated: rec.feltFrustrated,
        confused: rec.confused,
        clarificationsShown: rec.clarificationsShown || 0,
        confidenceRating: rec.confidenceRating,
        regretFlag: rec.regretFlag,
        tortuosity: rec.tortuosity || 0,
        scrollBacks: rec.scrollBacks || 0,
        exitIntents: rec.exitIntents || 0,
        hesitationIndex: rec.hesitationIndex || 0,
        pauseCount: rec.pauseCount || 0,
        totalPauseMs: rec.totalPauseMs || 0,
        maxPauseMs: rec.maxPauseMs || 0,
        clickCount: rec.clickCount || 0,
        mouseDistancePx: rec.mouseDistancePx || 0,
        mouseDitherCount: rec.mouseDitherCount || 0,
        mouseVelocityAvg: rec.mouseVelocityAvg || 0,
        optionReversals: rec.optionReversals || 0,
        consentMode: rec.consentMode || "implicit"
      };
      try {
        fetch(url, {
          method: "POST",
          keepalive: true,
          headers: { "content-type": "application/json" },
          body: JSON.stringify(payload)
        });
      } catch (err) { /* the local record already holds everything */ }
    }
    function exportAll() {
      var all = localStorage.getItem(KEY) || "[]";
      var a = document.createElement("a");
      a.href = URL.createObjectURL(new Blob([all], { type: "application/json" }));
      a.download = "sessions.json";
      a.click();
    }

    /* ---------------- admin, on the same key ---------------- */
    function admin() {
      var all = [];
      try {
        all = JSON.parse(localStorage.getItem(KEY) || "[]");
        if (!Array.isArray(all)) all = [];
      } catch (e) {
        all = [];
      }
      var t = all.filter(function (x) { return x && x.condition === "tactics"; }).length;
      var mine = all.filter(function (x) { return x && x.scenario === cfg.scenario; }).length;
      html('<div class="lab"><div class="inner"><h1>Sessions on this device</h1>'
        + '<div class="tally">'
        + '<div><b>' + all.length + '</b><span>Total</span></div>'
        + '<div><b>' + t + '</b><span>Tactics condition</span></div>'
        + '<div><b>' + mine + '</b><span>This sim</span></div></div>'
        + '<button class="go" id="exp">Download all as JSON</button> '
        + '<button class="ghost" id="wipe">Delete this sim</button></div></div>');
      bind("#exp", exportAll);
      bind("#wipe", function () {
        if (confirm("Delete the recorded sessions for this sim on this device?")) {
          try {
            var cur = JSON.parse(localStorage.getItem(KEY) || "[]");
            if (!Array.isArray(cur)) cur = [];
            var rest = cur.filter(function (x) { return x && x.scenario !== cfg.scenario; });
            localStorage.setItem(KEY, JSON.stringify(rest));
          } catch (e) {}
          location.reload();
        }
      });
    }

    /* ---------------- the in-shop screens, then the tail --------- */
    var screens = cfg.screens || [], idx = -1;
    E.advance = function (from) {
      idx = (from == null) ? idx + 1 : from;
      if (idx < screens.length) screens[idx](E);
      else qSat();
    };

    E.questions = function () { qSat(); };

    /* ---------------- boot, the condition allocation ------------- */
    function boot() {
      var q2 = new URLSearchParams(location.search);
      if (q2.get("admin") === "1") { admin(); return; }
      S.isTestRun = q2.get("test") === "1";
      var cval = q2.get("c");
      if (cval === "tactics" || cval === "control") S.condition = cval;
      else S.condition = Math.random() < 0.5 ? "tactics" : "control";
      // a study run carries its token, so the record is attributable to
      // the participant and arm the manifest assigned. A visitor run,
      // which has no token, records run: null. The token is a run code,
      // and it is also the withdrawal handle, so it stays on the record.
      var runParam = q2.get("run");
      S.run = runParam || null;
      consent();
    }

    window.__HL = {
      state: function () { return S; },
      record: function () { return sessionRecord(); },
      total: total
    };

    boot();
    return E;
  }

  return { createSim: createSim, TELEMETRY_DISCLOSURES: TELEMETRY_DISCLOSURES };
})();
