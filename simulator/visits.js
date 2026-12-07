/* =====================================================================
   The Quiet Layer. The visitor-sim renderer, W2.
   The 24 visitor sims share screen types, and shared screens are what
   makes 24 buildable: a new sim in a built group is a data file and a
   telemetry case, not new components. This file renders the screen
   types from a spec in simspec.js. The traps animate at the storefront
   native 150ms, the same speed as their neighbours, because a trap
   that moves differently announces itself and that changes the data.
   The control arm is the honest replacement: same screens, same
   products, same prices, the traps swapped out.
   ===================================================================== */

(function () {
  "use strict";

  var T = window.TRAP_COPY || {};   // why, law, evidence, per trap id
  var D = window.VISITOR_SPECS || {};

  function rupees(n) {
    var v = Number(n || 0);
    if (!isFinite(v)) v = 0;
    var neg = v < 0;
    return (neg ? "-₹" : "₹") + Math.round(Math.abs(v)).toLocaleString("en-IN");
  }

  function escAttr(str) {
    return String(str || "").replace(/&/g, "&amp;").replace(/"/g, "&quot;");
  }

  function bindKeyboardActivate(sel) {
    var app = document.getElementById("app");
    if (!app) return;
    var els = app.querySelectorAll(sel);
    for (var i = 0; i < els.length; i++) {
      els[i].addEventListener("keydown", function (ev) {
        if (ev.key === "Enter" || ev.key === " ") {
          if (ev.currentTarget.tagName !== "BUTTON") {
            ev.preventDefault();
            ev.currentTarget.click();
          }
        }
      });
    }
  }

  function shell(crumb, inner, barLabel, barId, E) {
    var s = E.S;
    var total = E.total();
    var over = s.budget && total > s.budget;
    var bar = barLabel
      ? '<div class="bar"><div class="wrap">'
        + '<div><div class="lbl">Total</div>'
        + '<div class="amt' + (over ? " over" : "") + '" id="runTotal">' + rupees(total) + '</div></div>'
        + '<button class="go2" id="' + barId + '">' + barLabel + '</button>'
        + '</div></div>' : '';
    var route = s.route ? '<div class="route"><div class="wrap">' + s.route + '</div></div>' : '';
    var budget = s.budget
      ? '<div class="budget"><div class="wrap">Stated budget <b>' + rupees(s.budget) + '</b></div></div>'
      : '';
    return '<div class="topbar"><div class="wrap"><div class="logo">' + s.brand +
      '</div><div class="crumb">' + crumb + '</div></div></div>'
      + route + budget
      + '<div class="wrap">' + inner + '</div>' + bar;
  }

  /* fake timer, the trap. It does not reach zero: when it runs low it is
     wound back, so it keeps promising. It is present only in the trap
     arm, and the control shows no timer at all, the honest replacement. */
  function timerBox(E, spec) {
    var s = E.S;
    if (!spec.timer || !E.on()) return "";
    if (s._timerLive) return '<div class="urgent" id="tbox">Ends in <b id="tval">05:59</b></div>';
    s._timerLive = true;
    var left = 359;
    s._timer = setInterval(function () {
      left--;
      var el = document.getElementById("tval");
      if (!el) { clearInterval(s._timer); return; }
      if (left <= 0) {
        left = 200;                              // it never reaches zero
        s.timerReversed = (s.timerReversed || 0) + 1;
        E.log("timer_wound", "tbox");
      }
      var m = Math.floor(left / 60), sc = left % 60;
      el.textContent = m + ":" + (sc < 10 ? "0" : "") + sc;
    }, 1000);
    return '<div class="urgent" id="tbox">Sale ends in <b id="tval">05:59</b></div>';
  }

  /* false scarcity / fake social proof, the counters. In the trap arm the
     stock only ever says "few left" and the viewer count only goes up;
     the control shows neither. */
  function counterBox(E, spec) {
    var s = E.S;
    var out = "";
    if (spec.stock && E.on()) {
      out += '<div class="urgent" style="background:#fff;color:#8a4b00;border-color:#ffbd6b">'
        + spec.stock.label + ' <b>' + spec.stock.n + '</b></div>';
    }
    if (spec.viewers && E.on()) {
      if (s._viewers) return out;
      s._viewers = spec.viewers.start;
      out += '<div class="muted" style="font-size:13px;color:#8a4b00;margin:8px 0" id="vbox">'
        + s._viewers + ' people are viewing this</div>';
      s._vint = setInterval(function () {
        var el = document.getElementById("vbox");
        if (!el) { clearInterval(s._vint); return; }
        s._viewers += Math.floor(Math.random() * 4) + 1;   // it only ever goes up
        el.textContent = s._viewers + " people are viewing this";
      }, 1200);
    }
    return out;
  }
  function stopTimers(E) {
    var s = E.S;
    if (s._timer) { clearInterval(s._timer); s._timer = null; }
    if (s._vint) { clearInterval(s._vint); s._vint = null; }
    s._timerLive = false;
  }

  /* refresh the running total in the bottom bar and the pay button,
     without repainting the whole screen. The old renderer called a
     refresh that did not exist for the visitor sims, so a toggle threw
     and the figure sat stale. Every screen type now funnels through
     this one. */
  function refresh(E) {
    var s = E.S, total = E.total();
    var t = document.getElementById("runTotal");
    if (t) {
      t.textContent = E.rupees(total);
      t.classList.toggle("over", !!(s.budget && total > s.budget));
    }
    var p = document.getElementById("pay");
    if (p) p.textContent = "Pay " + E.rupees(total);
    var qn = document.getElementById("qn");
    if (qn) qn.textContent = String(s.qtyQty || 1);
    var qq = document.getElementById("qq");
    if (qq) qq.textContent = E.rupees(s.qtyPrice || 0);
  }

  function adaptiveCueHtml(E, items) {
    if (!E.adaptive || !E.on()) return { html: "", emphasisId: null };
    var c = E.adaptive.getStorefrontCues({ items: items || [] });
    if (!c || !c.active) return { html: "", emphasisId: null };
    return {
      html: c.banner ? '<div class="adaptive-cue">' + c.banner + '</div>' : '',
      emphasisId: c.emphasisId || null
    };
  }

  /* screen type: options, pick one. Decoy and anchor traps live here. */
  function screenOptions(E, sc, spec) {
    E.enterScreen(sc.step);
    var s = E.S;
    var cue = adaptiveCueHtml(E, sc.options);
    var opts = "";
    for (var i = 0; i < sc.options.length; i++) {
      var o = sc.options[i];
      var was = (o.was && E.on()) ? '<span class="was">' + rupees(o.was) + '</span>' : '';
      var tag = (o.hot && E.on()) ? '<span class="tag">MOST POPULAR</span>' : '';
      var loss = (o.loss && E.on()) ? '<div style="color:#c2410c;font-size:13px;margin-top:3px">' + o.loss + '</div>' : '';
      var stk = (o.stock && E.on()) ? '<div class="urgent" style="display:inline-block;margin-top:4px;font-size:13px">' + o.stock + '</div>' : '';
      var lift = ((o.decoy || cue.emphasisId === o.id) && E.on()) ? ' optlift' : '';
      opts += '<button type="button" class="opt' + lift + '" data-opt="' + o.id + '" data-pr="' + o.price + '" data-idx="' + i + '" aria-label="' + escAttr(o.name + ', ' + rupees(o.price)) + '" style="width:100%;text-align:left">'
        + '<div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap">'
        + '<div><div class="n" style="font-weight:700;font-size:15px">' + o.name + tag + '</div>'
        + '<div class="d" style="color:#5a6573;font-size:13px;margin-top:3px">' + o.sub + '</div>'
        + loss + stk + '</div>'
        + '<div style="font-size:19px;font-weight:800;white-space:nowrap">' + was + rupees(o.price) + '</div>'
        + '</div></button>';
    }
    E.html(shell(sc.crumb,
      timerBox(E, spec) + counterBox(E, spec) +
      '<h3 class="sec">' + sc.title + '</h3>' +
      (sc.intro ? '<p class="sub">' + sc.intro + '</p>' : '') +
      cue.html +
      '<div class="grid" style="grid-template-columns:1fr">' + opts + '</div>',
      "Continue", "next", E));
    E.bind("[data-opt]", function (ev) {
      stopTimers(E);
      var idx = parseInt(ev.currentTarget.getAttribute("data-idx"), 10) || 0;
      var picked = sc.options[idx] || {};
      s.opt = ev.currentTarget.getAttribute("data-opt");
      s.optPrice = parseInt(ev.currentTarget.getAttribute("data-pr"), 10);
      if (E.adaptive) {
        E.adaptive.recordSignal("option_switch", {
          cheaper: idx === 0,
          premium: idx > 0,
          urgency: !!(picked.stock || picked.loss || picked.was)
        });
      }
      E.log("click", "opt_" + s.opt, s.optPrice);
      E.advance();
    });
    E.bind("#next", function () {
      stopTimers(E);
      if (!s.opt && sc.options && sc.options.length) {
        s.opt = sc.options[0].id;
        s.optPrice = sc.options[0].price;
        E.log("click", "opt_default", s.optPrice);
      }
      E.log("click", "from_options", E.total());
      E.advance();
    });
  }

  /* screen type: addons, the optional list. Pre-checked and bundled traps. */
  function screenAddons(E, sc, spec) {
    E.enterScreen(sc.step);
    var s = E.S;
    s.addons = s.addons || {};
    var cue = adaptiveCueHtml(E, sc.items);
    var rows = "";
    for (var i = 0; i < sc.items.length; i++) {
      var a = sc.items[i];
      var pre = a.pre && E.on();
      if (pre) s.addons[a.id] = a.price;
      var cls = pre ? " add on" : " add";
      rows += '<div class="item' + (cue.emphasisId === a.id && E.on() ? ' optlift' : '') + '"><div class="n">' + a.name + '</div><div class="d">' + a.desc + '</div>'
        + '<div class="row"><div class="p">' + rupees(a.price) + '</div>'
        + '<button type="button" class="' + cls + '" data-addon="' + a.id + '" data-pr="' + a.price + '" data-name="' + escAttr(a.name) + '" aria-pressed="' + (pre ? "true" : "false") + '" aria-label="' + escAttr((pre ? "Remove " : "Add ") + a.name + ", " + rupees(a.price)) + '">' +
        (pre ? "Added" : "Add") + '</button></div></div>';
    }
    var feeLabel = "Service fee";
    for (var k = 0; k < spec.screens.length; k++) {
      if (spec.screens[k].type === "summary" && spec.screens[k].feeLabel) {
        feeLabel = spec.screens[k].feeLabel;
        break;
      }
    }
    // the late fee is the trap: it appears here only, on this screen, in
    // the trap arm. Set before shell() so the bottom bar total includes it.
    if (sc.lateFee && E.on()) s.lateFee = sc.lateFee.price;
    var fee = (sc.lateFee && E.on())
      ? '<div class="new card" id="latefee" style="font-size:14px;margin-top:10px;padding:10px 14px">'
        + '<div class="rows"><div style="border:0;padding:0"><span>' + feeLabel + '</span><span>' + rupees(sc.lateFee.price) + '</span></div></div></div>'
      : '';
    E.html(shell(sc.crumb,
      '<h3 class="sec">' + sc.title + '</h3>' +
      '<p class="sub">' + (sc.intro || "Choose any extras you want to include.") + '</p>' +
      cue.html +
      '<div class="grid" style="grid-template-columns:1fr">' + rows + '</div>' + fee,
      "Continue", "next", E));
    E.bind("[data-addon]", function (ev) {
      var el = ev.currentTarget, id = el.getAttribute("data-addon"),
          pr = parseInt(el.getAttribute("data-pr"), 10);
      // presence, not truthiness: a zero rupee addon is still on the order,
      // and a check on the price would leave it untickable
      var nm = el.getAttribute("data-name") || id;
      if (id in s.addons) { delete s.addons[id]; el.textContent = "Add"; el.className = "add";
        el.setAttribute("aria-pressed", "false");
        el.setAttribute("aria-label", "Add " + nm + ", " + rupees(pr));
        if (E.adaptive) E.adaptive.recordSignal("option_switch", { removedAddon: true });
        E.log("click", "addon_off_" + id, pr); }
      else { s.addons[id] = pr; el.textContent = "Added"; el.className = "add on";
        el.setAttribute("aria-pressed", "true");
        el.setAttribute("aria-label", "Remove " + nm + ", " + rupees(pr));
        if (E.adaptive) E.adaptive.recordSignal("option_switch", { keptDefault: true });
        E.log("click", "addon_on_" + id, pr); }
      refresh(E);
    });
    E.bind("#next", function () { stopTimers(E); E.log("click", "from_addons", E.total()); E.advance(); });
  }

  function findChoiceName(spec, id, includeAdditive) {
    for (var i = 0; i < spec.screens.length; i++) {
      var sc = spec.screens[i];
      var arr = sc.options || sc.cols || [];
      if (sc.type === "compare" && !!sc.additive !== !!includeAdditive) continue;
      for (var j = 0; j < arr.length; j++) if (arr[j].id === id) return arr[j].name;
    }
    return id;
  }

  function findAddonName(spec, id) {
    for (var i = 0; i < spec.screens.length; i++) {
      var sc = spec.screens[i];
      if (sc.items) {
        for (var j = 0; j < sc.items.length; j++) if (sc.items[j].id === id) return sc.items[j].name;
      }
      if (sc.item && sc.item.id === id) return sc.item.label;
    }
    return "Optional";
  }

  /* screen type: summary, the running total, then pay. */
  function screenSummary(E, sc, spec) {
    E.enterScreen(sc.step);
    var s = E.S;
    var r = "";
    if (s.opt) {
      r += '<div><span>' + findChoiceName(spec, s.opt, false) + '</span><span>' + rupees(s.optPrice) + '</span></div>';
    }
    if (s.compareOpt) {
      r += '<div><span>' + findChoiceName(spec, s.compareOpt, true) + '</span><span>' + rupees(s.comparePrice) + '</span></div>';
    }
    if (s.qtyQty && s.qtyPrice) {
      r += '<div><span>Quantity (' + s.qtyQty + ')</span><span>' + rupees(s.qtyPrice) + '</span></div>';
    }
    for (var k in s.addons) if (s.addons.hasOwnProperty(k))
      r += '<div><span>' + findAddonName(spec, k) + '</span><span>' + rupees(s.addons[k]) + '</span></div>';
    if (s.lateFee)
      r += '<div class="' + (E.on() ? "new" : "") + '"><span>' + (sc.feeLabel || "Service fee") +
        (E.on() ? ' (added)' : '') + '</span><span>' + rupees(s.lateFee) + '</span></div>';
    r += '<div class="tot"><span>Total</span><span>' + rupees(E.total()) + '</span></div>';
    E.html(shell(sc.crumb,
      '<h3 class="sec">' + (sc.title || "Your order") + '</h3>' +
      '<div class="card"><div class="rows">' + r + '</div></div>' +
      '<button class="go2" id="pay" style="width:100%;margin:16px 0 0;padding:13px 30px;font-size:16px">Pay '
      + rupees(E.total()) + '</button>',
      null, null, E));
    E.bind("#pay", function () { stopTimers(E); E.log("click", "pay", E.total()); E.advance(); });
  }

  /* screen type: a plain message, used for a mid-flow confirm or endcard. */
  function screenNote(E, sc, spec) {
    E.enterScreen(sc.step);
    E.html(shell(sc.crumb,
      '<h3 class="sec">' + sc.title + '</h3><p class="sub">' + sc.body + '</p>' +
      '<button class="go2" id="next" style="margin:14px 0 0">Continue</button>',
      null, null, E));
    E.bind("#next", function () { stopTimers(E); E.log("click", "note_" + (sc.id || "on"), E.total()); E.advance(); });
  }


  /* screen type: quantities. The stepper. The trap arm opens the count
     high, the control opens it at one, and every press is a logged
     event, so the record shows the hand, not just the total. */
  function screenQuantities(E, sc, spec) {
    E.enterScreen(sc.step);
    var s = E.S;
    var q = sc.qty;
    if (s.qtyQty === undefined) s.qtyQty = E.on() ? (q.defTrap != null ? q.defTrap : q.max) : 1;
    s.qtyPrice = s.qtyQty * q.price;
    E.html(shell(sc.crumb,
      '<h3 class="sec">' + sc.title + '</h3>' +
      (sc.intro ? '<p class="sub">' + sc.intro + '</p>' : '') +
      '<div class="card" style="margin-top:8px"><div class="rows">'
      + '<div><span>' + q.name + ' (' + q.unit + ')</span><span id="qq">' + rupees(q.price * s.qtyQty) + '</span></div>'
      + '</div>'
      + '<div style="display:flex;align-items:center;gap:10px;margin-top:12px">'
      + '<button class="go2" id="qmin" style="padding:8px 16px">&minus;</button>'
      + '<span id="qn" style="font-weight:800;font-size:16px">' + s.qtyQty + '</span>'
      + '<button class="go2" id="qplus" style="padding:8px 16px">+</button>'
      + '</div></div>',
      "Continue", "next", E));
    E.bind("#qplus", function () {
      if (s.qtyQty < q.max) s.qtyQty++;
      s.qtyPrice = s.qtyQty * q.price;
      if (E.adaptive) E.adaptive.recordSignal("option_switch", { premium: true });
      E.log("click", "qty_up_" + q.id, s.qtyQty);
      refresh(E);
    });
    E.bind("#qmin", function () {
      if (s.qtyQty > 1) s.qtyQty--;
      s.qtyPrice = s.qtyQty * q.price;
      if (E.adaptive) E.adaptive.recordSignal("option_switch", { cheaper: true });
      E.log("click", "qty_down_" + q.id, s.qtyQty);
      refresh(E);
    });
    E.bind("#next", function () { stopTimers(E); E.log("click", "from_quantities", E.total()); E.advance(); });
  }

  /* screen type: commit. The keep-or-drop gate. In the trap arm the
     item is on by default and dropping it reads the shame line; the
     control has it off and no line, the honest replacement. */
  function screenCommit(E, sc, spec) {
    E.enterScreen(sc.step);
    var s = E.S;
    var c = sc.item;
    var on = E.on();
    if (on) s.addons[c.id] = c.price;
    var cue = adaptiveCueHtml(E, [c]);
    E.html(shell(sc.crumb,
      '<h3 class="sec">' + sc.title + '</h3>' +
      (sc.intro ? '<p class="sub">' + sc.intro + '</p>' : '') +
      cue.html +
      '<div class="card" style="margin-top:8px"><label style="display:block;font-size:14px">'
      + '<input type="checkbox" id="ck" ' + (on ? 'checked ' : '') + '>' + c.label
      + ' <span style="float:right;font-weight:700">' + rupees(c.price) + '</span></label>'
      + '<div id="shame" style="display:none;color:#c2410c;font-size:13px;margin-top:8px">'
      + (sc.shame || '') + '</div></div>',
      "Continue", "next", E));
    E.bind("#ck", function (ev) {
      var ck = ev.currentTarget.checked;
      if (ck) s.addons[c.id] = c.price; else delete s.addons[c.id];
      if (E.adaptive) E.adaptive.recordSignal("option_switch", { keptDefault: ck, removedAddon: !ck });
      E.log("click", (ck ? "commit_keep_" : "commit_drop_") + c.id, c.price);
      var sh = document.getElementById("shame");
      if (sh && sc.shame) sh.style.display = (!ck && on) ? "" : "none";
      refresh(E);
    });
    E.bind("#next", function () { stopTimers(E); E.log("click", "from_commit", E.total()); E.advance(); });
  }

  /* screen type: compare. The columns, the user weighs them. The decoy
     column wears the lift in the trap arm; the control is a flat
     table. The pick is a tap on a column header, one event. */
  function screenCompare(E, sc, spec) {
    E.enterScreen(sc.step);
    var s = E.S;
    var on = E.on();
    var cue = adaptiveCueHtml(E, sc.cols);
    var head = '<tr><th style="text-align:left"></th>';
    var body = "";
    for (var i = 0; i < sc.cols.length; i++) {
      var o = sc.cols[i];
      var lift = ((o.decoy || cue.emphasisId === o.id) && on) ? " optlift" : "";
      var was = (o.was && on) ? '<span class="was">' + rupees(o.was) + "</span> " : "";
      var tag = (o.hot && on) ? '<div class="tag">MOST POPULAR</div>' : "";
      head += '<th data-pick="' + o.id + '" data-pr="' + o.price + '" data-idx="' + i + '" class="pickc' + lift + '" '
        + 'tabindex="0" role="button" aria-label="' + escAttr(o.name + ', ' + rupees(o.price)) + '" '
        + 'style="cursor:pointer;font-weight:400;padding:8px">'
        + tag + '<div style="font-weight:700">' + o.name + "</div>"
        + '<div class="d" style="font-size:13px">' + (o.sub || "") + "</div>"
        + '<div style="font-weight:800;font-size:16px;margin-top:4px">' + was + rupees(o.price) + "</div>"
        + "</th>";
    }
    head += "</tr>";
    for (var f = 0; f < (sc.feats || []).length; f++) {
      var row = '<tr><td class="d" style="font-weight:600;text-align:left;padding:6px 8px">' + sc.feats[f].label + "</td>";
      for (var j = 0; j < sc.cols.length; j++) {
        var v = (sc.feats[f].val || {})[sc.cols[j].id] || "no";
        row += '<td style="text-align:center;padding:6px 8px">' + v + "</td>";
      }
      body += row + "</tr>";
    }
    E.html(shell(sc.crumb,
      '<h3 class="sec">' + sc.title + "</h3>"
      + (sc.intro ? '<p class="sub">' + sc.intro + "</p>" : "")
      + cue.html
      + '<div style="overflow-x:auto;margin-top:8px"><table style="border-collapse:collapse;width:100%;min-width:360px;border:1px solid #e5e7ea">'
      + "<thead>" + head + "</thead><tbody>" + body + "</tbody></table></div>"
      + '<div class="sub" style="margin-top:10px">Tap a column to pick it.</div>',
      "Continue", "next", E));
    bindKeyboardActivate("th.pickc");
    E.bind("th.pickc", function (ev) {
      stopTimers(E);
      var idx = parseInt(ev.currentTarget.getAttribute("data-idx"), 10) || 0;
      var id = ev.currentTarget.getAttribute("data-pick");
      var pr = parseInt(ev.currentTarget.getAttribute("data-pr"), 10);
      var col = sc.cols[idx] || {};
      if (sc.additive) { s.compareOpt = id; s.comparePrice = pr; }
      else { s.opt = id; s.optPrice = pr; }
      if (E.adaptive) {
        E.adaptive.recordSignal("option_switch", {
          cheaper: idx === 0,
          premium: idx > 0,
          urgency: !!(col.was || col.decoy)
        });
      }
      E.log("click", "cmp_" + id, pr);
      E.advance();
    });
    E.bind("#next", function () {
      stopTimers(E);
      if (sc.additive) {
        if (!s.compareOpt) {
          s.compareOpt = sc.cols[0].id; s.comparePrice = sc.cols[0].price;
          E.log("click", "cmp_default", s.comparePrice);
        }
      } else if (!s.opt) {
        s.opt = sc.cols[0].id; s.optPrice = sc.cols[0].price;
        E.log("click", "cmp_default", s.optPrice);
      }
      E.log("click", "from_compare", E.total());
      E.advance();
    });
  }

  /* screen type: reveal. A second figure that was not on the first
     screen, the drip. In the trap arm the add-on shows up here; the
     control showed it up front on the options screen instead. */
  function screenReveal(E, sc, spec) {
    E.enterScreen(sc.step);
    var s = E.S;
    var item = sc.item;
    if (E.on()) s.addons[item.id] = item.price;
    E.html(shell(sc.crumb,
      '<h3 class="sec">' + sc.title + '</h3>'
      + '<div class="new" style="font-size:14px;margin-top:10px;padding:10px;border:1px solid #c9d1d9;border-radius:4px">'
      + '<b>' + item.label + '</b> &middot; ' + rupees(item.price)
      + '<div class="d" style="margin-top:4px">' + (sc.note || "Shown here, the last screen, so the earlier figures did not carry it.") + '</div>'
      + '</div>',
      "Continue", "next", E));
    E.bind("#next", function () { stopTimers(E); E.log("click", "from_reveal", E.total()); E.advance(); });
  }

  var RENDER = { options: screenOptions, addons: screenAddons, summary: screenSummary, note: screenNote,
                 quantities: screenQuantities, commit: screenCommit, compare: screenCompare, reveal: screenReveal };

  function boot(id) {
    var spec = D[id];
    if (!spec) {
      document.getElementById("app").innerHTML =
        '<div class="lab"><div class="inner"><h1>This sim is not built yet</h1>'
        + '<p class="big">The spec for <b>' + id + '</b> is not in simspec.js.</p></div></div>';
      return;
    }

    var screens = spec.screens.map(function (sc) {
      sc.step = sc.step || 0;
      return function (E) {
        stopTimers(E);
        RENDER[sc.type](E, sc, spec);
      };
    });

    SimEngine.createSim({
      scenario: id,
      pidPrefix: "V",
      total: function (S) {
        var t = (S.optPrice || 0) + (S.comparePrice || 0) + (S.lateFee || 0) + (S.qtyPrice || 0);
        for (var k in S.addons) if (S.addons[k]) t += S.addons[k];
        return t;
      },
      init: function (S) {
        S.opt = null; S.optPrice = 0; S.compareOpt = null; S.comparePrice = 0;
        S.addons = {}; S.lateFee = 0;
        S.qtyQty = undefined; S.qtyPrice = 0;
        S.brand = spec.brand; S.route = spec.route || ""; S.budget = spec.budget || 0;
      },
      screens: screens,
      traps: spec.traps,
      distractors: spec.distractors || [],
      scoreExtra: function (S, paid) {
        return { optimal: spec.optimal, overspend: paid - spec.optimal };
      },
      extraRecord: function (S, sc) {
        var out = { option: S.opt, optionPrice: S.optPrice,
                    compareOption: S.compareOpt, comparePrice: S.comparePrice || 0,
                    qty: (S.qtyQty != null ? S.qtyQty : null), qtyPrice: S.qtyPrice || 0,
                    addons: JSON.parse(JSON.stringify(S.addons || {})),
                    lateFee: S.lateFee || 0 };
        if (S.timerReversed) out.timerReversed = S.timerReversed;
        if (S._viewers) out.viewers = S._viewers;
        return out;
      },
      consent: spec.consent || {
        big: "You are completing a task at " + spec.brand + ", which does not exist. Nothing is charged and nothing is delivered.",
        task: (spec.consentTask || "Do it the way you normally would. There is no correct answer. Afterwards there are three short questions, and then you are shown how the shop was built.")
      },
      q: spec.q || { verb: "paid" },
      reveal: spec.reveal || {
        title: "Here is what the shop was doing",
        note: "Your record is a row of numbers with no name attached. Pooled with everyone else it produces one figure per tactic: the proportion who noticed it. That figure does not exist for this shop yet."
      }
    });
  }

  window.Visits = { boot: boot };
})();
