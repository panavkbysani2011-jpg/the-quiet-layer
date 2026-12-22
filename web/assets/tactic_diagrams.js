/* assets/tactic_diagrams.js
 * Bespoke Per-Tactic Diagram Engine for The Quiet Layer.
 * Exposes window.TacticDiagrams.render(t, ctx) -> HTML string (.wireframe-box + SVG 560x190).
 * Uses semantic CSS custom properties only, zero em/en dashes, >= 11px SVG labels.
 */
(function () {
  "use strict";

  var W = 560;
  var H = 190;

  function cleanText(val) {
    if (val == null) return "";
    return String(val)
      .replace(/\u2014/g, ", ")
      .replace(/\u2013/g, "-")
      .replace(/\s+/g, " ")
      .trim();
  }

  function esc(val) {
    return cleanText(val)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function clipWords(str, maxLen) {
    var s = cleanText(str);
    if (!s) return "";
    if (s.length <= maxLen) return s;
    var cut = s.slice(0, Math.max(1, maxLen - 3));
    var lastSpace = cut.lastIndexOf(" ");
    if (lastSpace > Math.floor(maxLen * 0.45)) {
      cut = cut.slice(0, lastSpace);
    }
    cut = cut.replace(/[,;:.!\-]+$/, "").trim();
    return cut + "...";
  }

  function firstClause(str, maxLen) {
    var s = cleanText(str);
    if (!s) return "";
    var parts = s.split(/(?<=[.?!])\s+/);
    var first = parts[0] || s;
    return clipWords(first, maxLen);
  }

  function secondSentence(str, maxLen) {
    var s = cleanText(str);
    if (!s) return "";
    var parts = s.split(/(?<=[.?!])\s+/);
    if (parts.length > 1 && parts[1]) {
      return clipWords(parts[1], maxLen);
    }
    var sub = s.split(/[,;:]\s+/);
    if (sub.length > 1 && sub[1]) {
      return clipWords(sub[1], maxLen);
    }
    return clipWords(s, maxLen);
  }

  function exampleHint(t, maxLen) {
    var ind = cleanText(t.example_india || "");
    var glb = cleanText(t.example_global || "");
    if (ind) return clipWords(ind.split(/(?<=[.?!])\s+/)[0], maxLen);
    if (glb) return clipWords(glb.split(/(?<=[.?!])\s+/)[0], maxLen);
    return clipWords(t.mechanism || t.how || t.name, maxLen);
  }

  function extractShortLabel(str, maxLen) {
    var s = cleanText(str);
    if (!s) return "";
    s = s.replace(/\([^)]*\)/g, " ").replace(/\s+/g, " ").trim();
    var p = s.split(/[.?!,;]/)[0].trim();
    return clipWords(p || s, maxLen);
  }

  // Split text cleanly across up to 2 lines without overflowing node width.
  function wrapTwo(str, maxChars) {
    var s = cleanText(str);
    if (s.length <= maxChars) return [s, ""];
    var cut = s.slice(0, maxChars + 1);
    var sp = cut.lastIndexOf(" ");
    if (sp < Math.floor(maxChars * 0.45)) sp = maxChars;
    var l1 = s.slice(0, sp).replace(/[,;:\-]+$/, "").trim();
    var rest = s.slice(sp).trim();
    var l2 = clipWords(rest, maxChars);
    return [l1, l2];
  }

  // Primitive SVG helpers: left-aligned inside nodes, rx="3", >= 11px text.
  function rectNode(x, y, w, h, opts) {
    opts = opts || {};
    var stroke = opts.stroke || "var(--rule)";
    var fill = opts.fill || "var(--bg)";
    var sw = opts.sw || 1.2;
    var dash = opts.dash ? " stroke-dasharray='" + opts.dash + "'" : "";
    return "<rect x='" + x + "' y='" + y + "' width='" + w + "' height='" + h + "' rx='3' fill='" + fill + "' stroke='" + stroke + "' stroke-width='" + sw + "'" + dash + "/>";
  }

  function nodeBox(x, y, w, h, kicker, title, sub, opts) {
    opts = opts || {};
    var pad = 12;
    var maxK = Math.max(8, Math.floor((w - pad * 2) / 6.7));
    var maxT = Math.max(8, Math.floor((w - pad * 2) / 7.0));
    var maxS = Math.max(8, Math.floor((w - pad * 2) / 6.2));
    var kCol = opts.kickerColor || "var(--muted)";
    var tCol = opts.titleColor || "var(--head)";
    var sCol = opts.subColor || "var(--ink)";
    var out = rectNode(x, y, w, h, opts);
    if (opts.barColor) {
      out += "<rect x='" + x + "' y='" + y + "' width='3' height='" + h + "' rx='1' fill='" + opts.barColor + "'/>";
    }
    var ky = y + 20;
    out += "<text x='" + (x + pad) + "' y='" + ky + "' fill='" + kCol + "' font-size='11' font-family='var(--mono)' font-weight='600'>" + esc(clipWords(kicker, maxK)) + "</text>";
    var ty = y + (sub ? 40 : 44);
    out += "<text x='" + (x + pad) + "' y='" + ty + "' fill='" + tCol + "' font-size='12.5' font-family='var(--sans)' font-weight='600'>" + esc(clipWords(title, maxT)) + "</text>";
    if (sub) {
      out += "<text x='" + (x + pad) + "' y='" + (y + 58) + "' fill='" + sCol + "' font-size='11' font-family='var(--sans)'>" + esc(clipWords(sub, maxS)) + "</text>";
    }
    return out;
  }

  function arrowH(x1, y, x2, col, dashed) {
    var c = col || "var(--accent)";
    var dir = x2 >= x1 ? 1 : -1;
    var tipX = x2;
    var baseX = x2 - dir * 6;
    var dash = dashed ? " stroke-dasharray='4 3'" : "";
    return "<line x1='" + x1 + "' y1='" + y + "' x2='" + baseX + "' y2='" + y + "' stroke='" + c + "' stroke-width='1.6'" + dash + "/>"
      + "<polygon points='" + baseX + "," + (y - 3.5) + " " + tipX + "," + y + " " + baseX + "," + (y + 3.5) + "' fill='" + c + "'/>";
  }

  function arrowV(x, y1, y2, col, dashed) {
    var c = col || "var(--accent)";
    var dir = y2 >= y1 ? 1 : -1;
    var tipY = y2;
    var baseY = y2 - dir * 6;
    var dash = dashed ? " stroke-dasharray='4 3'" : "";
    return "<line x1='" + x + "' y1='" + y1 + "' x2='" + x + "' y2='" + baseY + "' stroke='" + c + "' stroke-width='1.6'" + dash + "/>"
      + "<polygon points='" + (x - 3.5) + "," + baseY + " " + x + "," + tipY + " " + (x + 3.5) + "," + baseY + "' fill='" + c + "'/>";
  }

  function pill(x, y, w, text, bg, stroke, color) {
    var maxC = Math.max(6, Math.floor((w - 14) / 6.3));
    return "<rect x='" + x + "' y='" + y + "' width='" + w + "' height='22' rx='3' fill='" + bg + "' stroke='" + stroke + "' stroke-width='1'/>"
      + "<text x='" + (x + 8) + "' y='" + (y + 15) + "' fill='" + color + "' font-size='11' font-family='var(--mono)'>" + esc(clipWords(text, maxC)) + "</text>";
  }

  function footerRail(text, y) {
    y = y || 174;
    return "<line x1='20' y1='" + (y - 16) + "' x2='540' y2='" + (y - 16) + "' stroke='var(--rule)' stroke-width='1'/>"
      + "<text x='20' y='" + y + "' fill='var(--muted)' font-size='11' font-family='var(--mono)'>" + esc(clipWords(text, 76)) + "</text>";
  }

  function metaStrip(t, ctx) {
    var yr = t.year ? String(t.year) : "Undated";
    var cited = (ctx && typeof ctx.citedCount === "number") ? ctx.citedCount : 0;
    var ancName = (ctx && ctx.ancestorName) ? cleanText(ctx.ancestorName) : (t.ancestor && t.ancestor !== "foundational" ? cleanText(t.ancestor).replace(/-/g, " ") : "Foundational");
    var children = (ctx && typeof ctx.childCount === "number") ? ctx.childCount : 0;
    var potency = (t.potency && t.potency.status) ? cleanText(t.potency.status) : "review";
    var lawIndia = (t.law && t.law.india && t.law.india.status) ? cleanText(t.law.india.status).toUpperCase() : "REVIEW";
    return {
      yr: yr,
      cited: cited,
      auditWord: cited === 1 ? "audit" : "audits",
      ancName: ancName,
      children: children,
      potency: potency,
      lawIndia: lawIndia,
      mechShort: extractShortLabel(t.mechanism || t.how || "", 34),
      mechLine: firstClause(t.mechanism || t.how || "", 68),
      howLine: firstClause(t.how || t.mechanism || "", 68),
      exShort: exampleHint(t, 44),
      exRail: exampleHint(t, 66)
    };
  }

  // Explicit mapping for all 143 tactics to the archetype that best captures its real mechanism.
  var ID_ARCH = {
    // Brand (17)
    "manufactured-tradition": "timeline-origin",
    "identity-transfer": "identity-link",
    "authority-borrowing": "trust-transfer",
    "idealised-imagery": "sensory-loop",
    "standard-asymmetry": "trust-transfer",
    "advertised-safeguard": "trust-transfer",
    "sensory-signature": "sensory-loop",
    "category-creation": "category-reframe",
    "allocation-as-status": "identity-link",
    "paid-testimony": "trust-transfer",
    "refusal-marketing": "identity-link",
    "review-manufacturing": "trust-transfer",
    "name-as-claim": "category-reframe",
    "lookalike-packaging": "identity-link",
    "surrogate-branding": "identity-link",
    "self-certified-compliance": "trust-transfer",
    "rename-retained-product": "category-reframe",

    // Language (19)
    "invented-condition": "category-reframe",
    "confirm-shaming": "framing-contrast",
    "temporariness-framing": "urgency-gauge",
    "doubt-manufacturing": "category-reframe",
    "descriptor-softening": "category-reframe",
    "proxy-independence": "trust-transfer",
    "citation-laundering": "trust-transfer",
    "unverifiable-outcome": "category-reframe",
    "surge-framing": "urgency-gauge",
    "skill-framing": "category-reframe",
    "fabricated-interest-signal": "urgency-gauge",
    "size-name-substitution": "category-reframe",
    "unverifiable-virtue": "category-reframe",
    "survivorship-display": "category-reframe",
    "puffery-shelter": "category-reframe",
    "fabricated-authority": "trust-transfer",
    "correction-asymmetry": "category-reframe",
    "substitute-metric": "category-reframe",
    "speech-reclassification": "category-reframe",

    // Pricing (33)
    "charm-pricing": "price-anchor",
    "decoy-option": "option-compare",
    "drip-pricing": "fee-waterfall",
    "strikethrough-anchor": "price-anchor",
    "supply-withholding": "price-anchor",
    "invented-price-rule": "price-anchor",
    "fee-laddering": "fee-waterfall",
    "virtual-currency": "token-mask",
    "deferred-pain": "token-mask",
    "penalty-fee-architecture": "fee-waterfall",
    "minimum-payment-framing": "price-anchor",
    "unbundling": "fee-waterfall",
    "personalised-pricing": "option-compare",
    "micro-stake-entry": "price-anchor",
    "parity-clause": "option-compare",
    "exit-fee": "fee-waterfall",
    "commitment-by-instalment": "token-mask",
    "membership-conditional-price": "option-compare",
    "free-entry-conversion": "token-mask",
    "prepaid-float": "token-mask",
    "cost-inside-the-price": "fee-waterfall",
    "undisclosed-commission": "fee-waterfall",
    "opaque-bundle": "option-compare",
    "inertia-pricing": "price-anchor",
    "quantity-reduction": "price-anchor",
    "minority-funded-product": "option-compare",
    "retirement-scarcity": "timeline-origin",
    "inelastic-pricing": "price-anchor",
    "unilateral-repricing": "price-anchor",
    "front-loaded-charges": "fee-waterfall",
    "contract-hidden-cost": "fee-waterfall",
    "bnpl-zero-interest-illusion": "token-mask",
    "quick-commerce-fee-stacking": "fee-waterfall",

    // Structure (42)
    "preselected-addon": "default-fork",
    "subscription-trap": "asymmetric-maze",
    "unrequested-addition": "default-fork",
    "forced-action": "asymmetric-maze",
    "terms-after-commitment": "default-fork",
    "variable-reward": "ritual-loop",
    "dispute-punishment": "asymmetric-maze",
    "dependence-by-design": "ritual-loop",
    "journey-lengthening": "asymmetric-maze",
    "manufactured-inconvenience": "degradation-slope",
    "intermediary-targeting": "disguised-ad",
    "planned-obsolescence": "degradation-slope",
    "silent-degradation": "degradation-slope",
    "ranking-for-payment": "disguised-ad",
    "conditional-guarantee": "default-fork",
    "payment-moment-removal": "token-mask",
    "silent-enrolment": "default-fork",
    "resale-capture": "fee-waterfall",
    "sold-at-approval": "trust-transfer",
    "ineligible-by-design": "asymmetric-maze",
    "default-placement-purchase": "default-fork",
    "self-preferencing": "disguised-ad",
    "test-condition-detection": "degradation-slope",
    "purchase-at-incapacity": "asymmetric-maze",
    "recruitment-as-purchase": "ritual-loop",
    "jurisdiction-absence": "asymmetric-maze",
    "category-escape": "category-reframe",
    "deliberation-compression": "urgency-gauge",
    "limit-set-to-capacity": "ritual-loop",
    "progress-wall": "interface-steer",
    "support-withdrawal": "degradation-slope",
    "edition-churn": "degradation-slope",
    "non-transferable-licence": "degradation-slope",
    "capacity-profiling": "option-compare",
    "terms-reach-extension": "default-fork",
    "consumable-lock": "degradation-slope",
    "litigation-deterrence": "asymmetric-maze",
    "liability-partition": "category-reframe",
    "consideration-as-discount": "fee-waterfall",
    "approval-as-shield": "trust-transfer",
    "self-reported-delivery": "trust-transfer",
    "seat-creep-expansion": "asymmetric-maze",

    // Interface (17)
    "false-urgency": "urgency-gauge",
    "interface-interference": "interface-steer",
    "disguised-advertisement": "disguised-ad",
    "nagging": "infinite-scroll",
    "confirmationless-purchase": "interface-steer",
    "stopping-cue-removal": "infinite-scroll",
    "shelf-position-purchase": "disguised-ad",
    "pace-manipulation": "infinite-scroll",
    "scarcity-counter": "urgency-gauge",
    "outcome-free-celebration": "sensory-loop",
    "reward-for-attention": "ritual-loop",
    "single-item-feed": "infinite-scroll",
    "gamified-discount": "ritual-loop",
    "reciprocal-rating": "trust-transfer",
    "unhonoured-choice": "default-fork",
    "per-person-packaging": "option-compare",
    "ai-agentic-bundling": "default-fork",

    // Story (15)
    "manufactured-ritual": "ritual-loop",
    "resale-suppression": "timeline-origin",
    "manufactured-occasion": "timeline-origin",
    "social-obligation": "ritual-loop",
    "quantified-validation": "ritual-loop",
    "occasion-capture": "timeline-origin",
    "proxy-purchase": "ritual-loop",
    "harm-offsetting": "framing-contrast",
    "streak-maintenance": "ritual-loop",
    "character-disappointment": "framing-contrast",
    "community-as-product": "identity-link",
    "assembly-investment": "ritual-loop",
    "collection-completion": "ritual-loop",
    "responsibility-transfer": "framing-contrast",
    "gamified-streak-retention": "ritual-loop"
  };

  function pickArchetype(t) {
    if (t && t.id && ID_ARCH[t.id]) return ID_ARCH[t.id];
    var id = cleanText(t && t.id || "").toLowerCase();
    var layer = cleanText(t && t.layer || "").toLowerCase();
    if (/tradition|occasion|heritage|retire/.test(id)) return "timeline-origin";
    if (/urgency|scarc|surge|timer|temporar/.test(id)) return "urgency-gauge";
    if (/drip|fee|unbundl|penalty|exit|front-load/.test(id)) return "fee-waterfall";
    if (/decoy|bundle|tier|personal|parity/.test(id)) return "option-compare";
    if (/anchor|charm|price|payment|quantity|stake/.test(id)) return "price-anchor";
    if (/currency|bnpl|split|defer|instalment|float|free-entry/.test(id)) return "token-mask";
    if (/trap|cancel|dispute|maze|action|seat-creep|length/.test(id)) return "asymmetric-maze";
    if (/default|preselect|silent|terms|addon|unrequest/.test(id)) return "default-fork";
    if (/shame|guilt|disappoint|offset|responsib/.test(id)) return "framing-contrast";
    if (/disguis|ranking|prefer|shelf|intermedi/.test(id)) return "disguised-ad";
    if (/scroll|stop|feed|pace|nag/.test(id)) return "infinite-scroll";
    if (/obsoles|degrad|churn|support|consum|licence/.test(id)) return "degradation-slope";
    if (/authority|trust|testim|review|certif|proxy|approval/.test(id)) return "trust-transfer";
    if (/identity|brand|status|lookalike|surrogate/.test(id)) return "identity-link";
    if (/sensory|imagery|celebrat/.test(id)) return "sensory-loop";
    if (layer === "pricing") return "price-anchor";
    if (layer === "structure") return "asymmetric-maze";
    if (layer === "language") return "category-reframe";
    if (layer === "brand") return "identity-link";
    if (layer === "story") return "ritual-loop";
    return "interface-steer";
  }

  // Archetype builders. Each produces { label, cap, svg } using t's own fields.
  var ARCHETYPES = {
    "timeline-origin": function (t, m) {
      var step1 = m.yr + " launch";
      var step2 = m.ancName === "Foundational" ? "Repeated association" : "From " + m.ancName;
      var step3 = m.cited > 0 ? "Modern (" + m.cited + " " + m.auditWord + ")" : "Current norm";
      var svg = nodeBox(20, 22, 160, 74, "ORIGIN " + m.yr, t.name, m.mechShort, { stroke: "var(--rule)", barColor: "var(--head)" })
        + arrowH(180, 59, 200, "var(--accent)")
        + nodeBox(200, 22, 160, 74, "REPETITION", step2, secondSentence(t.how || t.mechanism, 24), { stroke: "var(--accent)", fill: "var(--tint-accent)" })
        + arrowH(360, 59, 380, "var(--hot)")
        + nodeBox(380, 22, 160, 74, "PRESENT EFFECT", step3, m.potency + " evidence", { stroke: "var(--hot)", fill: "var(--tint-hot)", kickerColor: "var(--hot)" })
        // Timeline axis
        + "<line x1='40' y1='124' x2='520' y2='124' stroke='var(--rule)' stroke-width='1.8'/>"
        + "<line x1='100' y1='124' x2='460' y2='124' stroke='var(--accent)' stroke-width='2' stroke-dasharray='5 4'/>"
        + "<circle cx='100' cy='124' r='5' fill='var(--head)'/>"
        + "<text x='100' y='142' text-anchor='middle' fill='var(--head)' font-size='11' font-family='var(--mono)' font-weight='600'>" + esc(step1) + "</text>"
        + "<circle cx='280' cy='124' r='5' fill='var(--accent)'/>"
        + "<text x='280' y='142' text-anchor='middle' fill='var(--accent-text)' font-size='11' font-family='var(--mono)'>Commercial repetition</text>"
        + "<circle cx='460' cy='124' r='5' fill='var(--hot)'/>"
        + "<text x='460' y='142' text-anchor='middle' fill='var(--hot)' font-size='11' font-family='var(--mono)'>" + esc(step3) + "</text>"
        + footerRail("Case: " + m.exRail);
      return {
        label: "Origin and tradition arc",
        cap: t.name + " (" + m.yr + "): " + firstClause(t.mechanism || t.how, 118),
        svg: svg
      };
    },

    "trust-transfer": function (t, m) {
      var childNote = m.children > 0 ? m.children + " descendants" : m.lawIndia + " in India";
      var svg = rectNode(20, 22, 162, 78, { stroke: "var(--cool)", fill: "var(--tint-cool)", sw: 1.4 })
        + "<text x='32' y='42' fill='var(--cool)' font-size='11' font-family='var(--mono)' font-weight='600'>BORROWED SIGNAL</text>"
        + "<text x='32' y='62' fill='var(--head)' font-size='12.5' font-family='var(--sans)' font-weight='600'>" + esc(clipWords(m.ancName, 20)) + "</text>"
        + "<text x='32' y='80' fill='var(--ink)' font-size='11' font-family='var(--sans)'>" + esc(clipWords("Credibility source", 22)) + "</text>"
        // Bridge arrow with transfer badge
        + arrowH(182, 61, 212, "var(--cool)")
        + nodeBox(212, 22, 146, 78, "MECHANISM", t.name, m.mechShort, { stroke: "var(--accent)", fill: "var(--tint-accent)" })
        + arrowH(358, 61, 386, "var(--hot)")
        + nodeBox(386, 22, 154, 78, "BUYER READING", "Trust transfers", childNote, { stroke: "var(--hot)", fill: "var(--tint-hot)", kickerColor: "var(--hot)" })
        // Lower transfer arc showing halo bypass
        + "<path d='M 101 100 C 101 132, 463 132, 463 106' fill='none' stroke='var(--cool)' stroke-width='1.5' stroke-dasharray='5 4'/>"
        + "<polygon points='459,108 463,101 467,108' fill='var(--cool)'/>"
        + pill(186, 118, 198, "Bypasses direct claim check", "var(--raised)", "var(--rule)", "var(--muted)")
        + footerRail("Observed: " + m.exRail);
      return {
        label: "Borrowed authority transfer",
        cap: t.name + ": " + firstClause(t.mechanism || t.how, 118),
        svg: svg
      };
    },

    "identity-link": function (t, m) {
      var svg = nodeBox(20, 18, 158, 52, "PRODUCT CUE", t.name, "", { stroke: "var(--accent)", barColor: "var(--accent)" })
        + nodeBox(20, 82, 158, 52, "HELD VALUE", m.ancName, "", { stroke: "var(--cool)", barColor: "var(--cool)" })
        + "<path d='M178 44 L208 44 L208 76 L224 76' fill='none' stroke='var(--accent)' stroke-width='1.6'/>"
        + "<path d='M178 108 L208 108 L208 76 L224 76' fill='none' stroke='var(--cool)' stroke-width='1.6'/>"
        + "<polygon points='218,72.5 225,76 218,79.5' fill='var(--accent)'/>"
        + nodeBox(225, 38, 152, 76, "IDENTITY FUSION", "Self-image link", m.mechShort, { stroke: "var(--accent)", fill: "var(--tint-accent)" })
        + arrowH(377, 76, 398, "var(--hot)")
        + nodeBox(398, 38, 142, 76, "EFFECT", "Refusal feels", "personal (" + m.cited + " " + m.auditWord + ")", { stroke: "var(--hot)", fill: "var(--tint-hot)", kickerColor: "var(--hot)" })
        + footerRail("Case: " + m.exRail);
      return {
        label: "Identity link bridge",
        cap: t.name + ": " + firstClause(t.mechanism || t.how, 118),
        svg: svg
      };
    },

    "category-reframe": function (t, m) {
      var svg = nodeBox(20, 28, 156, 76, "BASELINE FRAME", "Plain product", "Direct comparison", { stroke: "var(--rule)", dash: "4 3" })
        + "<line x1='30' y1='118' x2='166' y2='118' stroke='var(--muted)' stroke-width='1.4'/>"
        + "<text x='30' y='136' fill='var(--muted)' font-size='11' font-family='var(--mono)'>Comparable units</text>"
        + arrowH(176, 66, 200, "var(--accent)")
        + nodeBox(200, 18, 166, 96, "REFRAME (" + m.yr + ")", t.name, m.mechShort, { stroke: "var(--accent)", fill: "var(--tint-accent)", sw: 1.5 })
        + arrowH(366, 66, 390, "var(--hot)")
        + nodeBox(390, 28, 150, 76, "NEW CATEGORY", "Shifted terms", m.lawIndia + " (" + m.potency + ")", { stroke: "var(--hot)", fill: "var(--tint-hot)", kickerColor: "var(--hot)" })
        + "<line x1='400' y1='118' x2='530' y2='118' stroke='var(--hot)' stroke-width='1.4' stroke-dasharray='3 3'/>"
        + "<text x='400' y='136' fill='var(--hot)' font-size='11' font-family='var(--mono)'>Benchmark blurred</text>"
        + footerRail("Case: " + m.exRail);
      return {
        label: "Category boundary reframe",
        cap: t.name + ": " + firstClause(t.mechanism || t.how, 118),
        svg: svg
      };
    },

    "sensory-loop": function (t, m) {
      var svg = rectNode(20, 24, 154, 92, { stroke: "var(--accent)", fill: "var(--tint-accent)" })
        + "<text x='32' y='44' fill='var(--accent-text)' font-size='11' font-family='var(--mono)' font-weight='600'>SENSORY SIGNAL</text>"
        + "<circle cx='58' cy='78' r='20' fill='none' stroke='var(--accent)' stroke-width='1.2' opacity='0.35'/>"
        + "<circle cx='58' cy='78' r='13' fill='none' stroke='var(--accent)' stroke-width='1.4' opacity='0.65'/>"
        + "<circle cx='58' cy='78' r='6' fill='var(--accent)'/>"
        + "<text x='88' y='74' fill='var(--head)' font-size='12' font-family='var(--sans)' font-weight='600'>" + esc(clipWords(t.name, 12)) + "</text>"
        + "<text x='88' y='92' fill='var(--ink)' font-size='11' font-family='var(--mono)'>" + esc(m.yr) + "</text>"
        + arrowH(174, 70, 200, "var(--accent)")
        + nodeBox(200, 32, 160, 76, "MEMORY TRACE", "Non-verbal recall", m.mechShort, { stroke: "var(--cool)", fill: "var(--tint-cool)", kickerColor: "var(--cool)" })
        + arrowH(360, 70, 386, "var(--hot)")
        + nodeBox(386, 32, 154, 76, "SHORTCUT", "Implied quality", m.cited + " " + m.auditWord + " logged", { stroke: "var(--hot)", fill: "var(--tint-hot)", kickerColor: "var(--hot)" })
        + pill(20, 128, 260, "Visual or sensory cue precedes claim", "var(--bg)", "var(--rule)", "var(--muted)")
        + pill(296, 128, 244, "From: " + m.ancName, "var(--bg)", "var(--rule)", "var(--muted)")
        + footerRail("Case: " + m.exRail);
      return {
        label: "Sensory cue conditioning",
        cap: t.name + ": " + firstClause(t.mechanism || t.how, 118),
        svg: svg
      };
    },

    "option-compare": function (t, m) {
      var svg = nodeBox(20, 46, 156, 86, "BASELINE OPTION", "Narrow / decoy low", "Anchors floor", { stroke: "var(--rule)" })
        + "<rect x='32' y='114' width='58' height='8' rx='2' fill='var(--muted)' opacity='0.5'/>"
        // Target tier taller and highlighted
        + nodeBox(194, 20, 172, 112, "TARGET TIER", t.name, m.mechShort, { stroke: "var(--accent)", fill: "var(--tint-accent)", sw: 1.8, kickerColor: "var(--accent-text)" })
        + "<rect x='206' y='108' width='120' height='10' rx='2' fill='var(--accent)'/>"
        + pill(206, 82, 112, "Favoured pick", "var(--raised)", "var(--accent)", "var(--accent-text)")
        // Decoy / high option
        + nodeBox(384, 46, 156, 86, "CONTRAST / DECOY", "Asymmetric foil", "Pushes middle", { stroke: "var(--hot)", fill: "var(--tint-hot)", kickerColor: "var(--hot)" })
        + "<rect x='396' y='114' width='112' height='8' rx='2' fill='var(--hot)' opacity='0.75'/>"
        + footerRail("Case (" + m.yr + ", " + m.cited + " " + m.auditWord + "): " + m.exRail);
      return {
        label: "Asymmetric option compare",
        cap: t.name + ": " + firstClause(t.mechanism || t.how, 118),
        svg: svg
      };
    },

    "price-anchor": function (t, m) {
      var svg = "<text x='20' y='26' fill='var(--muted)' font-size='11' font-family='var(--mono)' font-weight='600'>PERCEIVED VALUE SCALE</text>"
        + "<text x='540' y='26' text-anchor='end' fill='var(--hot)' font-size='11' font-family='var(--mono)'>ORIGIN " + esc(m.yr) + " | " + esc(m.lawIndia) + "</text>"
        // Scale line
        + "<line x1='20' y1='46' x2='540' y2='46' stroke='var(--rule)' stroke-width='2'/>"
        + "<line x1='150' y1='46' x2='440' y2='46' stroke='var(--hot)' stroke-width='3'/>"
        + "<circle cx='150' cy='46' r='5' fill='var(--accent)'/>"
        + "<circle cx='440' cy='46' r='5' fill='var(--hot)'/>"
        + "<line x1='425' y1='38' x2='455' y2='54' stroke='var(--hot)' stroke-width='2'/>"
        + "<text x='150' y='66' text-anchor='middle' fill='var(--accent-text)' font-size='11' font-family='var(--mono)'>Displayed price</text>"
        + "<text x='440' y='66' text-anchor='middle' fill='var(--hot)' font-size='11' font-family='var(--mono)'>Anchor point</text>"
        + arrowH(428, 46, 162, "var(--amber)", true)
        + nodeBox(20, 80, 162, 62, "FIRST NUMBER", m.ancName, "Sets mental scale", { stroke: "var(--muted)" })
        + arrowH(182, 111, 200, "var(--accent)")
        + nodeBox(200, 80, 168, 62, "PRICE FRAMING", t.name, m.mechShort, { stroke: "var(--accent)", fill: "var(--tint-accent)" })
        + arrowH(368, 111, 386, "var(--hot)")
        + nodeBox(386, 80, 154, 62, "BUYER READING", "Looks cheaper", m.cited + " " + m.auditWord, { stroke: "var(--hot)", fill: "var(--tint-hot)", kickerColor: "var(--hot)" })
        + footerRail("Case: " + m.exRail);
      return {
        label: "Reference price anchor",
        cap: t.name + ": " + firstClause(t.mechanism || t.how, 118),
        svg: svg
      };
    },

    "fee-waterfall": function (t, m) {
      var svg = "<text x='20' y='24' fill='var(--muted)' font-size='11' font-family='var(--mono)' font-weight='600'>COST REVEALED ACROSS CHECKOUT STAGES</text>"
        + "<line x1='20' y1='138' x2='540' y2='138' stroke='var(--rule)' stroke-width='1.2'/>"
        // Step 1 bar
        + rectNode(20, 86, 118, 52, { stroke: "var(--cool)", fill: "var(--tint-cool)" })
        + "<text x='30' y='106' fill='var(--cool)' font-size='11' font-family='var(--mono)' font-weight='600'>1. HEADLINE</text>"
        + "<text x='30' y='124' fill='var(--head)' font-size='12' font-family='var(--sans)' font-weight='600'>Initial quote</text>"
        // Connector
        + "<line x1='138' y1='86' x2='156' y2='86' stroke='var(--muted)' stroke-width='1' stroke-dasharray='3 2'/>"
        // Step 2 bar
        + rectNode(156, 66, 118, 72, { stroke: "var(--amber)", fill: "var(--tint-amber)" })
        + "<text x='166' y='86' fill='var(--amber)' font-size='11' font-family='var(--mono)' font-weight='600'>2. ADD-ON</text>"
        + "<text x='166' y='104' fill='var(--head)' font-size='11.5' font-family='var(--sans)' font-weight='600'>Sunk effort</text>"
        + "<text x='166' y='122' fill='var(--ink)' font-size='11' font-family='var(--mono)'>+ Mandatory</text>"
        // Connector
        + "<line x1='274' y1='66' x2='292' y2='66' stroke='var(--muted)' stroke-width='1' stroke-dasharray='3 2'/>"
        // Step 3 bar
        + rectNode(292, 46, 118, 92, { stroke: "var(--accent)", fill: "var(--tint-accent)" })
        + "<text x='302' y='66' fill='var(--accent-text)' font-size='11' font-family='var(--mono)' font-weight='600'>3. LATE STEP</text>"
        + "<text x='302' y='84' fill='var(--head)' font-size='11.5' font-family='var(--sans)' font-weight='600'>" + esc(clipWords(t.name, 14)) + "</text>"
        + "<text x='302' y='102' fill='var(--ink)' font-size='11' font-family='var(--mono)'>+ Stacked fee</text>"
        + "<line x1='410' y1='46' x2='428' y2='46' stroke='var(--muted)' stroke-width='1' stroke-dasharray='3 2'/>"
        // Final total bar
        + rectNode(428, 30, 112, 108, { stroke: "var(--hot)", fill: "var(--tint-hot)", sw: 1.6 })
        + "<text x='438' y='50' fill='var(--hot)' font-size='11' font-family='var(--mono)' font-weight='600'>TOTAL DUE</text>"
        + "<text x='438' y='70' fill='var(--head)' font-size='12' font-family='var(--sans)' font-weight='600'>Higher final</text>"
        + "<text x='438' y='88' fill='var(--ink)' font-size='11' font-family='var(--mono)'>" + esc(m.cited + " " + m.auditWord) + "</text>"
        + "<text x='438' y='106' fill='var(--muted)' font-size='11' font-family='var(--mono)'>" + esc(m.lawIndia) + "</text>"
        + footerRail("Case: " + m.exRail);
      return {
        label: "Staged fee waterfall",
        cap: t.name + ": " + firstClause(t.mechanism || t.how, 118),
        svg: svg
      };
    },

    "token-mask": function (t, m) {
      var svg = nodeBox(20, 22, 152, 74, "REAL COST", "Direct currency", "High salience", { stroke: "var(--rule)" })
        + arrowH(172, 59, 198, "var(--accent)")
        + nodeBox(198, 22, 164, 74, "ABSTRACTION", t.name, m.mechShort, { stroke: "var(--accent)", fill: "var(--tint-accent)" })
        + arrowH(362, 59, 388, "var(--hot)")
        + nodeBox(388, 22, 152, 74, "FELT COST", "Blunted signal", "Decoupled timing", { stroke: "var(--hot)", fill: "var(--tint-hot)", kickerColor: "var(--hot)" })
        // Pain of paying meter
        + "<text x='20' y='118' fill='var(--muted)' font-size='11' font-family='var(--mono)'>PAIN OF PAYING METER</text>"
        + "<text x='540' y='118' text-anchor='end' fill='var(--hot)' font-size='11' font-family='var(--mono)'>LOWERED SALIENCE (" + esc(m.yr) + ")</text>"
        + rectNode(20, 124, 520, 16, { stroke: "var(--rule)", fill: "var(--bg)" })
        + "<rect x='22' y='126' width='164' height='12' rx='2' fill='var(--cool)' opacity='0.8'/>"
        + "<rect x='186' y='126' width='146' height='12' rx='2' fill='var(--amber)' opacity='0.5'/>"
        + "<rect x='332' y='126' width='90' height='12' rx='2' fill='var(--hot)' opacity='0.22'/>"
        + footerRail("Case: " + m.exRail);
      return {
        label: "Price unit abstraction",
        cap: t.name + ": " + firstClause(t.mechanism || t.how, 118),
        svg: svg
      };
    },

    "asymmetric-maze": function (t, m) {
      var svg = "<text x='20' y='22' fill='var(--cool)' font-size='11' font-family='var(--mono)' font-weight='600'>ENTRY PATH: LOW FRICTION</text>"
        + rectNode(20, 29, 340, 34, { stroke: "var(--cool)", fill: "var(--tint-cool)", sw: 1.4 })
        + "<text x='32' y='50' fill='var(--head)' font-size='12' font-family='var(--sans)' font-weight='600'>1 action to join or commit (" + esc(clipWords(t.name, 22)) + ")</text>"
        + arrowH(360, 46, 396, "var(--cool)")
        + rectNode(396, 29, 144, 34, { stroke: "var(--cool)", fill: "var(--bg)" })
        + "<text x='408' y='50' fill='var(--cool)' font-size='11.5' font-family='var(--mono)' font-weight='600'>ACTIVE (" + esc(m.yr) + ")</text>"
        + "<text x='20' y='88' fill='var(--hot)' font-size='11' font-family='var(--mono)' font-weight='600'>EXIT / REFUSAL PATH: MULTI-STEP FRICTION</text>"
        + rectNode(20, 96, 108, 42, { stroke: "var(--rule)" })
        + "<text x='32' y='121' fill='var(--ink)' font-size='11.5' font-family='var(--sans)'>1. Locate</text>"
        + arrowH(128, 117, 148, "var(--hot)")
        + rectNode(148, 96, 108, 42, { stroke: "var(--rule)" })
        + "<text x='160' y='121' fill='var(--ink)' font-size='11.5' font-family='var(--sans)'>2. Confirm</text>"
        + arrowH(256, 117, 276, "var(--hot)")
        + rectNode(276, 96, 118, 42, { stroke: "var(--amber)", fill: "var(--tint-amber)" })
        + "<text x='288' y='121' fill='var(--head)' font-size='11.5' font-family='var(--sans)'>3. Retention</text>"
        + arrowH(394, 117, 414, "var(--hot)")
        + rectNode(414, 96, 126, 42, { stroke: "var(--hot)", fill: "var(--tint-hot)", sw: 1.5 })
        + "<text x='426' y='121' fill='var(--hot)' font-size='11.5' font-family='var(--mono)' font-weight='600'>4. Exit (" + esc(m.cited) + ")</text>"
        + footerRail("Case: " + m.exRail);
      return {
        label: "Entry vs exit friction",
        cap: t.name + ": " + firstClause(t.mechanism || t.how, 118),
        svg: svg
      };
    },

    "default-fork": function (t, m) {
      var svg = nodeBox(20, 50, 142, 62, "DECISION NODE", "User arrives", m.yr + " pattern", { stroke: "var(--rule)" })
        // Straight thick default branch (preselected)
        + arrowH(162, 64, 212, "var(--hot)")
        + "<text x='168' y='56' fill='var(--hot)' font-size='11' font-family='var(--mono)'>Default</text>"
        + nodeBox(212, 20, 178, 66, "NO ACTION NEEDED", t.name, "Seller-favoured branch", { stroke: "var(--hot)", fill: "var(--tint-hot)", sw: 1.6, kickerColor: "var(--hot)" })
        + arrowH(390, 53, 414, "var(--hot)")
        + nodeBox(414, 20, 126, 66, "OUTCOME", "Enrolled", m.cited + " " + m.auditWord, { stroke: "var(--hot)", barColor: "var(--hot)" })
        // Lower dashed opt-out branch
        + "<path d='M162 96 L186 96 L186 124 L212 124' fill='none' stroke='var(--muted)' stroke-width='1.4' stroke-dasharray='4 3'/>"
        + "<polygon points='206,120.5 213,124 206,127.5' fill='var(--muted)'/>"
        + rectNode(212, 98, 328, 44, { stroke: "var(--rule)", dash: "4 3" })
        + "<text x='224' y='117' fill='var(--muted)' font-size='11' font-family='var(--mono)'>MANUAL OPT-OUT BRANCH</text>"
        + "<text x='224' y='133' fill='var(--ink)' font-size='11.5' font-family='var(--sans)'>Requires extra clicks, reading, or refusal (" + esc(m.lawIndia) + ")</text>"
        + footerRail("Case: " + m.exRail);
      return {
        label: "Default choice fork",
        cap: t.name + ": " + firstClause(t.mechanism || t.how, 118),
        svg: svg
      };
    },

    "urgency-gauge": function (t, m) {
      var svg = "<text x='20' y='24' fill='var(--hot)' font-size='11' font-family='var(--mono)' font-weight='600'>TIME / SCARCITY PRESSURE: HIGH</text>"
        + "<text x='540' y='24' text-anchor='end' fill='var(--muted)' font-size='11' font-family='var(--mono)'>VERIFY WINDOW: COMPRESSED</text>"
        + rectNode(20, 32, 520, 22, { stroke: "var(--rule)", fill: "var(--bg)" })
        + "<rect x='22' y='34' width='408' height='18' rx='2' fill='var(--tint-hot)' stroke='var(--hot)' stroke-width='1'/>"
        + "<line x1='430' y1='28' x2='430' y2='58' stroke='var(--hot)' stroke-width='2'/>"
        + "<text x='32' y='47' fill='var(--hot)' font-size='11' font-family='var(--mono)' font-weight='600'>Decision window narrowed</text>"
        + nodeBox(20, 72, 166, 68, "PRESSURE CUE", t.name, m.mechShort, { stroke: "var(--accent)", fill: "var(--tint-accent)" })
        + arrowH(186, 106, 210, "var(--hot)")
        + nodeBox(210, 72, 160, 68, "COGNITIVE SHIFT", "Loss aversion", "Skips alternatives", { stroke: "var(--amber)", fill: "var(--tint-amber)", kickerColor: "var(--amber)" })
        + arrowH(370, 106, 394, "var(--hot)")
        + nodeBox(394, 72, 146, 68, "RESULT", "Fast commit", m.cited + " " + m.auditWord, { stroke: "var(--hot)", fill: "var(--tint-hot)", kickerColor: "var(--hot)" })
        + footerRail("Case (" + m.yr + "): " + m.exRail);
      return {
        label: "Time and scarcity gauge",
        cap: t.name + ": " + firstClause(t.mechanism || t.how, 118),
        svg: svg
      };
    },

    "framing-contrast": function (t, m) {
      var svg = "<text x='20' y='24' fill='var(--muted)' font-size='11' font-family='var(--mono)' font-weight='600'>ASYMMETRIC CHOICE PRESENTATION</text>"
        // Seller-preferred prominent card
        + rectNode(20, 36, 240, 100, { stroke: "var(--accent)", fill: "var(--tint-accent)", sw: 1.8 })
        + "<text x='34' y='56' fill='var(--accent-text)' font-size='11' font-family='var(--mono)' font-weight='600'>PREFERRED ACTION</text>"
        + "<text x='34' y='78' fill='var(--head)' font-size='13' font-family='var(--sans)' font-weight='600'>" + esc(clipWords(t.name, 26)) + "</text>"
        + pill(34, 94, 176, "High contrast + reward", "var(--accent)", "var(--accent)", "var(--bg)")
        // vs divider
        + "<text x='280' y='90' text-anchor='middle' fill='var(--muted)' font-size='12' font-family='var(--mono)' font-weight='600'>VS</text>"
        // Declined low-contrast card
        + rectNode(300, 36, 240, 100, { stroke: "var(--rule)", fill: "var(--bg)", dash: "4 3" })
        + "<text x='314' y='56' fill='var(--muted)' font-size='11' font-family='var(--mono)'>DECLINE / OPT-OUT</text>"
        + "<text x='314' y='78' fill='var(--muted)' font-size='12.5' font-family='var(--sans)' font-weight='600'>Guilt or burden wording</text>"
        + pill(314, 94, 196, "Muted contrast (" + m.lawIndia + ")", "var(--raised)", "var(--rule)", "var(--muted)")
        + footerRail("Case (" + m.yr + ", " + m.cited + " " + m.auditWord + "): " + m.exRail);
      return {
        label: "Choice wording contrast",
        cap: t.name + ": " + firstClause(t.mechanism || t.how, 118),
        svg: svg
      };
    },

    "ritual-loop": function (t, m) {
      var svg = nodeBox(20, 24, 156, 72, "TRIGGER CUE", "Recurring prompt", m.yr + " model", { stroke: "var(--accent)", barColor: "var(--accent)" })
        + arrowH(176, 60, 202, "var(--accent)")
        + nodeBox(202, 24, 156, 72, "INVESTMENT", t.name, m.mechShort, { stroke: "var(--amber)", fill: "var(--tint-amber)", kickerColor: "var(--amber)" })
        + arrowH(358, 60, 384, "var(--hot)")
        + nodeBox(384, 24, 156, 72, "RETENTION HOOK", "Harder to exit", m.cited + " " + m.auditWord, { stroke: "var(--hot)", fill: "var(--tint-hot)", kickerColor: "var(--hot)" })
        // Return loop arc
        + "<path d='M462 96 L462 128 L98 128 L98 102' fill='none' stroke='var(--muted)' stroke-width='1.6' stroke-dasharray='5 4'/>"
        + "<polygon points='94.5,104 98,97 101.5,104' fill='var(--muted)'/>"
        + pill(194, 117, 174, "Cycle reinforces habit", "var(--raised)", "var(--rule)", "var(--muted)")
        + footerRail("Case: " + m.exRail);
      return {
        label: "Habit and retention loop",
        cap: t.name + ": " + firstClause(t.mechanism || t.how, 118),
        svg: svg
      };
    },

    "disguised-ad": function (t, m) {
      var svg = rectNode(20, 22, 248, 108, { stroke: "var(--cool)", fill: "var(--tint-cool)" })
        + "<text x='32' y='42' fill='var(--cool)' font-size='11' font-family='var(--mono)' font-weight='600'>EXPECTED NEUTRAL SPACE</text>"
        + "<rect x='32' y='54' width='224' height='12' rx='2' fill='var(--raised)' stroke='var(--rule)'/>"
        + "<rect x='32' y='74' width='180' height='12' rx='2' fill='var(--raised)' stroke='var(--rule)'/>"
        + "<text x='32' y='112' fill='var(--ink)' font-size='11.5' font-family='var(--sans)'>Organic result or editorial view</text>"
        // Blurred divider
        + "<line x1='280' y1='18' x2='280' y2='136' stroke='var(--hot)' stroke-width='2' stroke-dasharray='4 4'/>"
        + pill(224, 128, 112, "Blurred line", "var(--raised)", "var(--hot)", "var(--hot)")
        // Paid slot disguised
        + rectNode(292, 22, 248, 108, { stroke: "var(--hot)", fill: "var(--tint-hot)" })
        + "<text x='304' y='42' fill='var(--hot)' font-size='11' font-family='var(--mono)' font-weight='600'>PAID / SELF-FAVOURED SLOT</text>"
        + "<text x='304' y='68' fill='var(--head)' font-size='12.5' font-family='var(--sans)' font-weight='600'>" + esc(clipWords(t.name, 26)) + "</text>"
        + "<text x='304' y='88' fill='var(--ink)' font-size='11' font-family='var(--sans)'>" + esc(clipWords(m.mechShort, 30)) + "</text>"
        + "<text x='304' y='112' fill='var(--muted)' font-size='11' font-family='var(--mono)'>Origin " + esc(m.yr) + " | " + esc(m.cited + " " + m.auditWord) + "</text>"
        + footerRail("Case: " + m.exRail);
      return {
        label: "Disguised boundary blur",
        cap: t.name + ": " + firstClause(t.mechanism || t.how, 118),
        svg: svg
      };
    },

    "infinite-scroll": function (t, m) {
      var svg = "<text x='20' y='22' fill='var(--muted)' font-size='11' font-family='var(--mono)' font-weight='600'>VIEWPORT FLOW WITHOUT STOPPING CUE</text>"
        + rectNode(20, 30, 210, 114, { stroke: "var(--accent)", fill: "var(--bg)", sw: 1.5 })
        + "<rect x='30' y='40' width='190' height='24' rx='2' fill='var(--raised)' stroke='var(--rule)'/>"
        + "<text x='38' y='56' fill='var(--head)' font-size='11' font-family='var(--sans)'>Item 1 (current focus)</text>"
        + "<rect x='30' y='70' width='190' height='24' rx='2' fill='var(--raised)' stroke='var(--rule)'/>"
        + "<text x='38' y='86' fill='var(--ink)' font-size='11' font-family='var(--sans)'>Item 2 (auto-loaded)</text>"
        + "<rect x='30' y='100' width='190' height='24' rx='2' fill='var(--tint-hot)' stroke='var(--hot)' stroke-dasharray='3 2'/>"
        + "<text x='38' y='116' fill='var(--hot)' font-size='11' font-family='var(--mono)'>No natural stop point</text>"
        + arrowV(125, 128, 148, "var(--hot)")
        + nodeBox(254, 30, 286, 54, "MECHANISM (" + m.yr + ")", t.name, "", { stroke: "var(--accent)", fill: "var(--tint-accent)" })
        + arrowV(397, 84, 96, "var(--hot)")
        + nodeBox(254, 96, 286, 48, "EFFECT (" + m.cited + " " + m.auditWord + ")", "Stopping requires active effort", "", { stroke: "var(--hot)", fill: "var(--tint-hot)", kickerColor: "var(--hot)" })
        + footerRail("Case: " + m.exRail);
      return {
        label: "Continuous attention stream",
        cap: t.name + ": " + firstClause(t.mechanism || t.how, 118),
        svg: svg
      };
    },

    "interface-steer": function (t, m) {
      var svg = rectNode(20, 20, 232, 124, { stroke: "var(--rule)", fill: "var(--bg)" })
        + "<text x='32' y='38' fill='var(--muted)' font-size='11' font-family='var(--mono)'>INTERFACE LAYOUT</text>"
        + "<rect x='32' y='48' width='208' height='36' rx='3' fill='var(--tint-accent)' stroke='var(--accent)' stroke-width='1.8'/>"
        + "<text x='44' y='70' fill='var(--accent-text)' font-size='12' font-family='var(--sans)' font-weight='600'>Salient primary target</text>"
        + "<rect x='32' y='96' width='112' height='22' rx='3' fill='var(--raised)' stroke='var(--rule)'/>"
        + "<text x='42' y='111' fill='var(--muted)' font-size='11' font-family='var(--sans)'>Buried control</text>"
        + "<circle cx='222' cy='66' r='6' fill='var(--hot)'/>"
        + arrowH(252, 66, 284, "var(--accent)")
        + nodeBox(284, 24, 256, 56, "STEERING (" + m.yr + ")", t.name, "", { stroke: "var(--accent)", fill: "var(--tint-accent)" })
        + arrowV(412, 80, 92, "var(--hot)")
        + nodeBox(284, 92, 256, 52, "OUTCOME (" + m.lawIndia + ")", m.mechShort, "", { stroke: "var(--hot)", fill: "var(--tint-hot)", kickerColor: "var(--hot)" })
        + footerRail("Case: " + m.exRail);
      return {
        label: "Interface visual steering",
        cap: t.name + ": " + firstClause(t.mechanism || t.how, 118),
        svg: svg
      };
    },

    "degradation-slope": function (t, m) {
      var svg = "<text x='20' y='24' fill='var(--muted)' font-size='11' font-family='var(--mono)' font-weight='600'>POST-PURCHASE VALUE / ACCESS TRAJECTORY</text>"
        // Axes
        + "<line x1='36' y1='132' x2='320' y2='132' stroke='var(--rule)' stroke-width='1.5'/>"
        + "<line x1='36' y1='38' x2='36' y2='132' stroke='var(--rule)' stroke-width='1.5'/>"
        // Decay curve
        + "<path d='M36 48 L120 48 L160 72 L220 96 L310 120' fill='none' stroke='var(--hot)' stroke-width='2.4'/>"
        + "<circle cx='120' cy='48' r='4' fill='var(--cool)'/>"
        + "<text x='120' y='40' text-anchor='middle' fill='var(--cool)' font-size='11' font-family='var(--mono)'>Sold</text>"
        + "<circle cx='310' cy='120' r='4' fill='var(--hot)'/>"
        + "<text x='290' y='110' text-anchor='end' fill='var(--hot)' font-size='11' font-family='var(--mono)'>Constrained</text>"
        + "<text x='36' y='148' fill='var(--muted)' font-size='11' font-family='var(--mono)'>Purchase (" + esc(m.yr) + ")</text>"
        + "<text x='320' y='148' text-anchor='end' fill='var(--muted)' font-size='11' font-family='var(--mono)'>Upgrade prompt</text>"
        // Explanation card on right
        + nodeBox(344, 30, 196, 108, "LOCK-IN MECHANISM", t.name, m.mechShort, { stroke: "var(--hot)", fill: "var(--tint-hot)", kickerColor: "var(--hot)" })
        + pill(356, 106, 148, m.cited + " " + m.auditWord + " | " + m.lawIndia, "var(--raised)", "var(--rule)", "var(--muted)")
        + footerRail("Case: " + m.exRail);
      return {
        label: "Post-purchase degradation",
        cap: t.name + ": " + firstClause(t.mechanism || t.how, 118),
        svg: svg
      };
    }
  };

  function render(t, ctx) {
    if (!t) return "";
    ctx = ctx || {};
    var layers = ctx.layers || {};
    var layerName = layers[t.layer] ? cleanText(layers[t.layer]) : cleanText(t.layer || "Mechanism");
    var m = metaStrip(t, ctx);
    var archKey = pickArchetype(t);
    var builder = ARCHETYPES[archKey] || ARCHETYPES["interface-steer"];
    var d = builder(t, m);

    return "<div class='wireframe-box' data-diagram-arch='" + esc(archKey) + "'>"
      + "<div class='wireframe-head'>"
      + "<span class='wireframe-kicker'>" + esc(layerName) + " &middot; " + esc(d.label) + "</span>"
      + "<span class='wireframe-meta'>Origin " + esc(m.yr) + " &middot; India: " + esc(m.lawIndia) + " &middot; " + m.cited + " " + m.auditWord + "</span>"
      + "</div>"
      + "<svg viewBox='0 0 " + W + " " + H + "' role='img' aria-label='" + esc(d.cap) + "'>" + d.svg + "</svg>"
      + "<div class='wireframe-cap'>" + esc(d.cap) + "</div>"
      + "</div>";
  }

  window.TacticDiagrams = {
    render: render,
    pickArchetype: pickArchetype,
    archetypes: Object.keys(ARCHETYPES)
  };
})();
