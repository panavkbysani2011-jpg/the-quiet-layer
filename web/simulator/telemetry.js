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
    "button, input, select, textarea, label, a[href], " +
    "[role=\"button\"], [role=\"link\"], [role=\"checkbox\"], [role=\"radio\"], " +
    "[tabindex]:not([tabindex=\"-1\"]), [data-opt], [data-pick], [data-addon], " +
    "[data-like], [data-save], [data-fl], [data-tier], [data-mi], [data-seat], [data-vote]";

  var OPTION_TARGET_RE =
    /^(opt_|cmp_|addon_|tier_|plan_|tip_|priority_|breakfast_|loyalty_|emi_|coupon_|rate_|member_|seat_|like|save|poll|insurance_|bag_|select_flight_|take_offer|decline_offer|shame_|fare_|pass_|refund_|keep_|acc_|add_|remove_|vip_|guest_)/;

  var STEPPER_TARGET_RE = /^qty_/;

  function isStepperElement(el) {
    if (!el) return false;
    if (el.id === "qplus" || el.id === "qmin") return true;
    if (el.hasAttribute && el.hasAttribute("data-stepper")) return true;
    if (el.closest) {
      try {
        if (el.closest("#qplus, #qmin, [data-stepper]")) return true;
      } catch (e) {}
    }
    return false;
  }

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

  function readBehavioralConsent() {
    try {
      if (typeof localStorage === "undefined") {
        return { hasRecord: false, behavioral: true, analytics: true, mode: "implicit" };
      }
      var raw = localStorage.getItem("pp_cookie_consent");
      if (!raw) {
        return { hasRecord: false, behavioral: true, analytics: true, mode: "implicit" };
      }
      var parsed = JSON.parse(raw);
      if (!parsed || typeof parsed !== "object") {
        return { hasRecord: false, behavioral: true, analytics: true, mode: "implicit" };
      }
      var behavioral = parsed.behavioral !== false;
      var analytics = parsed.analytics !== false;
      var mode = parsed.mode || (behavioral ? "all" : "essential");
      return { hasRecord: true, behavioral: behavioral, analytics: analytics, mode: mode };
    } catch (e) {
      return { hasRecord: false, behavioral: true, analytics: true, mode: "implicit" };
    }
  }

  function create(opts) {
    opts = opts || {};
    var getScreen = typeof opts.getScreen === "function" ? opts.getScreen : function () { return 0; };
    var onSignal = typeof opts.onSignal === "function" ? opts.onSignal : function () {};
    var frustrationThreshold = typeof opts.frustrationThreshold === "number" ? opts.frustrationThreshold : 40;
    var frustrationListeners = [];
    if (typeof opts.onFrustration === "function") frustrationListeners.push(opts.onFrustration);

    var started = false;
    var listeners = [];
    var heartbeatId = null;
    var observer = null;
    var consentInfo = readBehavioralConsent();
    var behavioralEnabled = consentInfo.behavioral;
    var startedAtMs = 0;
    var stoppedAtMs = 0;
    var lastHeartbeatTs = 0;
    var lastStepCheckTs = 0;
    var lastStepKey = "0";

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
      scroll: { maxDepthPct: 0, currentPct: 0, reversals: 0, scrollBacks: 0, avgVelocityPxPerSec: 0, peakVelocityPxPerSec: 0 },
      exitIntents: 0,
      hesitation: {
        preClickHoverMsByScreen: {},
        optionChangesByScreen: {},
        optionFlips: 0,
        optionOscillation: 0,
        idleGapsOver2s: 0,
        longHesitationStalls: 0,
        rageClicks: 0,
        deadClicks: 0,
        scrollThrashing: 0,
        stepperAdjustments: 0
      },
      context: {
        inputModality: "unknown",
        viewportBucket: viewportBucket(),
        tabSwitches: 0,
        reducedMotion: reducedMotionPref()
      },
      secondTicks: [],
      elementDwellMs: {},
      activeDwellMs: 0,
      clickCount: 0,
      interactiveClickCount: 0,
      pauseCount: 0,
      totalPauseMs: 0,
      maxPauseMs: 0,
      mouseDistancePx: 0,
      mouseDitherCount: 0,
      stepTimingMs: {}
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
    var recentScrollReversals = [];
    var optionHistory = [];
    var optionHistoryByScreen = {};
    var optionFlipsByScreen = {};
    var oscillatedScreens = {};
    var deadClicksByScreen = {};
    var stallCountedForCurrentIdle = false;
    var triggerOrder = [];
    var lastFrustrationNotifyTs = 0;
    var lastFrustrationNotifyScore = 0;
    var lastFrustrationNotifyScreen = null;

    var lastMoveTs = 0;
    var lastMoveX = null;
    var lastMoveY = null;
    var tickPtrPx = 0;
    var tickCount = 0;
    var mouseVelSum = 0;
    var mouseVelCount = 0;
    var prevVecX = null;
    var prevVecY = null;
    var prevVecTs = 0;

    var lastClickPos = null;
    var cumDistSinceLastClick = 0;
    var tortuositySum = 0;
    var tortuosityCount = 0;
    var tortuositySumByScreen = {};
    var tortuosityCountByScreen = {};
    var upwardScrollPx = 0;
    var lastScrollBackTs = 0;
    var lastStepperDomClickTs = 0;
    var lastExitIntentTs = 0;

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

    function computeFrustration() {
      var h = state.hesitation;
      var ragePts = Math.min(60, h.rageClicks * 30);
      var deadPts = Math.min(45, h.deadClicks * 15);
      var thrashPts = Math.min(40, h.scrollThrashing * 20);
      var oscPts = Math.min(50, h.optionOscillation * 25);
      var stallPts = Math.min(36, h.longHesitationStalls * 12);
      var score = Math.min(100, Math.round(ragePts + deadPts + thrashPts + oscPts + stallPts));

      var triggers = triggerOrder.slice();
      var activeMap = {
        rage_click: h.rageClicks > 0,
        dead_click: h.deadClicks > 0,
        scroll_thrashing: h.scrollThrashing > 0,
        option_oscillation: h.optionOscillation > 0,
        long_hesitation: h.longHesitationStalls > 0
      };
      var keys = ["rage_click", "dead_click", "scroll_thrashing", "option_oscillation", "long_hesitation"];
      for (var i = 0; i < keys.length; i++) {
        if (activeMap[keys[i]] && triggers.indexOf(keys[i]) === -1) {
          triggers.push(keys[i]);
        }
      }
      return {
        score: score,
        triggers: triggers,
        counts: {
          rageClicks: h.rageClicks,
          deadClicks: h.deadClicks,
          scrollThrashing: h.scrollThrashing,
          optionOscillation: h.optionOscillation,
          longHesitationStalls: h.longHesitationStalls
        }
      };
    }

    function notifyFrustration(triggerName, scr) {
      var info = computeFrustration();
      if (info.score < frustrationThreshold) return;
      var now = Date.now();
      var scrStr = String(scr != null ? scr : (getScreen() || 0));
      var sameScreen = lastFrustrationNotifyScreen === scrStr;
      var cooldownActive = (now - lastFrustrationNotifyTs) < 15000;
      var bigJump = (info.score - lastFrustrationNotifyScore) >= 25;
      if (sameScreen && cooldownActive && !bigJump) return;
      if (cooldownActive && !bigJump) return;

      lastFrustrationNotifyTs = now;
      lastFrustrationNotifyScore = info.score;
      lastFrustrationNotifyScreen = scrStr;

      var payload = {
        score: info.score,
        triggers: info.triggers,
        latestTrigger: triggerName,
        screen: scrStr,
        counts: info.counts
      };
      for (var i = 0; i < frustrationListeners.length; i++) {
        try { frustrationListeners[i](payload); } catch (e) {}
      }
    }

    function recordFrustrationTrigger(triggerName, scr) {
      if (triggerOrder.indexOf(triggerName) === -1) {
        triggerOrder.push(triggerName);
      }
      notifyFrustration(triggerName, scr);
    }

    function onFrustration(fn) {
      if (typeof fn !== "function") return function () {};
      frustrationListeners.push(fn);
      return function () {
        var idx = frustrationListeners.indexOf(fn);
        if (idx !== -1) frustrationListeners.splice(idx, 1);
      };
    }

    function computeHesitationIndex() {
      var h = state.hesitation;
      var hoverTotal = 0;
      var hKeys = Object.keys(h.preClickHoverMsByScreen || {});
      for (var i = 0; i < hKeys.length; i++) {
        hoverTotal += Number(h.preClickHoverMsByScreen[hKeys[i]] || 0);
      }
      var optChanges = 0;
      var oKeys = Object.keys(h.optionChangesByScreen || {});
      for (var j = 0; j < oKeys.length; j++) {
        optChanges += Number(h.optionChangesByScreen[oKeys[j]] || 0);
      }
      var pausePts = Math.min(30, state.pauseCount * 8 + Math.round(state.maxPauseMs / 500));
      var hoverPts = Math.min(20, Math.round(hoverTotal / 400));
      var optionPts = Math.min(25, h.optionFlips * 10 + optChanges * 2);
      var ditherPts = Math.min(15, state.mouseDitherCount * 3);
      var scrollBackPts = Math.min(10, state.scroll.scrollBacks * 5);
      return Math.min(100, Math.round(pausePts + hoverPts + optionPts + ditherPts + scrollBackPts));
    }

    function updateStepTiming(now, isClick) {
      if (!started) return;
      var scrKey = String(getScreen() || 0);
      var isHidden = !!(typeof document !== "undefined" && document.hidden);
      if (lastStepCheckTs > 0 && lastStepKey !== null) {
        var dt = Math.max(0, now - lastStepCheckTs);
        if (!state.stepTimingMs[lastStepKey]) {
          state.stepTimingMs[lastStepKey] = { totalMs: 0, activeMs: 0, clicks: 0 };
        }
        state.stepTimingMs[lastStepKey].totalMs += dt;
        if (!isHidden) state.stepTimingMs[lastStepKey].activeMs += dt;
      }
      if (!state.stepTimingMs[scrKey]) {
        state.stepTimingMs[scrKey] = { totalMs: 0, activeMs: 0, clicks: 0 };
      }
      if (isClick) state.stepTimingMs[scrKey].clicks += 1;
      lastStepCheckTs = now;
      lastStepKey = scrKey;
    }

    function checkIdleGap(now) {
      var scr = getScreen();
      var gap = now - lastActivityTs;
      if (scr > 0 && gap > 1500) {
        state.pauseCount += 1;
        state.totalPauseMs += gap;
        if (gap > state.maxPauseMs) state.maxPauseMs = gap;
      }
      if (scr > 0 && gap > 2000) {
        state.hesitation.idleGapsOver2s += 1;
        onSignal("hesitation", { idleGaps: 1, screen: scr });
      }
      if (scr > 0 && gap > 3000 && !stallCountedForCurrentIdle) {
        state.hesitation.longHesitationStalls += 1;
        onSignal("long_hesitation", {
          longHesitationStalls: state.hesitation.longHesitationStalls,
          gapMs: gap,
          screen: scr
        });
        recordFrustrationTrigger("long_hesitation", scr);
      }
      stallCountedForCurrentIdle = false;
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
          recentScrollReversals.push(now);
          recentScrollReversals = recentScrollReversals.filter(function (ts) {
            return (now - ts) <= 3000;
          });
          if (recentScrollReversals.length >= 3) {
            state.hesitation.scrollThrashing += 1;
            recentScrollReversals = [];
            onSignal("scroll_thrash", {
              scrollThrashing: state.hesitation.scrollThrashing,
              reversals: state.scroll.reversals,
              screen: getScreen()
            });
            recordFrustrationTrigger("scroll_thrashing", getScreen());
          }
        }
        lastScrollDir = dir;
        if (dy < 0) {
          upwardScrollPx += Math.abs(dy);
          if (state.scroll.maxDepthPct > 35 && upwardScrollPx > 180) {
            upwardScrollPx = 0;
            if ((now - lastScrollBackTs) >= 400) {
              lastScrollBackTs = now;
              state.scroll.scrollBacks += 1;
              onSignal("scroll_back", {
                scrollBacks: state.scroll.scrollBacks,
                depthPct: state.scroll.currentPct,
                maxDepthPct: state.scroll.maxDepthPct,
                screen: getScreen()
              });
            }
          }
        } else {
          upwardScrollPx = 0;
        }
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
      // Touch often has no preceding mousemove. Record the pause before the
      // synthesized click resets lastActivityTs.
      checkIdleGap(Date.now());
    }

    function onKeyDown(ev) {
      if (state.context.inputModality === "unknown" ||
          (ev && (ev.key === "Tab" || ev.key === "Enter" || ev.key === " "))) {
        state.context.inputModality = "keyboard";
      }
      checkIdleGap(Date.now());
    }

    function onMouseMove(ev) {
      if (!behavioralEnabled) return;
      var now = Date.now();
      var dt = now - lastMoveTs;
      if (dt < 50) return;
      lastMoveTs = now;
      checkIdleGap(now);
      if (ev && typeof ev.clientX === "number" && typeof ev.clientY === "number") {
        if (lastMoveX !== null && lastMoveY !== null) {
          var dx = ev.clientX - lastMoveX;
          var dy = ev.clientY - lastMoveY;
          var segDist = Math.sqrt(dx * dx + dy * dy);
          var roundedSeg = Math.round(segDist);
          tickPtrPx += roundedSeg;
          state.mouseDistancePx += roundedSeg;
          if (dt > 0 && dt < 2000 && segDist > 0) {
            mouseVelSum += (segDist / (dt / 1000));
            mouseVelCount += 1;
          }
          if (segDist >= 4) {
            if (prevVecX !== null && prevVecY !== null && (now - prevVecTs) <= 500) {
              var prevDist = Math.sqrt(prevVecX * prevVecX + prevVecY * prevVecY);
              if (prevDist >= 4) {
                var cos = (dx * prevVecX + dy * prevVecY) / (segDist * prevDist);
                if (cos < -0.5) {
                  state.mouseDitherCount += 1;
                }
              }
            }
            prevVecX = dx;
            prevVecY = dy;
            prevVecTs = now;
          }
          if (lastClickPos !== null) {
            cumDistSinceLastClick += segDist;
          }
        }
        lastMoveX = ev.clientX;
        lastMoveY = ev.clientY;
      }
    }

    function onMouseLeave(ev) {
      if (!started || !ev || typeof ev.clientY !== "number") return;
      if (ev.clientY <= 4) {
        var now = Date.now();
        if (now - lastExitIntentTs < 300) return;
        lastExitIntentTs = now;
        state.exitIntents += 1;
        onSignal("exit_intent", {
          exitIntents: state.exitIntents,
          clientY: ev.clientY,
          screen: getScreen()
        });
      }
    }

    function onClick(ev) {
      var now = Date.now();
      state.clickCount += 1;
      updateStepTiming(now, true);
      checkIdleGap(now);
      var scr = String(getScreen() || 0);
      var rawTarget = ev && ev.target;
      var interactive = findInteractive(rawTarget);
      if (interactive) state.interactiveClickCount += 1;
      var target = interactive || rawTarget;
      if (!behavioralEnabled) return;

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

      if (Number(scr) > 0 && rawTarget) {
        var hasSelection = false;
        try {
          var sel = typeof window !== "undefined" && window.getSelection && window.getSelection();
          hasSelection = !!(sel && String(sel).length > 0);
        } catch (e) {}
        var isDisabled = !!(interactive && (interactive.disabled || (interactive.getAttribute && interactive.getAttribute("aria-disabled") === "true")));
        var tag = (rawTarget.tagName || "").toLowerCase();
        var isRootOrContainer = !tag || tag === "html" || tag === "body" ||
          rawTarget.id === "app" ||
          (rawTarget.classList && (rawTarget.classList.contains("lab") || rawTarget.classList.contains("inner")));
        var inClarifyBanner = !!(rawTarget.closest && rawTarget.closest("#ql-clarify-banner"));
        if (!hasSelection && !inClarifyBanner && (isDisabled || (!interactive && !isRootOrContainer))) {
          state.hesitation.deadClicks += 1;
          deadClicksByScreen[scr] = (deadClicksByScreen[scr] || 0) + 1;
          onSignal("dead_click", { deadClicks: state.hesitation.deadClicks, screen: scr });
          recordFrustrationTrigger("dead_click", scr);
        }
      }

      var cx = typeof ev.clientX === "number" ? ev.clientX : 0;
      var cy = typeof ev.clientY === "number" ? ev.clientY : 0;
      var isPointerClick = !(cx === 0 && cy === 0 && ev && ev.detail === 0);
      if (isPointerClick) {
        if (lastMoveX !== null && lastMoveY !== null && lastClickPos !== null) {
          var tailDx = cx - lastMoveX;
          var tailDy = cy - lastMoveY;
          cumDistSinceLastClick += Math.sqrt(tailDx * tailDx + tailDy * tailDy);
        }
        lastMoveX = cx;
        lastMoveY = cy;
        if (lastClickPos !== null && lastClickPos.screen === scr) {
          var straightDx = cx - lastClickPos.x;
          var straightDy = cy - lastClickPos.y;
          var straightDist = Math.sqrt(straightDx * straightDx + straightDy * straightDy);
          var minDirectPx = 24;
          if (straightDist >= minDirectPx) {
            var ratio = Math.max(1, cumDistSinceLastClick / straightDist);
            tortuositySum += ratio;
            tortuosityCount += 1;
            tortuositySumByScreen[scr] = (tortuositySumByScreen[scr] || 0) + ratio;
            tortuosityCountByScreen[scr] = (tortuosityCountByScreen[scr] || 0) + 1;
          }
        }
        cumDistSinceLastClick = 0;
        lastClickPos = { x: cx, y: cy, screen: scr };
      }
      var isStepper = isStepperElement(rawTarget) || isStepperElement(target);
      if (isStepper) {
        state.hesitation.stepperAdjustments += 1;
        lastStepperDomClickTs = now;
        onSignal("stepper_adjustment", {
          stepperAdjustments: state.hesitation.stepperAdjustments,
          screen: scr
        });
      } else {
        recentClicks.push({ t: now, el: target, screen: scr, x: cx, y: cy });
        recentClicks = recentClicks.filter(function (c) {
          return c.screen === scr && now - c.t <= 900;
        });
        if (recentClicks.length >= 3) {
          var sameTarget = 0;
          for (var i = 0; i < recentClicks.length; i++) {
            var c = recentClicks[i];
            var near = Math.abs(c.x - cx) <= 40 && Math.abs(c.y - cy) <= 40;
            if (c.screen === scr && (c.el === target || near) && (now - c.t <= 900)) sameTarget += 1;
          }
          if (sameTarget >= 3) {
            state.hesitation.rageClicks += 1;
            recentClicks = [];
            onSignal("hesitation", { rageClicks: 1, screen: scr });
            recordFrustrationTrigger("rage_click", scr);
          }
        }
      }
    }

    function onChange(ev) {
      var t = ev && ev.target;
      if (!t) return;
      if (isStepperElement(t) || STEPPER_TARGET_RE.test(t.id || t.name || "")) return;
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

        if (!optionHistoryByScreen[scr]) optionHistoryByScreen[scr] = [];
        var scrHist = optionHistoryByScreen[scr];
        if (scrHist.length >= 2 && scrHist[scrHist.length - 2] === k &&
            scrHist[scrHist.length - 1] !== k) {
          optionFlipsByScreen[scr] = (optionFlipsByScreen[scr] || 0) + 1;
          if (optionFlipsByScreen[scr] >= 3 &&
              (!oscillatedScreens[scr] || optionFlipsByScreen[scr] % 3 === 0)) {
            oscillatedScreens[scr] = true;
            state.hesitation.optionOscillation += 1;
            onSignal("option_oscillation", {
              optionOscillation: state.hesitation.optionOscillation,
              flipsOnScreen: optionFlipsByScreen[scr],
              screen: scr
            });
            recordFrustrationTrigger("option_oscillation", scr);
          }
        }
        scrHist.push(k);
        if (scrHist.length > 20) scrHist.shift();
      }
    }

    function recordLoggedEvent(type, target) {
      if (!started || !target) return;
      var tgt = String(target);
      if (type === "click" && STEPPER_TARGET_RE.test(tgt)) {
        var now = Date.now();
        if ((now - lastStepperDomClickTs) > 50) {
          state.hesitation.stepperAdjustments += 1;
          onSignal("stepper_adjustment", {
            stepperAdjustments: state.hesitation.stepperAdjustments,
            screen: getScreen()
          });
        }
        return;
      }
      if (type === "click" && OPTION_TARGET_RE.test(tgt)) {
        recordOptionChange(getScreen(), tgt);
      }
    }

    function onVisibilityChange() {
      var now = Date.now();
      if (typeof document !== "undefined" && document.hidden) {
        state.context.tabSwitches += 1;
        flushVisibleElements(now, true);
        hiddenSince = now;
        // Time away from the task must not become a hesitation on return.
        lastActivityTs = now;
        stallCountedForCurrentIdle = false;
        onSignal("tab_switch", { tabSwitches: state.context.tabSwitches });
      } else if (hiddenSince !== null) {
        hiddenMsInTick += Math.max(0, now - hiddenSince);
        hiddenSince = null;
        if (visibleSinceByEl) visibleSinceByEl.forEach(function (_, el) {
          visibleSinceByEl.set(el, now);
        });
        lastActivityTs = now;
        stallCountedForCurrentIdle = false;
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
      if (hiddenSince !== null) {
        if (!keepOpen) visibleSinceByEl.clear();
        return;
      }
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
      if (!started || !behavioralEnabled || typeof IntersectionObserver === "undefined" || typeof document === "undefined") {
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
              if (hiddenSince === null) state.elementDwellMs[key] = (state.elementDwellMs[key] || 0) + Math.max(0, now - sinceTs);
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
      lastHeartbeatTs = now;
      updateStepTiming(now, false);
      tickCount += 1;
      var isHidden = !!(typeof document !== "undefined" && document.hidden);
      if (isHidden && hiddenSince !== null) {
        hiddenMsInTick += Math.max(0, now - hiddenSince);
        hiddenSince = now;
      }
      var activeMs = Math.max(0, Math.min(1000, 1000 - hiddenMsInTick));
      hiddenMsInTick = 0;
      state.activeDwellMs += activeMs;

      var scrNow = getScreen() || 0;
      if (scrNow > 0 && !isHidden && (now - lastActivityTs) > 3000 && !stallCountedForCurrentIdle) {
        stallCountedForCurrentIdle = true;
        state.hesitation.longHesitationStalls += 1;
        onSignal("long_hesitation", {
          longHesitationStalls: state.hesitation.longHesitationStalls,
          gapMs: now - lastActivityTs,
          screen: scrNow
        });
        recordFrustrationTrigger("long_hesitation", scrNow);
      }

      var y = updateScrollDepth();
      var frustNow = computeFrustration();
      state.secondTicks.push({
        s: tickCount,
        scr: scrNow,
        activeMs: activeMs,
        hidden: isHidden,
        scrollY: Math.round(y),
        scrollPct: state.scroll.currentPct,
        batPct: state.battery.levelPct,
        chg: state.battery.charging,
        ptrPx: tickPtrPx,
        idle: !isHidden && (now - lastActivityTs) > 2000,
        frust: frustNow.score
      });
      tickPtrPx = 0;
    }

    function onConsentChanged() {
      consentInfo = readBehavioralConsent();
      behavioralEnabled = consentInfo.behavioral;
    }

    function start() {
      if (started) return;
      started = true;
      consentInfo = readBehavioralConsent();
      behavioralEnabled = consentInfo.behavioral;
      var now = Date.now();
      startedAtMs = now;
      stoppedAtMs = 0;
      lastHeartbeatTs = now;
      lastStepCheckTs = now;
      lastStepKey = String(getScreen() || 0);
      lastScrollY = (typeof window !== "undefined" && (window.scrollY || window.pageYOffset)) || 0;
      lastScrollTs = now;
      lastActivityTs = now;
      hiddenSince = (typeof document !== "undefined" && document.hidden) ? now : null;
      hiddenMsInTick = 0;
      state.context.viewportBucket = viewportBucket();
      state.context.reducedMotion = reducedMotionPref();
      if (behavioralEnabled) {
        updateScrollDepth();
        probeBattery();
      }

      if (typeof window !== "undefined") {
        listen(window, "resize", onResize, { passive: true });
        listen(window, "ql:consent-changed", onConsentChanged, false);
        if (behavioralEnabled) {
          listen(window, "scroll", onScroll, { passive: true });
        }
      }
      if (typeof document !== "undefined") {
        listen(document, "click", onClick, true);
        listen(document, "change", onChange, true);
        listen(document, "visibilitychange", onVisibilityChange, false);
        if (behavioralEnabled) {
          listen(document, "pointerover", onPointerOver, true);
          listen(document, "pointerenter", onPointerOver, true);
          listen(document, "focusin", onFocusIn, true);
          listen(document, "pointerdown", onPointerDown, true);
          listen(document, "touchstart", onTouchStart, { passive: true, capture: true });
          listen(document, "keydown", onKeyDown, true);
          listen(document, "mousemove", onMouseMove, { passive: true });
          listen(document, "mouseleave", onMouseLeave, false);
        }
      }

      if (typeof setInterval !== "undefined") {
        heartbeatId = setInterval(runHeartbeat, 1000);
      }
    }

    function stop() {
      var now = Date.now();
      if (started && lastHeartbeatTs > 0) {
        var isHidden = !!(typeof document !== "undefined" && document.hidden);
        if (!isHidden) {
          state.activeDwellMs += Math.max(0, Math.min(1000, now - lastHeartbeatTs));
        }
        lastHeartbeatTs = now;
      }
      updateStepTiming(now, false);
      if (started) stoppedAtMs = now;
      if (heartbeatId !== null && typeof clearInterval !== "undefined") {
        clearInterval(heartbeatId);
        heartbeatId = null;
      }
      flushVisibleElements(now, false);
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

    function getTortuosityByScreen() {
      var out = {};
      var keys = Object.keys(tortuosityCountByScreen);
      for (var i = 0; i < keys.length; i++) {
        var k = keys[i];
        var cnt = tortuosityCountByScreen[k];
        if (cnt > 0) {
          out[k] = Math.round((tortuositySumByScreen[k] / cnt) * 1000) / 1000;
        }
      }
      return out;
    }

    function snapshot(adaptiveTrace) {
      var now = Date.now();
      if (started) {
        updateStepTiming(now, false);
        if (lastHeartbeatTs > 0 && !(typeof document !== "undefined" && document.hidden)) {
          state.activeDwellMs += Math.max(0, Math.min(1000, now - lastHeartbeatTs));
          lastHeartbeatTs = now;
        }
      }
      if (behavioralEnabled) {
        updateScrollDepth();
        flushVisibleElements(now, true);
      }
      state.context.viewportBucket = viewportBucket();
      var frust = computeFrustration();
      var hesIdx = computeHesitationIndex();
      var avgTortuosity = tortuosityCount > 0
        ? Math.round((tortuositySum / tortuosityCount) * 1000) / 1000
        : 0;
      var mouseVelocityAvg = mouseVelCount > 0 ? Math.round(mouseVelSum / mouseVelCount) : 0;
      var taskDurationMs = startedAtMs > 0 ? Math.max(0, (stoppedAtMs || now) - startedAtMs) : 0;
      return {
        consent: {
          mode: consentInfo.mode,
          behavioral: behavioralEnabled
        },
        taskDurationMs: taskDurationMs,
        clickCount: state.clickCount,
        interactiveClickCount: state.interactiveClickCount,
        pauseCount: state.pauseCount,
        totalPauseMs: state.totalPauseMs,
        maxPauseMs: state.maxPauseMs,
        mouseDistancePx: state.mouseDistancePx,
        mouseDitherCount: state.mouseDitherCount,
        mouseVelocityAvg: mouseVelocityAvg,
        optionReversals: state.hesitation.optionFlips,
        hesitationIndex: hesIdx,
        stepTimingMs: JSON.parse(JSON.stringify(state.stepTimingMs)),
        battery: behavioralEnabled ? getBatterySnapshot() : { supported: false, startPct: null, endPct: null, drainDelta: null, levelPct: null, levelBucket: null, charging: null },
        scroll: {
          maxDepthPct: state.scroll.maxDepthPct,
          reversals: state.scroll.reversals,
          scrollBacks: state.scroll.scrollBacks,
          avgVelocityPxPerSec: state.scroll.avgVelocityPxPerSec,
          peakVelocityPxPerSec: state.scroll.peakVelocityPxPerSec
        },
        hesitation: {
          preClickHoverMsByScreen: JSON.parse(JSON.stringify(state.hesitation.preClickHoverMsByScreen)),
          optionChangesByScreen: JSON.parse(JSON.stringify(state.hesitation.optionChangesByScreen)),
          optionFlips: state.hesitation.optionFlips,
          optionReversals: state.hesitation.optionFlips,
          optionOscillation: state.hesitation.optionOscillation,
          idleGapsOver2s: state.hesitation.idleGapsOver2s,
          longHesitationStalls: state.hesitation.longHesitationStalls,
          pauseCount: state.pauseCount,
          totalPauseMs: state.totalPauseMs,
          maxPauseMs: state.maxPauseMs,
          mouseDistancePx: state.mouseDistancePx,
          mouseDitherCount: state.mouseDitherCount,
          mouseVelocityAvg: mouseVelocityAvg,
          hesitationIndex: hesIdx,
          rageClicks: state.hesitation.rageClicks,
          deadClicks: state.hesitation.deadClicks,
          scrollThrashing: state.hesitation.scrollThrashing,
          stepperAdjustments: state.hesitation.stepperAdjustments,
          tortuosityByScreen: getTortuosityByScreen()
        },
        tortuosity: avgTortuosity,
        scrollBacks: state.scroll.scrollBacks,
        exitIntents: state.exitIntents,
        frustrationScore: frust.score,
        frustrationTriggers: frust.triggers,
        frustration: {
          score: frust.score,
          triggers: frust.triggers.slice(),
          counts: frust.counts,
          deadClicksByScreen: JSON.parse(JSON.stringify(deadClicksByScreen)),
          threshold: frustrationThreshold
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
      getSnapshot: snapshot,
      onFrustration: onFrustration,
      observeElements: observeElements,
      getBatterySnapshot: getBatterySnapshot,
      getClickContext: getClickContext,
      recordOptionChange: recordOptionChange,
      recordLoggedEvent: recordLoggedEvent
    };
  }

  return { create: create };
})();
