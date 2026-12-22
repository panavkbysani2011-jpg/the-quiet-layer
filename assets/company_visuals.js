/* =====================================================================
   The Quiet Layer. Company Audit Visual Stack (Item 2).
   Vanilla ES5, no build step. Exposes window.CompanyVisuals.
   Renders layer breakdown bars, evidence grade summary, and finding
   chronology for /companies/:id from live catalogue JSON.
   Zero em-dashes, zero en-dashes, zero inline layout slop.
   ===================================================================== */

(function () {
  "use strict";

  var DEFAULT_LAYERS = {
    brand: "Brand and identity",
    language: "Language and framing",
    pricing: "Pricing",
    structure: "Structure",
    interface: "Interface",
    story: "Story and ritual"
  };

  var LAYER_ORDER = [
    "brand",
    "story",
    "pricing",
    "structure",
    "language",
    "interface"
  ];

  var GRADE_ORDER = [
    "court",
    "regulator",
    "documented",
    "audit",
    "observed",
    "alleged"
  ];

  var GRADE_META = {
    court: { label: "Court established", tone: "hot", rank: 1 },
    regulator: { label: "Regulator finding", tone: "amber", rank: 2 },
    documented: { label: "Documented archive", tone: "cool", rank: 3 },
    audit: { label: "Published audit", tone: "cool", rank: 4 },
    observed: { label: "Direct observation", tone: "muted", rank: 5 },
    alleged: { label: "Alleged, unadjudicated", tone: "muted", rank: 6 }
  };

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function pct(count, total) {
    if (!total || total <= 0) return 0;
    return Math.round((count / total) * 100);
  }

  function resolveLayers(layers) {
    if (layers && typeof layers === "object") return layers;
    return DEFAULT_LAYERS;
  }

  function extractYear(finding, tactic) {
    if (tactic && typeof tactic.year === "number" && tactic.year > 1700 && tactic.year < 2100) {
      return tactic.year;
    }
    var src = (finding && finding.source ? String(finding.source) : "") + " " +
      (finding && finding.evidence ? String(finding.evidence) : "");
    var m = src.match(/\b(1[89]\d{2}|20\d{2})\b/);
    return m ? parseInt(m[1], 10) : null;
  }

  function renderStack(company, tacticMap, layers) {
    if (!company || !Array.isArray(company.findings) || company.findings.length === 0) {
      return "";
    }
    var tmap = tacticMap && typeof tacticMap === "object" ? tacticMap : {};
    var layerNames = resolveLayers(layers);
    var findings = company.findings;
    var total = findings.length;

    var layerCounts = {};
    var layerKeys = Object.keys(layerNames);
    for (var i = 0; i < layerKeys.length; i++) {
      layerCounts[layerKeys[i]] = 0;
    }
    for (var j = 0; j < LAYER_ORDER.length; j++) {
      if (typeof layerCounts[LAYER_ORDER[j]] !== "number") {
        layerCounts[LAYER_ORDER[j]] = 0;
      }
    }

    var gradeCounts = {};
    for (var g = 0; g < GRADE_ORDER.length; g++) {
      gradeCounts[GRADE_ORDER[g]] = 0;
    }

    for (var k = 0; k < findings.length; k++) {
      var f = findings[k] || {};
      var t = tmap[f.tactic];
      var lKey = (t && t.layer) ? t.layer : "unknown";
      if (typeof layerCounts[lKey] === "number") {
        layerCounts[lKey] += 1;
      } else if (lKey !== "unknown") {
        layerCounts[lKey] = 1;
      }
      var gr = f.grade ? String(f.grade).toLowerCase() : "observed";
      if (typeof gradeCounts[gr] === "number") {
        gradeCounts[gr] += 1;
      } else {
        gradeCounts[gr] = 1;
      }
    }

    var orderedLayerKeys = Object.keys(layerCounts).sort(function (a, b) {
      var diff = layerCounts[b] - layerCounts[a];
      if (diff !== 0) return diff;
      var ia = LAYER_ORDER.indexOf(a);
      var ib = LAYER_ORDER.indexOf(b);
      if (ia === -1) ia = 99;
      if (ib === -1) ib = 99;
      return ia - ib;
    });

    var activeLayers = 0;
    var maxLayerCount = 0;
    for (var m = 0; m < orderedLayerKeys.length; m++) {
      var cVal = layerCounts[orderedLayerKeys[m]];
      if (cVal > 0) activeLayers += 1;
      if (cVal > maxLayerCount) maxLayerCount = cVal;
    }

    var layerRowsHtml = orderedLayerKeys.map(function (key) {
      var count = layerCounts[key];
      var share = pct(count, total);
      var width = count > 0 ? Math.max(4, share) : 0;
      var label = layerNames[key] || DEFAULT_LAYERS[key] || key;
      var emptyCls = count === 0 ? " is-empty" : "";
      var fillCls = count === 0 ? " is-empty" : " is-accent";
      return "<div class='co-bar-row" + emptyCls + "'>"
        + "<div class='co-bar-head'>"
        + "<span class='co-bar-label'>" + esc(label) + "</span>"
        + "<span class='co-bar-count'>" + count + " (" + share + "%)</span>"
        + "</div>"
        + "<div class='co-bar-track' aria-hidden='true'>"
        + "<div class='co-bar-fill" + fillCls + "' style='width:" + width + "%'></div>"
        + "</div>"
        + "</div>";
    }).join("");

    var gradeKeys = GRADE_ORDER.slice();
    var extraGrades = Object.keys(gradeCounts);
    for (var eg = 0; eg < extraGrades.length; eg++) {
      if (gradeKeys.indexOf(extraGrades[eg]) === -1) {
        gradeKeys.push(extraGrades[eg]);
      }
    }

    var activeGrades = 0;
    for (var ag = 0; ag < gradeKeys.length; ag++) {
      if (gradeCounts[gradeKeys[ag]] > 0) activeGrades += 1;
    }

    var gradeRowsHtml = gradeKeys.map(function (gKey) {
      var count = gradeCounts[gKey] || 0;
      var share = pct(count, total);
      var width = count > 0 ? Math.max(4, share) : 0;
      var meta = GRADE_META[gKey] || { label: gKey, tone: "muted", rank: 9 };
      var emptyCls = count === 0 ? " is-empty" : "";
      var fillTone = count === 0 ? "is-empty" : ("is-" + meta.tone);
      return "<div class='co-grade-row" + emptyCls + "'>"
        + "<div class='co-bar-head'>"
        + "<span class='co-grade-name'>"
        + "<span class='co-grade-mark is-" + esc(meta.tone) + "' aria-hidden='true'></span>"
        + esc(meta.label)
        + "</span>"
        + "<span class='co-grade-count'>" + count + " (" + share + "%)</span>"
        + "</div>"
        + "<div class='co-bar-track' aria-hidden='true'>"
        + "<div class='co-bar-fill " + fillTone + "' style='width:" + width + "%'></div>"
        + "</div>"
        + "</div>";
    }).join("");

    var layerCard =
      "<article class='co-vis-card' aria-label='Tactic layer breakdown'>"
      + "<div class='co-vis-head'>"
      + "<h3 class='co-vis-title'>Tactic layer breakdown</h3>"
      + "<span class='co-vis-meta'>" + activeLayers + " of 6 active</span>"
      + "</div>"
      + "<div class='co-bar-list'>" + layerRowsHtml + "</div>"
      + "</article>";

    var gradeCard =
      "<article class='co-vis-card' aria-label='Evidence grade summary'>"
      + "<div class='co-vis-head'>"
      + "<h3 class='co-vis-title'>Evidence grade summary</h3>"
      + "<span class='co-vis-meta'>" + activeGrades + " grades cited</span>"
      + "</div>"
      + "<div class='co-bar-list'>" + gradeRowsHtml + "</div>"
      + "</article>";

    return "<section class='co-vis-grid' aria-label='Audit visual summary for " + esc(company.name || "company") + "'>"
      + layerCard
      + gradeCard
      + "</section>";
  }

  function renderTimeline(company, tacticMap) {
    if (!company || !Array.isArray(company.findings) || company.findings.length === 0) {
      return "";
    }
    var tmap = tacticMap && typeof tacticMap === "object" ? tacticMap : {};
    var items = company.findings.map(function (f, idx) {
      var finding = f || {};
      var t = tmap[finding.tactic];
      var gr = finding.grade ? String(finding.grade).toLowerCase() : "observed";
      var meta = GRADE_META[gr] || { label: gr, tone: "muted", rank: 9 };
      return {
        idx: idx,
        tacticId: finding.tactic || "",
        name: t && t.name ? t.name : (finding.tactic || "Finding"),
        layerLabel: (t && t.layer && DEFAULT_LAYERS[t.layer]) ? DEFAULT_LAYERS[t.layer] : "",
        grade: gr,
        gradeLabel: meta.label,
        tone: meta.tone,
        rank: meta.rank,
        year: extractYear(finding, t),
        source: finding.source ? String(finding.source) : ""
      };
    });

    items.sort(function (a, b) {
      if (a.year !== null && b.year !== null && a.year !== b.year) return a.year - b.year;
      if (a.year !== null && b.year === null) return -1;
      if (a.year === null && b.year !== null) return 1;
      if (a.rank !== b.rank) return a.rank - b.rank;
      return a.name.localeCompare(b.name);
    });

    var rowsHtml = items.map(function (item) {
      var yearText = item.year !== null ? String(item.year) : "Undated";
      return "<div class='co-timeline-row'>"
        + "<div class='co-timeline-rail'>"
        + "<span class='co-timeline-year'>" + esc(yearText) + "</span>"
        + "<span class='co-grade-name is-" + esc(item.tone) + "'>" + esc(item.gradeLabel) + "</span>"
        + "</div>"
        + "<div class='co-timeline-body'>"
        + "<div class='co-timeline-head'>"
        + "<a class='co-timeline-link' href='/catalog/" + esc(item.tacticId) + "'>" + esc(item.name) + "</a>"
        + (item.layerLabel ? "<span class='co-timeline-layer'>" + esc(item.layerLabel) + "</span>" : "")
        + "</div>"
        + (item.source ? "<div class='co-timeline-source'>" + esc(item.source) + "</div>" : "")
        + "</div>"
        + "</div>";
    }).join("");

    return "<section class='co-vis-card co-timeline-card' aria-label='Finding chronology for " + esc(company.name || "company") + "'>"
      + "<div class='co-vis-head'>"
      + "<h3 class='co-vis-title'>Finding chronology</h3>"
      + "<span class='co-vis-meta'>" + items.length + " ordered entries</span>"
      + "</div>"
      + "<div class='co-timeline-list'>" + rowsHtml + "</div>"
      + "</section>";
  }

  window.CompanyVisuals = {
    renderStack: renderStack,
    renderTimeline: renderTimeline,
    GRADE_ORDER: GRADE_ORDER,
    GRADE_META: GRADE_META
  };
})();
