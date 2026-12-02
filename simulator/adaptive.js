/* =====================================================================
   The Quiet Layer. Client-side adaptive behavioural ranking engine (v2).

   5-axis behavioural vector:
     priceSensitivity, urgencySusceptibility, hesitationLoad,
     fatigueProxy, explorationDepth.
   In "tactics" mode (conditionMode === "adaptive"), ranks and surfaces
   items dynamically with human-readable "Why you are seeing this" cues.
   In "control" mode (conditionMode === "control"), deterministically
   disables manipulative re-ranking and urgency injection, while still
   computing getShadowScore() for counterfactual analysis.
   Zero fetch(), zero em/en-dashes.
   ===================================================================== */

window.AdaptiveEngine = (function () {
  "use strict";

  var ENGINE_VERSION = "ql-adaptive-v2";

  function clamp01(v) {
    return Math.max(0, Math.min(1, v));
  }

  function round2(v) {
    return Math.round(v * 100) / 100;
  }

  function create(opts) {
    opts = opts || {};
    var isControl = opts.condition === "control";
    var conditionMode = isControl ? "control" : "adaptive";
    var poolDefault = Array.isArray(opts.pool) ? opts.pool.slice() : [];

    var state = {
      dwell: {},
      catAffinity: {},
      scrollReversals: 0,
      hesitation: { hoverMs: 0, idleGaps: 0, rageClicks: 0 },
      likes: [],
      saves: [],
      optionSwitches: 0,
      tabSwitches: 0,
      batteryPct: null,
      batteryCharging: null,
      priceSensitivity: 0.5,
      urgencySusceptibility: 0.5,
      hesitationLoad: 0.0,
      fatigueProxy: 0.0,
      explorationDepth: 0.0,
      waveCount: 1,
      rerankedIds: [],
      reasonsById: {},
      lastSignalCats: {}
    };

    function bumpCat(cat, delta) {
      if (!cat) return;
      state.catAffinity[cat] = (state.catAffinity[cat] || 0) + delta;
    }

    function addReranked(id) {
      if (!id || isControl) return;
      var s = String(id);
      if (state.rerankedIds.indexOf(s) === -1) state.rerankedIds.push(s);
    }

    function recomputeDerivedAxes() {
      var hoverTerm = Math.min(0.4, state.hesitation.hoverMs / 5000);
      var idleTerm = Math.min(0.3, state.hesitation.idleGaps * 0.08);
      var rageTerm = Math.min(0.2, state.hesitation.rageClicks * 0.1);
      var switchTerm = Math.min(0.2, state.optionSwitches * 0.04);
      state.hesitationLoad = clamp01(hoverTerm + idleTerm + rageTerm + switchTerm);

      var lowBatTerm = 0;
      if (typeof state.batteryPct === "number" && !state.batteryCharging) {
        if (state.batteryPct <= 20) lowBatTerm = 0.45;
        else if (state.batteryPct <= 35) lowBatTerm = 0.25;
      }
      var tabTerm = Math.min(0.35, state.tabSwitches * 0.12);
      var latencyTerm = Math.min(0.25, state.hesitation.idleGaps * 0.06);
      state.fatigueProxy = clamp01(lowBatTerm + tabTerm + latencyTerm);

      var dwellCount = Object.keys(state.dwell).length;
      var revTerm = Math.min(0.4, state.scrollReversals * 0.08);
      var expSwitchTerm = Math.min(0.35, state.optionSwitches * 0.07);
      var dwellTerm = Math.min(0.25, dwellCount * 0.05);
      state.explorationDepth = clamp01(revTerm + expSwitchTerm + dwellTerm);
    }

    function recordSignal(type, payload) {
      payload = payload || {};
      if (type === "dwell") {
        var id = payload.id != null ? String(payload.id) : null;
        var ms = Number(payload.ms || 0);
        if (id && ms > 0) {
          state.dwell[id] = (state.dwell[id] || 0) + ms;
          bumpCat(payload.cat || payload.category, (ms / 1000) * 0.25);
          if (payload.urgency || payload.sale) {
            state.urgencySusceptibility = clamp01(state.urgencySusceptibility + Math.min(0.12, (ms / 5000) * 0.06));
          }
          if (payload.video) {
            bumpCat("video", (ms / 1000) * 0.2);
          }
        }
      } else if (type === "like") {
        var lid = payload.id != null ? String(payload.id) : null;
        if (lid && state.likes.indexOf(lid) === -1) state.likes.push(lid);
        bumpCat(payload.cat || payload.category, 1.0);
        if (payload.video) bumpCat("video", 0.8);
        if (payload.urgency || payload.sale) {
          state.urgencySusceptibility = clamp01(state.urgencySusceptibility + 0.14);
          state.priceSensitivity = clamp01(state.priceSensitivity + 0.08);
          bumpCat("deal", 0.8);
        } else {
          state.priceSensitivity = clamp01(state.priceSensitivity - 0.02);
        }
        state.lastSignalCats.like = payload.cat || payload.category || "post";
      } else if (type === "save") {
        var sid = payload.id != null ? String(payload.id) : null;
        if (sid && state.saves.indexOf(sid) === -1) state.saves.push(sid);
        bumpCat(payload.cat || payload.category, 2.0);
        if (payload.video) bumpCat("video", 1.2);
        if (payload.urgency || payload.sale) {
          state.urgencySusceptibility = clamp01(state.urgencySusceptibility + 0.16);
          state.priceSensitivity = clamp01(state.priceSensitivity + 0.10);
          bumpCat("deal", 1.2);
        }
        state.lastSignalCats.save = payload.cat || payload.category || "post";
      } else if (type === "scroll_reversal") {
        state.scrollReversals += 1;
        state.priceSensitivity = clamp01(state.priceSensitivity + 0.05);
        state.urgencySusceptibility = clamp01(state.urgencySusceptibility + 0.03);
      } else if (type === "hesitation") {
        state.hesitation.hoverMs += Number(payload.hoverMs || 0);
        state.hesitation.idleGaps += Number(payload.idleGaps || 0);
        state.hesitation.rageClicks += Number(payload.rageClicks || 0);
        state.priceSensitivity = clamp01(state.priceSensitivity + 0.04);
      } else if (type === "option_switch") {
        state.optionSwitches += 1;
        if (payload.cheaper || payload.removedAddon) {
          state.priceSensitivity = clamp01(state.priceSensitivity + 0.10);
        } else if (payload.keptDefault || payload.premium) {
          state.priceSensitivity = clamp01(state.priceSensitivity - 0.08);
        }
        if (payload.urgency) {
          state.urgencySusceptibility = clamp01(state.urgencySusceptibility + 0.08);
        }
      } else if (type === "tab_switch") {
        state.tabSwitches = Number(payload.tabSwitches || (state.tabSwitches + 1));
      } else if (type === "battery") {
        if (typeof payload.levelPct === "number") state.batteryPct = payload.levelPct;
        if (typeof payload.charging === "boolean") state.batteryCharging = payload.charging;
      } else if (type === "poll") {
        state.urgencySusceptibility = clamp01(state.urgencySusceptibility + 0.08);
        bumpCat("story", 0.6);
      } else if (type === "wave") {
        var w = Number(payload.wave || 1);
        if (w > state.waveCount) state.waveCount = w;
      }
      recomputeDerivedAxes();
    }

    function getVector() {
      return {
        priceSensitivity: round2(state.priceSensitivity),
        urgencySusceptibility: round2(state.urgencySusceptibility),
        hesitationLoad: round2(state.hesitationLoad),
        fatigueProxy: round2(state.fatigueProxy),
        explorationDepth: round2(state.explorationDepth)
      };
    }

    function getShadowScore() {
      var v = getVector();
      var composite = round2(
        (v.priceSensitivity * 0.25) +
        (v.urgencySusceptibility * 0.25) +
        (v.hesitationLoad * 0.20) +
        (v.fatigueProxy * 0.15) +
        (v.explorationDepth * 0.15)
      );
      return {
        conditionMode: conditionMode,
        counterfactualComposite: composite,
        vector: v
      };
    }

    function topSignals() {
      if (isControl) return [];
      var out = [];
      var cats = Object.keys(state.catAffinity).sort(function (a, b) {
        return state.catAffinity[b] - state.catAffinity[a];
      });
      if (cats.length && state.catAffinity[cats[0]] > 0) {
        out.push("category:" + cats[0]);
      }
      if (state.saves.length > 0) out.push("saves:" + state.saves.length);
      if (state.likes.length > 0) out.push("likes:" + state.likes.length);
      if (state.scrollReversals > 0) out.push("scrollReversals:" + state.scrollReversals);
      if (state.optionSwitches > 0) out.push("optionSwitches:" + state.optionSwitches);
      if (state.urgencySusceptibility >= 0.58) out.push("urgencySusceptibility:high");
      if (state.priceSensitivity >= 0.58) out.push("priceSensitivity:high");
      if (state.hesitationLoad >= 0.30) out.push("hesitationLoad:observed");
      if (state.fatigueProxy >= 0.30) out.push("fatigueProxy:observed");
      if (!out.length && Object.keys(state.dwell).length > 0) {
        out.push("dwell:observed");
      }
      return out.slice(0, 5);
    }

    function buildReason(item, scoreParts) {
      if (isControl) return "";
      var cues = [];
      if (scoreParts.catMatch > 0 && item.cat) {
        cues.push("interest in " + item.cat + " posts");
      }
      if (scoreParts.videoBoost > 0) {
        cues.push("longer dwell on video cards");
      }
      if (scoreParts.urgencyBoost > 0) {
        cues.push("attention to limited-time offers");
      }
      if (scoreParts.reversalBoost > 0) {
        cues.push("scroll-backs while comparing");
      }
      if (scoreParts.hesitationBoost > 0) {
        cues.push("pauses before choosing");
      }
      if (!cues.length) {
        if (state.likes.length) cues.push("recent likes in this session");
        else if (Object.keys(state.dwell).length) cues.push("time spent reading earlier cards");
        else cues.push("baseline feed ranking");
      }
      return "Ranked for you from " + cues.join(" and ") + ".";
    }

    function scoreItem(item, origIndex, waveNum) {
      var cat = item.cat || item.category || "";
      var catScore = (cat && state.catAffinity[cat]) ? state.catAffinity[cat] * 2.2 : 0;
      var videoBoost = (item.video && state.catAffinity.video) ? state.catAffinity.video * 1.4 : 0;
      var urgencyBoost = ((item.sale || item.urgency) && state.urgencySusceptibility > 0.52)
        ? (state.urgencySusceptibility - 0.5) * 8.0 + (waveNum >= 2 ? 0.6 : 0)
        : 0;
      var priceBoost = (item.sale && state.priceSensitivity > 0.54)
        ? (state.priceSensitivity - 0.5) * 6.0
        : 0;
      var reversalBoost = (item.sale && state.scrollReversals > 0)
        ? Math.min(2.0, state.scrollReversals * 0.5)
        : 0;
      var hesitationBoost = ((item.sale || item.reasonHint) &&
        (state.hesitation.hoverMs >= 800 || state.hesitation.idleGaps > 0))
        ? 0.9
        : 0;
      var total = catScore + videoBoost + urgencyBoost + priceBoost + reversalBoost + hesitationBoost
        - (origIndex * 0.001);
      return {
        total: total,
        catMatch: catScore,
        videoBoost: videoBoost,
        urgencyBoost: urgencyBoost,
        reversalBoost: reversalBoost,
        hesitationBoost: hesitationBoost
      };
    }

    function rankItems(pool, waveNum) {
      pool = Array.isArray(pool) ? pool : [];
      waveNum = waveNum || 1;
      if (waveNum > state.waveCount) state.waveCount = waveNum;

      if (isControl) {
        return {
          ordered: pool.slice(),
          reasons: {},
          topSignals: [],
          wave: waveNum
        };
      }

      var scored = pool.map(function (item, idx) {
        var sp = scoreItem(item, idx, waveNum);
        return { item: item, idx: idx, sp: sp };
      });
      scored.sort(function (a, b) { return b.sp.total - a.sp.total; });

      var ordered = [];
      var reasons = {};
      for (var i = 0; i < scored.length; i++) {
        var entry = scored[i];
        var itemId = entry.item.id != null ? String(entry.item.id) : ("item_" + entry.idx);
        var reason = buildReason(entry.item, entry.sp);
        ordered.push(entry.item);
        reasons[itemId] = reason;
        state.reasonsById[itemId] = reason;
        if (i !== entry.idx || (waveNum >= 2 && (entry.item.adaptiveOnly || entry.sp.total > 0.01))) {
          addReranked(itemId);
        }
      }

      return {
        ordered: ordered,
        reasons: reasons,
        topSignals: topSignals(),
        wave: waveNum
      };
    }

    function getNextWave(waveNum, shownIds, poolOverride) {
      waveNum = waveNum || 2;
      if (waveNum > state.waveCount) state.waveCount = waveNum;
      var pool = Array.isArray(poolOverride) ? poolOverride : poolDefault;
      var seen = {};
      if (Array.isArray(shownIds)) {
        for (var i = 0; i < shownIds.length; i++) seen[String(shownIds[i])] = true;
      }
      var candidates = pool.filter(function (item, idx) {
        var id = item.id != null ? String(item.id) : ("item_" + idx);
        if (seen[id]) return false;
        if (isControl && item.adaptiveOnly) return false;
        if (!isControl && item.controlOnly) return false;
        return true;
      });

      var waveSize = opts.waveSize || 5;
      var ranked = rankItems(candidates, waveNum);
      var selected = ranked.ordered.slice(0, waveSize);
      return {
        items: selected,
        reasons: ranked.reasons,
        topSignals: ranked.topSignals,
        wave: waveNum
      };
    }

    function getDynamicCue(context) {
      context = context || {};
      if (isControl) {
        return { active: false, cues: [], emphasisId: null, banner: "" };
      }
      var cues = [];
      var banner = "";
      var emphasisId = null;
      var sigs = topSignals();
      var sigText = sigs.length ? sigs.slice(0, 2).join(", ") : "";

      if (state.priceSensitivity >= 0.56) {
        cues.push("price_comparison_focus");
        banner = "Comparing carefully" + (sigText ? " (" + sigText + ")" : "") +
          ": check every line item before confirming.";
      } else if (state.urgencySusceptibility >= 0.56) {
        cues.push("urgency_responsive");
        banner = "Adjusted for your recent pace" + (sigText ? " (" + sigText + ")" : "") +
          ": featured selection highlighted below.";
      } else if (state.optionSwitches > 0 || state.scrollReversals > 0 ||
                 state.hesitation.hoverMs >= 800 || state.hesitation.idleGaps > 0) {
        cues.push("multi_option_explorer");
        banner = "Updated from your browsing signals" + (sigText ? " (" + sigText + ")" : "") +
          ": options ordered for quick review.";
      }

      if (cues.length > 0 && Array.isArray(context.items) && context.items.length > 1) {
        emphasisId = context.featuredId ||
          context.items[Math.min(1, context.items.length - 1)].id || null;
        if (emphasisId) addReranked(emphasisId);
      }

      return {
        active: cues.length > 0,
        cues: cues,
        emphasisId: emphasisId,
        banner: banner
      };
    }

    function explain(itemId) {
      if (isControl) return "";
      var key = itemId != null ? String(itemId) : "";
      if (key && state.reasonsById[key]) return state.reasonsById[key];
      var sigs = topSignals();
      if (!sigs.length) return "Baseline order with no behavioural shifts recorded yet.";
      return "Why you are seeing this: shaped by " + sigs.join(", ") + ".";
    }

    function summary() {
      var vec = getVector();
      return {
        engineVersion: ENGINE_VERSION,
        conditionMode: conditionMode,
        waveCount: state.waveCount,
        rerankedIds: isControl ? [] : state.rerankedIds.slice(),
        topSignals: topSignals(),
        vector: vec,
        shadowScore: getShadowScore(),
        scoreSummary: {
          likes: state.likes.length,
          saves: state.saves.length,
          scrollReversals: state.scrollReversals,
          optionSwitches: state.optionSwitches,
          priceSensitivity: vec.priceSensitivity,
          urgencySusceptibility: vec.urgencySusceptibility,
          urgencyAffinity: vec.urgencySusceptibility,
          hesitationLoad: vec.hesitationLoad,
          fatigueProxy: vec.fatigueProxy,
          explorationDepth: vec.explorationDepth,
          dwellItems: Object.keys(state.dwell).length,
          hesitationHoverMs: Math.round(state.hesitation.hoverMs)
        }
      };
    }

    return {
      recordSignal: recordSignal,
      rankItems: rankItems,
      getNextWave: getNextWave,
      getDynamicCue: getDynamicCue,
      getStorefrontCues: getDynamicCue,
      getVector: getVector,
      getShadowScore: getShadowScore,
      explain: explain,
      summary: summary
    };
  }

  return { create: create };
})();
