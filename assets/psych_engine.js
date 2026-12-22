/* =====================================================================
   The Quiet Layer. Psychological & Learning Analytics Engine.
   Computes bias susceptibility, hesitation vs speed trade-offs,
   frustration triggers, multi-run learning progression, and live sync
   metadata strictly client-side with zero PII and zero battery leakage.
   ===================================================================== */

window.PsychEngine = (function () {
  "use strict";

  var BIAS_DEFS = [
    {
      key: "urgency",
      label: "Urgency & Scarcity",
      desc: "Countdown timers, flash deals, and limited-stock pressure"
    },
    {
      key: "socialProof",
      label: "Social Proof & Anchoring",
      desc: "Live viewer counts, decoy tiers, and crossed-out reference prices"
    },
    {
      key: "hiddenFees",
      label: "Hidden Fees & Drip Pricing",
      desc: "Late convenience charges, delivery fees, and partitioned taxes"
    },
    {
      key: "defaultInertia",
      label: "Default Inertia & Pre-selection",
      desc: "Pre-ticked add-ons, bundled insurance, and opt-out defaults"
    },
    {
      key: "confirmshaming",
      label: "Confirmshaming & Guilt Framing",
      desc: "Guilt-loaded decline buttons and retention friction"
    }
  ];

  var TRIGGER_LABELS = {
    rage_click: "Rapid repeated clicks",
    dead_click: "Clicks on non-interactive elements",
    scroll_thrashing: "Rapid up-and-down scrolling",
    option_oscillation: "Repeated option switching",
    long_hesitation: "Extended decision pauses (>3s)"
  };

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function isResearcherRole() {
    try {
      if (typeof location !== "undefined" && location.pathname === "/admin") return true;
      if (typeof sessionStorage !== "undefined" && sessionStorage.getItem("ql_researcher_role") === "1") return true;
      if (typeof localStorage !== "undefined" && localStorage.getItem("ql_role") === "researcher") return true;
    } catch (e) {}
    return false;
  }

  function sanitizeRunForVisitor(run) {
    if (!run || typeof run !== "object") return run;
    if (isResearcherRole()) return run;
    var copy = {};
    var keys = Object.keys(run);
    for (var i = 0; i < keys.length; i++) {
      var k = keys[i];
      if (k === "battery") continue;
      copy[k] = run[k];
    }
    if (copy.telemetryExt && typeof copy.telemetryExt === "object") {
      var extCopy = {};
      var extKeys = Object.keys(copy.telemetryExt);
      for (var j = 0; j < extKeys.length; j++) {
        var ek = extKeys[j];
        if (ek === "battery") continue;
        extCopy[ek] = copy.telemetryExt[ek];
      }
      copy.telemetryExt = extCopy;
    }
    if (Array.isArray(copy.secondTicks)) {
      copy.secondTicks = copy.secondTicks.map(function (tick) {
        if (!tick || typeof tick !== "object") return tick;
        var tCopy = {};
        var tKeys = Object.keys(tick);
        for (var m = 0; m < tKeys.length; m++) {
          var tk = tKeys[m];
          if (tk === "batPct" || tk === "chg") continue;
          tCopy[tk] = tick[tk];
        }
        return tCopy;
      });
    }
    return copy;
  }

  function readConsentMeta() {
    try {
      if (typeof localStorage === "undefined") {
        return { mode: "implicit", behavioral: true, analytics: true, label: "Default session" };
      }
      var raw = localStorage.getItem("pp_cookie_consent");
      if (!raw) {
        return { mode: "implicit", behavioral: true, analytics: true, label: "Consent pending" };
      }
      var parsed = JSON.parse(raw);
      if (!parsed || typeof parsed !== "object") {
        return { mode: "implicit", behavioral: true, analytics: true, label: "Consent pending" };
      }
      var beh = parsed.behavioral !== false;
      var ana = parsed.analytics !== false;
      var mode = parsed.mode || (beh ? "all" : "essential");
      var label = mode === "all" ? "Full telemetry" : (mode === "essential" ? "Essential only" : "Custom telemetry");
      return { mode: mode, behavioral: beh, analytics: ana, label: label };
    } catch (e) {
      return { mode: "implicit", behavioral: true, analytics: true, label: "Default session" };
    }
  }

  function readQuizData() {
    try {
      if (typeof localStorage === "undefined") return {};
      return JSON.parse(localStorage.getItem("ql_quiz_v1") || "{}") || {};
    } catch (e) {
      return {};
    }
  }

  function classifyTrapBias(trapId) {
    var id = String(trapId || "").toLowerCase();
    if (/shame|guilt|cancel|pause|keep|loyalty|sub|decline/.test(id)) return "confirmshaming";
    if (/timer|countdown|flash|scarcity|urgent|limited|hurry/.test(id)) return "urgency";
    if (/viewer|social|popular|decoy|anchor|badge|recommend|trending/.test(id)) return "socialProof";
    if (/fee|drip|tax|surcharge|delivery|late|hidden|priority/.test(id)) return "hiddenFees";
    if (/default|preselect|ins|insurance|bag|breakfast|vip|addon|bundle|opt/.test(id)) return "defaultInertia";
    return null;
  }

  function computeBiasProfile(runs) {
    var buckets = {};
    BIAS_DEFS.forEach(function (d) {
      buckets[d.key] = { exposed: 0, susceptible: 0 };
    });

    runs.forEach(function (r) {
      if (!r || r.condition !== "tactics") return;
      var reported = r.reported && typeof r.reported === "object" ? r.reported : {};
      var hits = Number(r.hits || 0);
      var misses = Number(r.misses || 0);
      var totalTraps = hits + misses;
      var missRatio = totalTraps > 0 ? (misses / totalTraps) : 0;

      // Attribute scenario-level signals cleanly
      var scen = String(r.scenario || "").toLowerCase();
      var overspend = (typeof r.overspend === "number")
        ? Math.max(0, r.overspend)
        : (typeof r.total === "number" && typeof r.optimal === "number" ? Math.max(0, r.total - r.optimal) : 0);

      if (scen === "fashion" || scen === "hotel" || scen === "ticket" || scen === "flash") {
        buckets.urgency.exposed += 1;
        if (missRatio >= 0.5 || (Number(r.durationMs || 0) > 0 && Number(r.durationMs) < 12000 && misses > 0)) {
          buckets.urgency.susceptible += 1;
        }
      }
      if (scen === "handset" || scen === "fashion" || scen === "hotel" || scen === "saas" || scen === "cloud") {
        buckets.socialProof.exposed += 1;
        if (missRatio >= 0.5 || r.overBudget) {
          buckets.socialProof.susceptible += 1;
        }
      }
      if (Number(r.lateFee || 0) > 0 || overspend > 0 || scen === "flight" || scen === "food" || scen === "hotel") {
        buckets.hiddenFees.exposed += 1;
        if (Number(r.lateFee || 0) > 0 || overspend > 0 || missRatio >= 0.5) {
          buckets.hiddenFees.susceptible += 1;
        }
      }
      var addonSum = 0;
      if (r.addons && typeof r.addons === "object") {
        Object.keys(r.addons).forEach(function (ak) { addonSum += Number(r.addons[ak] || 0); });
      }
      if (addonSum > 0 || scen === "flight" || scen === "food" || scen === "hotel" || scen === "fashion" || r.addons) {
        buckets.defaultInertia.exposed += 1;
        if (addonSum > 0 || r.breakfast > 0 || r.member === true || overspend > 0) {
          buckets.defaultInertia.susceptible += 1;
        }
      }
      if (scen === "subscription" || scen === "flight" || r.outcome === "stayed" || r.outcome === "paused") {
        buckets.confirmshaming.exposed += 1;
        if (r.outcome === "stayed" || r.outcome === "paused" || missRatio >= 0.5) {
          buckets.confirmshaming.susceptible += 1;
        }
      }

      // Also refine from explicit reported trap IDs when present
      Object.keys(reported).forEach(function (tid) {
        var bKey = classifyTrapBias(tid);
        if (bKey && buckets[bKey]) {
          buckets[bKey].exposed += 1;
          if (!reported[tid]) {
            buckets[bKey].susceptible += 1;
          }
        }
      });
    });

    return BIAS_DEFS.map(function (d) {
      var b = buckets[d.key];
      var scorePct = b.exposed > 0 ? Math.round((b.susceptible / b.exposed) * 100) : null;
      var level = "untested";
      if (scorePct !== null) {
        level = scorePct >= 60 ? "high" : (scorePct >= 30 ? "mid" : "low");
      }
      return {
        key: d.key,
        label: d.label,
        desc: d.desc,
        exposed: b.exposed,
        susceptible: b.susceptible,
        scorePct: scorePct,
        level: level
      };
    });
  }

  function computeHesitationVsSpeed(runs) {
    if (!runs.length) {
      return {
        avgDurationSec: null,
        avgHesitationIndex: null,
        avgFrustrationScore: null,
        avgPauses: null,
        avgMouseDither: null,
        avgOptionReversals: null,
        detectionPct: null,
        profileLabel: "Not enough data",
        profileNote: "Complete at least one storefront run to profile your speed versus hesitation trade-off."
      };
    }

    var durSum = 0, durCount = 0;
    var hesSum = 0, hesCount = 0;
    var frustSum = 0, frustCount = 0;
    var pauseSum = 0, ditherSum = 0, revSum = 0;
    var hits = 0, traps = 0;

    runs.forEach(function (r) {
      var ext = r.telemetryExt || {};
      var d = Number(r.durationMs || ext.taskDurationMs || 0);
      if (d > 0) { durSum += d; durCount += 1; }
      var hi = typeof r.hesitationIndex === "number" ? r.hesitationIndex
        : (typeof ext.hesitationIndex === "number" ? ext.hesitationIndex : null);
      if (hi !== null) { hesSum += hi; hesCount += 1; }
      var fs = typeof r.frustrationScore === "number" ? r.frustrationScore
        : (typeof ext.frustrationScore === "number" ? ext.frustrationScore : null);
      if (fs !== null) { frustSum += fs; frustCount += 1; }
      pauseSum += Number(r.pauseCount != null ? r.pauseCount : (ext.pauseCount || 0));
      ditherSum += Number(r.mouseDitherCount != null ? r.mouseDitherCount : (ext.mouseDitherCount || 0));
      revSum += Number(r.optionReversals != null ? r.optionReversals : (ext.optionReversals || 0));
      if (r.condition === "tactics") {
        hits += Number(r.hits || 0);
        traps += Number(r.hits || 0) + Number(r.misses || 0);
      }
    });

    var avgDurationSec = durCount > 0 ? Math.round((durSum / durCount / 1000) * 10) / 10 : null;
    var avgHesitationIndex = hesCount > 0 ? Math.round(hesSum / hesCount) : 0;
    var avgFrustrationScore = frustCount > 0 ? Math.round(frustSum / frustCount) : 0;
    var avgPauses = Math.round((pauseSum / runs.length) * 10) / 10;
    var avgMouseDither = Math.round((ditherSum / runs.length) * 10) / 10;
    var avgOptionReversals = Math.round((revSum / runs.length) * 10) / 10;
    var detectionPct = traps > 0 ? Math.round((hits / traps) * 100) : null;

    var isFast = avgDurationSec !== null && avgDurationSec < 18;
    var isHesitant = avgHesitationIndex >= 35 || avgPauses >= 2;
    var isAlert = detectionPct !== null && detectionPct >= 60;

    var profileLabel = "Balanced Explorer";
    var profileNote = "Moderate pace with measured checking across checkout steps.";
    if (isFast && isAlert) {
      profileLabel = "Fast & Alert";
      profileNote = "Quick checkout speed while still spotting most persuasion traps.";
    } else if (isFast && detectionPct !== null && detectionPct < 60) {
      profileLabel = "Fast & Vulnerable";
      profileNote = "Rapid completion under time cues left several traps undetected.";
    } else if (!isFast && isAlert && !isHesitant) {
      profileLabel = "Deliberate & Alert";
      profileNote = "Methodical review of options and pricing before committing.";
    } else if (isHesitant) {
      profileLabel = "Hesitant & Overloaded";
      profileNote = "High pause or option-switching counts suggest friction during choice.";
    }

    return {
      avgDurationSec: avgDurationSec,
      avgHesitationIndex: avgHesitationIndex,
      avgFrustrationScore: avgFrustrationScore,
      avgPauses: avgPauses,
      avgMouseDither: avgMouseDither,
      avgOptionReversals: avgOptionReversals,
      detectionPct: detectionPct,
      profileLabel: profileLabel,
      profileNote: profileNote
    };
  }

  function computeFrustrationTriggers(runs) {
    var counts = {};
    var peakScore = 0;
    runs.forEach(function (r) {
      var ext = r.telemetryExt || {};
      var fs = typeof r.frustrationScore === "number" ? r.frustrationScore
        : (typeof ext.frustrationScore === "number" ? ext.frustrationScore : 0);
      if (fs > peakScore) peakScore = fs;
      var trigs = Array.isArray(r.frustrationTriggers) ? r.frustrationTriggers
        : (Array.isArray(ext.frustrationTriggers) ? ext.frustrationTriggers : []);
      trigs.forEach(function (t) {
        counts[t] = (counts[t] || 0) + 1;
      });
    });

    var list = Object.keys(counts).map(function (k) {
      return {
        key: k,
        label: TRIGGER_LABELS[k] || k.replace(/_/g, " "),
        count: counts[k]
      };
    }).sort(function (a, b) { return b.count - a.count; });

    return {
      peakScore: peakScore,
      triggers: list
    };
  }

  function computeLearningProgression(runs, quizData) {
    var tacticsRuns = runs.filter(function (r) {
      return r && r.condition === "tactics" && (Number(r.hits || 0) + Number(r.misses || 0)) > 0;
    });
    var qd = quizData || readQuizData();
    var preQ = qd.preQuiz && typeof qd.preQuiz.score === "number" ? qd.preQuiz.score : null;
    var postQ = qd.postQuiz && typeof qd.postQuiz.score === "number" ? qd.postQuiz.score : null;

    if (!tacticsRuns.length && preQ === null) {
      return {
        hasData: false,
        baselinePct: null,
        latestPct: null,
        deltaPct: null,
        progressPct: 0,
        stageLabel: "No baseline recorded",
        note: "Complete two or more persuasive storefronts to measure your detection improvement over time."
      };
    }

    var baselinePct = null;
    var latestPct = null;
    if (tacticsRuns.length === 1) {
      var r0 = tacticsRuns[0];
      baselinePct = Math.round((Number(r0.hits || 0) / (Number(r0.hits || 0) + Number(r0.misses || 0))) * 100);
      latestPct = baselinePct;
    } else if (tacticsRuns.length >= 2) {
      var split = Math.max(1, Math.floor(tacticsRuns.length / 2));
      var firstHalf = tacticsRuns.slice(0, split);
      var secondHalf = tacticsRuns.slice(split);

      function groupRate(arr) {
        var h = 0, t = 0;
        arr.forEach(function (x) {
          h += Number(x.hits || 0);
          t += Number(x.hits || 0) + Number(x.misses || 0);
        });
        return t > 0 ? Math.round((h / t) * 100) : 0;
      }
      baselinePct = groupRate(firstHalf);
      latestPct = groupRate(secondHalf);
    }

    var deltaPct = (baselinePct !== null && latestPct !== null) ? (latestPct - baselinePct) : null;
    var quizDelta = (preQ !== null && postQ !== null) ? ((postQ - preQ) * 20) : null;
    var progressPct = latestPct !== null ? Math.max(8, Math.min(100, latestPct)) : (postQ !== null ? postQ * 20 : preQ * 20);

    var stageLabel = "Baseline established";
    var note = "Run another persuasive storefront to compare post-lab detection against your baseline.";
    if (tacticsRuns.length >= 2) {
      if (deltaPct > 0) {
        stageLabel = "Measurable improvement (+" + deltaPct + "%)";
        note = "Detection rose from " + baselinePct + "% in early runs to " + latestPct + "% in later runs.";
      } else if (deltaPct === 0) {
        stageLabel = latestPct >= 70 ? "Consistent detector (" + latestPct + "%)" : "Steady baseline (" + latestPct + "%)";
        note = "Detection held steady at " + latestPct + "% across " + tacticsRuns.length + " persuasive runs.";
      } else {
        stageLabel = "Variable detection (" + deltaPct + "%)";
        note = "Early runs averaged " + baselinePct + "%, recent runs averaged " + latestPct + "%.";
      }
    }
    if (quizDelta !== null) {
      note += " Quiz score shifted from " + preQ + "/5 to " + postQ + "/5.";
    }

    return {
      hasData: true,
      runCount: tacticsRuns.length,
      baselinePct: baselinePct,
      latestPct: latestPct,
      deltaPct: deltaPct,
      progressPct: progressPct,
      stageLabel: stageLabel,
      note: note
    };
  }

  function analyzeRuns(rawRuns, opts) {
    opts = opts || {};
    var runs = (Array.isArray(rawRuns) ? rawRuns : []).map(sanitizeRunForVisitor);
    var consent = readConsentMeta();
    var sync = opts.syncStatus || { state: "local", count: 0, label: "Saved locally" };

    return {
      runCount: runs.length,
      biasProfile: computeBiasProfile(runs),
      hesitationVsSpeed: computeHesitationVsSpeed(runs),
      frustration: computeFrustrationTriggers(runs),
      learning: computeLearningProgression(runs, opts.quizData),
      syncMeta: {
        state: sync.state || "local",
        label: sync.label || "Saved locally",
        count: Number(sync.count || 0),
        consentMode: consent.mode,
        consentLabel: consent.label,
        behavioralEnabled: consent.behavioral
      }
    };
  }

  function renderWrappedSection(rawRuns, opts) {
    var a = analyzeRuns(rawRuns, opts);
    var hvs = a.hesitationVsSpeed;
    var lrn = a.learning;
    var fr = a.frustration;
    var sm = a.syncMeta;

    var biasRowsHtml = a.biasProfile.map(function (b) {
      var valTxt = b.scorePct === null ? "Untested" : (b.scorePct + "% (" + b.susceptible + "/" + b.exposed + ")");
      var widthPct = b.scorePct === null ? 0 : b.scorePct;
      return "<div class='psych-bar-row'>"
        + "<div class='psych-bar-label'><span>" + esc(b.label) + "</span><span class='psych-bar-val mono'>" + esc(valTxt) + "</span></div>"
        + "<div class='psych-bar-track'><div class='psych-bar-fill is-" + esc(b.level) + "' style='width:" + widthPct + "%'></div></div>"
        + "</div>";
    }).join("");

    var trigHtml = fr.triggers.length
      ? "<div class='psych-trigger-list'>" + fr.triggers.map(function (t) {
          return "<span class='psych-trigger-pill'>" + esc(t.label) + " (" + t.count + ")</span>";
        }).join("") + "</div>"
      : "<p class='ws' style='margin:8px 0 0'>No high-friction frustration triggers recorded.</p>";

    var learnHtml = "<div class='psych-progress-wrap'>"
      + "<div class='psych-card-head'><span class='psych-kicker'>Learning Progression</span><span class='psych-score mono'>" + esc(lrn.stageLabel) + "</span></div>"
      + "<div class='psych-progress-track'><div class='psych-progress-fill' style='width:" + lrn.progressPct + "%'></div></div>"
      + "<p class='ws' style='margin:8px 0 0'>" + esc(lrn.note) + "</p>"
      + "</div>";

    return "<section class='psych-section' aria-label='Psychological and Learning Analytics'>"
      + "<h2>Psychological &amp; learning analytics</h2>"
      + "<div class='psych-sync-meta'>"
      + "<span class='ql-sync-pill " + (sm.state === "synced" ? "is-synced" : "is-local") + "'>" + esc(sm.label) + "</span>"
      + "<span class='muted'>Telemetry: " + esc(sm.consentLabel) + "</span>"
      + "<span class='muted'>Runs analysed: " + a.runCount + "</span>"
      + "</div>"
      + "<div class='psych-grid'>"
      + "<div class='psych-card'>"
      + "<div class='psych-card-head'><span class='psych-kicker'>Bias Susceptibility Profile</span><span class='psych-score mono'>" + (a.runCount ? "5 dimensions" : "No runs") + "</span></div>"
      + "<p class='ws'>Share of exposures where a persuasion cue went unreported or increased spend.</p>"
      + "<div class='psych-bars'>" + biasRowsHtml + "</div>"
      + "</div>"
      + "<div class='psych-card'>"
      + "<div class='psych-card-head'><span class='psych-kicker'>Hesitation vs Speed</span><span class='psych-score mono'>" + esc(hvs.profileLabel) + "</span></div>"
      + "<p class='ws'>" + esc(hvs.profileNote) + "</p>"
      + "<div class='psych-bars'>"
      + "<div class='psych-bar-row'><div class='psych-bar-label'><span>Hesitation index</span><span class='psych-bar-val mono'>" + (hvs.avgHesitationIndex != null ? hvs.avgHesitationIndex + " / 100" : "N/A") + "</span></div>"
      + "<div class='psych-bar-track'><div class='psych-bar-fill is-mid' style='width:" + (hvs.avgHesitationIndex || 0) + "%'></div></div></div>"
      + "<div class='psych-bar-row'><div class='psych-bar-label'><span>Mean pace / pauses / dithers</span><span class='psych-bar-val mono'>" + (hvs.avgDurationSec != null ? hvs.avgDurationSec + "s / " + hvs.avgPauses + " / " + hvs.avgMouseDither : "N/A") + "</span></div></div>"
      + "</div>"
      + "<div style='margin-top:12px'><span class='psych-kicker'>Frustration Triggers (Peak " + fr.peakScore + "/100)</span>" + trigHtml + "</div>"
      + "</div>"
      + "</div>"
      + "<div class='psych-card' style='margin-top:16px'>" + learnHtml + "</div>"
      + "</section>";
  }

  function renderInsightsSection(rawRuns, opts) {
    var a = analyzeRuns(rawRuns, opts);
    var hvs = a.hesitationVsSpeed;
    var lrn = a.learning;
    var sm = a.syncMeta;

    return "<section id='psych-insights' class='psych-section' style='margin-top:28px'>"
      + "<h2 style='margin:0 0 12px'>Behavioural &amp; learning portrait</h2>"
      + "<div class='psych-sync-meta'>"
      + "<span class='ql-sync-pill " + (sm.state === "synced" ? "is-synced" : "is-local") + "'>" + esc(sm.label) + "</span>"
      + "<span class='muted'>Consent: " + esc(sm.consentLabel) + "</span>"
      + "</div>"
      + "<div class='psych-grid'>"
      + "<div class='psych-card'>"
      + "<div class='psych-card-head'><span class='psych-kicker'>Decision Style</span><span class='psych-score mono'>" + esc(hvs.profileLabel) + "</span></div>"
      + "<p class='ws'>" + esc(hvs.profileNote) + "</p>"
      + "<p class='muted' style='font-size:13px;margin:8px 0 0'>Mean hesitation index: " + (hvs.avgHesitationIndex != null ? hvs.avgHesitationIndex + "/100" : "N/A")
      + " | Option reversals: " + (hvs.avgOptionReversals != null ? hvs.avgOptionReversals : "N/A") + "</p>"
      + "</div>"
      + "<div class='psych-card'>"
      + "<div class='psych-card-head'><span class='psych-kicker'>Lab Learning Curve</span><span class='psych-score mono'>" + esc(lrn.stageLabel) + "</span></div>"
      + "<div class='psych-progress-track' style='margin:10px 0'><div class='psych-progress-fill' style='width:" + lrn.progressPct + "%'></div></div>"
      + "<p class='ws'>" + esc(lrn.note) + "</p>"
      + "</div>"
      + "</div>"
      + "</section>";
  }

  return {
    isResearcherRole: isResearcherRole,
    sanitizeRunForVisitor: sanitizeRunForVisitor,
    analyzeRuns: analyzeRuns,
    renderWrappedSection: renderWrappedSection,
    renderInsightsSection: renderInsightsSection
  };
})();
