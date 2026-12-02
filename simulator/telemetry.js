/* =====================================================================
   The Quiet Layer. Extended PII-free behavioural & device-context
   telemetry collector (v2).

   Strictly consent-gated: instantiate and call start() ONLY after the
   participant clicks "I understand, start". Zero PII keys anywhere.
   Zero fetch(), zero em/en-dashes.
   ===================================================================== */

window.TelemetryCollector = (function () {
  "use strict";

  var INTERACTIVE_SEL =
    "button, input, select, label, [data-opt], [data-pick], [data-addon], " +
    "[data-like], [data-save], [data-fl], [data-tier], [data-mi], [data-seat], [data-vote]";

  var OPTION_TARGET_RE =
    /^(opt_|cmp_|addon_|tier_|plan_|tip_|priority_|breakfast_|loyalty_|emi_|coupon_|rate_|member_|qty_|seat_|like|save|poll|insurance_|bag_|select_flight_|take_offer|decline_offer|shame_|fare_|pass_|refund_|keep_|acc_|add_|remove_|vip_|guest_)/;

  function viewportBucket() {
    var w = (typeof window !== "undefined" && window.innerWidth) ? window.innerWidth : 1024;
    if (w < 640) return "mobile";
    if (w < 1024) return "tablet";
    return "desktop";
  }

  function reducedMotionPref() {
    try {
      return !!(typeof window !== "undefined" &&
        window.matchMedia &&
        window.matchMedia("(prefers-reduced-motion: reduce)").matches);
    } catch (e) {
      return false;
    }
  }

  function bucketBattery(level) {
    var pct = Math.max(0, Math.min(100, Math.round(level * 100)));
    if (pct <= 20) return "0-20";
    if (pct <= 50) return "21-50";
    if (pct <= 80) return "51-80";
    return "81-100";
  }

  function create(opts) {
    opts = opts || {};
    var getScreen = typeof opts.getScreen === "function" ? opts.getScreen : function () { return 0; };
    var onSignal = typeof opts.onSignal === "function" ? opts.onSignal : function () {};

    var started = false;
    var listeners = [];
    var heartbeatId = null;
    var observer = null;

    var state = {
      battery: {
        supported: false,
        startPct: null,
        endPct: null,
        drainDelta: null,
        levelPct: null,
        levelBucket: null,
        charging: null
      },
      scroll: { maxDepthPct: 0, currentPct: 0, reversals: 0, avgVelocityPxPerSec: 0, peakVelocityPxPerSec: 0 },
      hesitation: {
        preClickHoverMsByScreen: {},
        optionChangesByScreen: {},
        optionFlips: 0,
        idleGapsOver2s: 0,
        rageClicks: 0
      },
      context: {
        inputModality: "unknown",
        viewportBucket: viewportBucket(),
        tabSwitches: 0,
        reducedMotion: reducedMotionPref()
      },
      secondTicks: [],
      elementDwellMs: {},
      activeDwellMs: 0
    };

    var lastScrollY = 0;
    var lastScrollTs = Date.now();
    var lastScrollDir = 0;
    var velSum = 0;
    var velCount = 0;
    var lastActivityTs = Date.now();

    var hoverStartByEl = typeof WeakMap !== "undefined" ? new WeakMap() : null;
    var lastHoverMs = 0;
    var recentClicks = [];
    var optionHistory = [];

    var lastMoveTs = 0;
    var lastMoveX = null;
    var lastMoveY = null;
    var tickPtrPx = 0;
    var tickCount = 0;

    var hiddenSince = null;
    var hiddenMsInTick = 0;

    var visibleSinceByEl = typeof Map !== "undefined" ? new Map() : null;
    var elementKeyByEl = typeof WeakMap !== "undefined" ? new WeakMap() : null;
    var elementCounter = 0;

    function listen(target, type, fn, captureOrOpts) {
      if (!target || !target.addEventListener) return;
      target.addEventListener(type, fn, captureOrOpts);
      listeners.push({ target: target, type: type, fn: fn, opts: captureOrOpts });
    }

    function checkIdleGap(now) {
      var scr = getScreen();
      if (scr > 0 && now - lastActivityTs > 2000) {
        state.hesitation.idleGapsOver2s += 1;
        onSignal("hesitation", { idleGaps: 1, screen: scr });
      }
      lastActivityTs = now;
    }

    function updateBatteryFromObj(bat) {
      if (!bat || typeof bat.level !== "number" || isNaN(bat.level)) return;
      var pct = Math.max(0, Math.min(100, Math.round(bat.level * 100)));
      state.battery.supported = true;
      if (state.battery.startPct === null) state.battery.startPct = pct;
      state.battery.endPct = pct;
      state.battery.levelPct = pct;
      state.battery.drainDelta = state.battery.startPct - pct;
      state.battery.levelBucket = bucketBattery(bat.level);
      state.battery.charging = typeof bat.charging === "boolean" ? bat.charging : null;
      onSignal("battery", {
        levelPct: pct,
        charging: state.battery.charging,
        drainDelta: state.battery.drainDelta
      });
    }

    function probeBattery() {
      try {
        if (typeof navigator !== "undefined" && typeof navigator.getBattery === "function") {
          var p = navigator.getBattery();
          if (p && typeof p.then === "function") {
            p.then(function (bat) {
              if (!bat || typeof bat.level !== "number" || isNaN(bat.level)) {
                state.battery.supported = false;
                return;
              }
              updateBatteryFromObj(bat);
              listen(bat, "levelchange", function () { updateBatteryFromObj(bat); }, false);
              listen(bat, "chargingchange", function () { updateBatteryFromObj(bat); }, false);
            }, function () {
              state.battery.supported = false;
            });
          }
        }
      } catch (e) {
        state.battery.supported = false;
      }
    }

    function getBatterySnapshot() {
      return {
        supported: !!state.battery.supported,
        startPct: state.battery.startPct,
        endPct: state.battery.endPct,
        drainDelta: state.battery.drainDelta,
        levelPct: state.battery.levelPct,
        levelBucket: state.battery.levelBucket,
        charging: state.battery.charging
      };
    }

    function updateScrollDepth() {
      try {
        var doc = document.documentElement;
        var body = document.body;
        var winH = window.innerHeight || 1;
        var docH = Math.max(
          doc ? doc.scrollHeight : 0,
          body ? body.scrollHeight : 0,
          winH
        );
        var y = window.scrollY || window.pageYOffset || 0;
        var depth = Math.min(100, Math.max(0, Math.round(((y + winH) / docH) * 100)));
        state.scroll.currentPct = depth;
        if (depth > state.scroll.maxDepthPct) state.scroll.maxDepthPct = depth;
        return y;
      } catch (e) {
        return 0;
      }
    }

    function onScroll() {
      var now = Date.now();
      checkIdleGap(now);
      var y = updateScrollDepth();
      var dy = y - lastScrollY;
      var dt = Math.max(16, now - lastScrollTs);
      if (Math.abs(dy) >= 20) {
        var dir = dy > 0 ? 1 : -1;
        if (lastScrollDir !== 0 && dir !== lastScrollDir && Math.abs(dy) >= 30) {
          state.scroll.reversals += 1;
          onSignal("scroll_reversal", { reversals: state.scroll.reversals, depthPct: state.scroll.maxDepthPct });
        }
        lastScrollDir = dir;
        var vel = Math.round((Math.abs(dy) / dt) * 1000);
        velSum += vel;
        velCount += 1;
        state.scroll.avgVelocityPxPerSec = Math.round(velSum / velCount);
        if (vel > state.scroll.peakVelocityPxPerSec) state.scroll.peakVelocityPxPerSec = vel;
        lastScrollY = y;
        lastScrollTs = now;
      }
    }

    function findInteractive(el) {
      if (!el || !el.closest) return null;
      try {
        return el.closest(INTERACTIVE_SEL);
      } catch (e) {
        return null;
      }
    }

    function markHoverStart(target) {
      if (!target || !hoverStartByEl) return;
      if (!hoverStartByEl.has(target)) {
        hoverStartByEl.set(target, Date.now());
      }
    }

    function onPointerOver(ev) {
      var target = findInteractive(ev.target);
      markHoverStart(target);
    }

    function onFocusIn(ev) {
      var target = findInteractive(ev.target);
      markHoverStart(target);
    }

    function onPointerDown(ev) {
      if (ev && ev.pointerType) {
        state.context.inputModality = String(ev.pointerType);
      } else if (state.context.inputModality === "unknown") {
        state.context.inputModality = "mouse";
      }
    }

    function onTouchStart() {
      state.context.inputModality = "touch";
    }

    function onKeyDown(ev) {
      if (state.context.inputModality === "unknown" ||
          (ev && (ev.key === "Tab" || ev.key === "Enter" || ev.key === " "))) {
        state.context.inputModality = "keyboard";
      }
      checkIdleGap(Date.now());
    }

    function onMouseMove(ev) {
      var now = Date.now();
      if (now - lastMoveTs < 50) return;
      lastMoveTs = now;
      checkIdleGap(now);
      if (ev && typeof ev.clientX === "number" && typeof ev.clientY === "number") {
        if (lastMoveX !== null && lastMoveY !== null) {
          var dx = ev.clientX - lastMoveX;
          var dy = ev.clientY - lastMoveY;
          tickPtrPx += Math.round(Math.sqrt(dx * dx + dy * dy));
        }
        lastMoveX = ev.clientX;
        lastMoveY = ev.clientY;
      }
    }

    function onClick(ev) {
      var now = Date.now();
      checkIdleGap(now);
      var scr = String(getScreen() || 0);
      var target = findInteractive(ev.target) || ev.target;

      var hoverMs = 0;
      if (target && hoverStartByEl && hoverStartByEl.has(target)) {
        var entered = hoverStartByEl.get(target);
        hoverMs = Math.max(0, now - entered);
        state.hesitation.preClickHoverMsByScreen[scr] =
          (state.hesitation.preClickHoverMsByScreen[scr] || 0) + hoverMs;
        if (hoverMs > 400) {
          onSignal("hesitation", { hoverMs: hoverMs, screen: scr });
        }
      } else if (state.hesitation.preClickHoverMsByScreen[scr] === undefined) {
        state.hesitation.preClickHoverMsByScreen[scr] = 0;
      }
      lastHoverMs = hoverMs;

      var cx = typeof ev.clientX === "number" ? ev.clientX : 0;
      var cy = typeof ev.clientY === "number" ? ev.clientY : 0;
      recentClicks.push({ t: now, el: target, screen: scr, x: cx, y: cy });
      recentClicks = recentClicks.filter(function (c) {
        return c.screen === scr && now - c.t <= 800;
      });
      if (recentClicks.length >= 3) {
        var sameTarget = 0;
        for (var i = 0; i < recentClicks.length; i++) {
          var c = recentClicks[i];
          if (c.screen === scr && c.el === target && (now - c.t <= 800)) sameTarget += 1;
        }
        if (sameTarget >= 3) {
          state.hesitation.rageClicks += 1;
          recentClicks = [];
          onSignal("hesitation", { rageClicks: 1, screen: scr });
        }
      }
    }

    function onChange(ev) {
      var t = ev && ev.target;
      if (!t) return;
      var tag = (t.tagName || "").toLowerCase();
      if (tag === "input" || tag === "select") {
        recordOptionChange(getScreen(), t.id || t.name || tag);
      }
    }

    function recordOptionChange(screenNum, optKey) {
      if (!started) return;
      var scr = String(screenNum != null ? screenNum : (getScreen() || 0));
      state.hesitation.optionChangesByScreen[scr] =
        (state.hesitation.optionChangesByScreen[scr] || 0) + 1;
      if (optKey) {
        var k = String(optKey);
        if (optionHistory.length >= 2 && optionHistory[optionHistory.length - 2] === k &&
            optionHistory[optionHistory.length - 1] !== k) {
          state.hesitation.optionFlips += 1;
        }
        optionHistory.push(k);
        if (optionHistory.length > 20) optionHistory.shift();
      }
    }

    function recordLoggedEvent(type, target) {
      if (!started || !target) return;
      if (type === "click" && OPTION_TARGET_RE.test(String(target))) {
        recordOptionChange(getScreen(), String(target));
      }
    }

    function onVisibilityChange() {
      var now = Date.now();
      if (typeof document !== "undefined" && document.hidden) {
        state.context.tabSwitches += 1;
        hiddenSince = now;
        onSignal("tab_switch", { tabSwitches: state.context.tabSwitches });
      } else if (hiddenSince !== null) {
        hiddenMsInTick += Math.max(0, now - hiddenSince);
        hiddenSince = null;
      }
    }

    function onResize() {
      state.context.viewportBucket = viewportBucket();
      updateScrollDepth();
    }

    function getElementKey(el) {
      if (!el) return "el_unknown";
      if (elementKeyByEl && elementKeyByEl.has(el)) return elementKeyByEl.get(el);
      var key = el.getAttribute("data-track-id") ||
        el.id ||
        el.getAttribute("data-opt") ||
        el.getAttribute("data-mi") ||
        el.getAttribute("data-tier") ||
        el.getAttribute("data-fl") ||
        ("el_" + (++elementCounter));
      if (elementKeyByEl) elementKeyByEl.set(el, key);
      return key;
    }

    function flushVisibleElements(now, keepOpen) {
      if (!visibleSinceByEl) return;
      visibleSinceByEl.forEach(function (sinceTs, el) {
        var delta = Math.max(0, now - sinceTs);
        var key = getElementKey(el);
        state.elementDwellMs[key] = (state.elementDwellMs[key] || 0) + delta;
        if (keepOpen) {
          visibleSinceByEl.set(el, now);
        }
      });
      if (!keepOpen) visibleSinceByEl.clear();
    }

    function observeElements(selector) {
      if (!started || typeof IntersectionObserver === "undefined" || typeof document === "undefined") {
        return;
      }
      if (!observer) {
        observer = new IntersectionObserver(function (entries) {
          var now = Date.now();
          for (var i = 0; i < entries.length; i++) {
            var entry = entries[i];
            var el = entry.target;
            if (entry.isIntersecting) {
              if (visibleSinceByEl && !visibleSinceByEl.has(el)) {
                visibleSinceByEl.set(el, now);
              }
            } else if (visibleSinceByEl && visibleSinceByEl.has(el)) {
              var sinceTs = visibleSinceByEl.get(el);
              var key = getElementKey(el);
              state.elementDwellMs[key] = (state.elementDwellMs[key] || 0) + Math.max(0, now - sinceTs);
              visibleSinceByEl.delete(el);
            }
          }
        }, { threshold: 0.25 });
      }
      try {
        var els = document.querySelectorAll(selector);
        for (var i = 0; i < els.length; i++) {
          observer.observe(els[i]);
        }
      } catch (e) {}
    }

    function runHeartbeat() {
      if (!started) return;
      var now = Date.now();
      tickCount += 1;
      var isHidden = !!(typeof document !== "undefined" && document.hidden);
      if (isHidden && hiddenSince !== null) {
        hiddenMsInTick += Math.max(0, now - hiddenSince);
        hiddenSince = now;
      }
      var activeMs = Math.max(0, Math.min(1000, 1000 - hiddenMsInTick));
      hiddenMsInTick = 0;
      state.activeDwellMs += activeMs;

      var y = updateScrollDepth();
      state.secondTicks.push({
        s: tickCount,
        scr: getScreen() || 0,
        activeMs: activeMs,
        hidden: isHidden,
        scrollY: Math.round(y),
        scrollPct: state.scroll.currentPct,
        batPct: state.battery.levelPct,
        chg: state.battery.charging,
        ptrPx: tickPtrPx,
        idle: (now - lastActivityTs) > 2000
      });
      tickPtrPx = 0;
    }

    function start() {
      if (started) return;
      started = true;
      lastScrollY = (typeof window !== "undefined" && (window.scrollY || window.pageYOffset)) || 0;
      lastScrollTs = Date.now();
      lastActivityTs = Date.now();
      hiddenSince = (typeof document !== "undefined" && document.hidden) ? Date.now() : null;
      hiddenMsInTick = 0;
      state.context.viewportBucket = viewportBucket();
      state.context.reducedMotion = reducedMotionPref();
      updateScrollDepth();
      probeBattery();

      if (typeof window !== "undefined") {
        listen(window, "scroll", onScroll, { passive: true });
        listen(window, "resize", onResize, { passive: true });
      }
      if (typeof document !== "undefined") {
        listen(document, "pointerover", onPointerOver, true);
        listen(document, "pointerenter", onPointerOver, true);
        listen(document, "focusin", onFocusIn, true);
        listen(document, "pointerdown", onPointerDown, true);
        listen(document, "touchstart", onTouchStart, { passive: true, capture: true });
        listen(document, "keydown", onKeyDown, true);
        listen(document, "mousemove", onMouseMove, { passive: true });
        listen(document, "click", onClick, true);
        listen(document, "change", onChange, true);
        listen(document, "visibilitychange", onVisibilityChange, false);
      }

      if (typeof setInterval !== "undefined") {
        heartbeatId = setInterval(runHeartbeat, 1000);
      }
    }

    function stop() {
      if (heartbeatId !== null && typeof clearInterval !== "undefined") {
        clearInterval(heartbeatId);
        heartbeatId = null;
      }
      flushVisibleElements(Date.now(), false);
      if (observer && typeof observer.disconnect === "function") {
        try { observer.disconnect(); } catch (e) {}
        observer = null;
      }
      for (var i = 0; i < listeners.length; i++) {
        var l = listeners[i];
        if (l.target && l.target.removeEventListener) {
          l.target.removeEventListener(l.type, l.fn, l.opts);
        }
      }
      listeners = [];
      started = false;
    }

    function getClickContext() {
      return {
        hoverMs: lastHoverMs,
        scrollPct: state.scroll.currentPct,
        batPct: state.battery.levelPct,
        chg: state.battery.charging,
        modality: state.context.inputModality,
        viewport: state.context.viewportBucket
      };
    }

    function snapshot(adaptiveTrace) {
      updateScrollDepth();
      flushVisibleElements(Date.now(), true);
      state.context.viewportBucket = viewportBucket();
      return {
        battery: getBatterySnapshot(),
        scroll: {
          maxDepthPct: state.scroll.maxDepthPct,
          reversals: state.scroll.reversals,
          avgVelocityPxPerSec: state.scroll.avgVelocityPxPerSec,
          peakVelocityPxPerSec: state.scroll.peakVelocityPxPerSec
        },
        hesitation: {
          preClickHoverMsByScreen: JSON.parse(JSON.stringify(state.hesitation.preClickHoverMsByScreen)),
          optionChangesByScreen: JSON.parse(JSON.stringify(state.hesitation.optionChangesByScreen)),
          optionFlips: state.hesitation.optionFlips,
          idleGapsOver2s: state.hesitation.idleGapsOver2s,
          rageClicks: state.hesitation.rageClicks
        },
        context: {
          inputModality: state.context.inputModality,
          viewportBucket: state.context.viewportBucket,
          tabSwitches: state.context.tabSwitches,
          reducedMotion: !!state.context.reducedMotion
        },
        activeDwellMs: state.activeDwellMs,
        secondTicks: state.secondTicks.slice(),
        elementDwellMs: JSON.parse(JSON.stringify(state.elementDwellMs)),
        adaptiveTrace: adaptiveTrace ? JSON.parse(JSON.stringify(adaptiveTrace)) : null
      };
    }

    return {
      start: start,
      stop: stop,
      snapshot: snapshot,
      observeElements: observeElements,
      getBatterySnapshot: getBatterySnapshot,
      getClickContext: getClickContext,
      recordOptionChange: recordOptionChange,
      recordLoggedEvent: recordLoggedEvent
    };
  }

  return { create: create };
})();
