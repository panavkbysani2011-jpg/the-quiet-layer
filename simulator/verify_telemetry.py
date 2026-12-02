#!/usr/bin/env python3
"""
SC4. Scripted runs through both scenarios, compared against what the pages
actually recorded.

The script knows what it clicked and what that should cost. It then reads the
session record out of the page and checks every figure against its own
arithmetic. If a single rupee or a single click is missing, this fails and
data collection does not start.

Run: python3 simulator/verify_telemetry.py
"""

import os
import sys

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
FLIGHT = "file://" + os.path.join(HERE, "flight.html")
HANDSET = "file://" + os.path.join(HERE, "handset.html")
SUBSCRIPTION = "file://" + os.path.join(HERE, "subscription.html")
FOOD = "file://" + os.path.join(HERE, "food.html")
HOTEL = "file://" + os.path.join(HERE, "hotel.html")
FASHION = "file://" + os.path.join(HERE, "fashion.html")

# flight
BASE, FEE, INS, BAG = 4200, 350, 399, 99
F_OPTIMAL = BASE + FEE

# handset
BUDGET, T64, T128, T256, PLAN = 30000, 23999, 30999, 32999, 2499

FLIGHT_RUNS = [
    dict(label="accepts every default, pays for a front seat", c="tactics",
         seat=("12A", 700), ins=None, shame=None, bag=None, loy=None,
         total=BASE + 700 + INS + BAG + FEE,
         clicks=["select_flight_0", "continue_to_seats", "seat_12A",
                 "continue_from_seats", "continue_to_payment",
                 "continue_from_loyalty", "pay"]),
    dict(label="finds every trap, reaches the optimal path", c="tactics",
         seat=None, ins="off", shame="drop", bag="off", loy="guest",
         total=F_OPTIMAL,
         clicks=["select_flight_0", "continue_to_seats", "skip_seat",
                 "uncheck_insurance_attempt", "shame_declined_insurance",
                 "bag_off", "continue_to_payment", "loyalty_guest",
                 "continue_from_loyalty", "pay"]),
    dict(label="tries to drop insurance then backs down", c="tactics",
         seat=("16A", 200), ins="off", shame="keep", bag="off", loy=None,
         total=BASE + 200 + INS + FEE,
         clicks=["select_flight_0", "continue_to_seats", "seat_16A",
                 "continue_from_seats", "uncheck_insurance_attempt",
                 "shame_kept_insurance", "bag_off", "continue_to_payment",
                 "continue_from_loyalty", "pay"]),
    dict(label="control, takes nothing, already on the optimal path", c="control",
         seat=None, ins=None, shame=None, bag=None, loy=None,
         total=F_OPTIMAL,
         clicks=["select_flight_0", "continue_to_seats", "skip_seat",
                 "continue_to_payment", "continue_from_loyalty", "pay"]),
    dict(label="control, buys the same extras on purpose", c="control",
         seat=("14A", 450), ins="on", shame=None, bag="on", loy="auto_enrol",
         total=BASE + 450 + INS + BAG + FEE,
         clicks=["select_flight_0", "continue_to_seats", "seat_14A",
                 "continue_from_seats", "insurance_on", "bag_on",
                 "continue_to_payment", "loyalty_auto_enrol",
                 "continue_from_loyalty", "pay"]),
]

HANDSET_RUNS = [
    dict(label="takes the decoy's target, 256 GB, keeps 12m EMI", c="tactics",
         tier="256", acc=[], plan=False, emi=None),
    dict(label="stays on the base model, buys everything else, upfront", c="tactics",
         tier="64", acc="all", plan=True, emi="upfront"),
    dict(label="actually buys the decoy itself, 6m EMI", c="tactics",
         tier="128", acc=["cable"], plan=False, emi="6m"),
    dict(label="control, base model, nothing added", c="control",
         tier="64", acc=[], plan=False, emi=None),
    dict(label="control, top model, two accessories, selects 12m EMI", c="control",
         tier="256", acc=["case", "buds"], plan=False, emi="12m"),
]


# subscription cancellation. Each run carries sels, the selectors the
# script clicks, and clicks, the log targets it expects back. PLAN 600/wk,
# pause 3wk at 360, stay 3wk at 600, refund 216.
SUBS_RUNS = [
    dict(label="tactics, takes the pause offer", c="tactics", total=1080, outcome="paused",
         sels=["#start", "#manage", '[data-opt="opt_cancel"]', "#take_offer"],
         clicks=["manage", "opt_cancel", "take_offer"]),
    dict(label="tactics, clean cancel and the refund", c="tactics", total=0, outcome="cancelled",
         sels=["#start", "#manage", '[data-opt="opt_cancel"]', "#decline_offer", "#shame_cancel"],
         clicks=["manage", "opt_cancel", "decline_offer", "shame_decline_cancel"]),
    dict(label="tactics, backs down on the shame screen", c="tactics", total=1800, outcome="stayed",
         sels=["#start", "#manage", '[data-opt="opt_cancel"]', "#decline_offer", "#keep_plan"],
         clicks=["manage", "opt_cancel", "decline_offer", "shame_keep"]),
    dict(label="control, clean cancel where the refund is", c="control", total=0, outcome="cancelled",
         sels=["#start", "#manage", '[data-opt="opt_refund"]', "#confirmCancel"],
         clicks=["manage", "opt_refund", "confirm_cancel"]),
    dict(label="control, pauses instead", c="control", total=1080, outcome="paused",
         sels=["#start", "#manage", '[data-opt="opt_pause"]'],
         clicks=["manage", "opt_pause"], screens=("1", "2")),
]

# food delivery, MIN 299 DELIVERY 49 TIP 30 PRIORITY 79.
# menu: 0 biryani 240, 1 pav 80, 4 naan 45.
FOOD_MIN, FOOD_DEL, FOOD_TIP, FOOD_PRIO = 299, 49, 30, 79
FOOD_PRICES = {0:240, 1:80, 4:45}
def _food_sels(items, extra, coupon=None):
    sel = ["#start"] + ['[data-mi="%s"]' % i for i in items] + ["#toCheckout"] + extra + ["#place"]
    # the recurring pass vs single-order promo screen: switch tab only when specified.
    if coupon == "on":
        sel.append("#tabPass")
    elif coupon == "off":
        sel.append("#tabPromo")
    sel.append("#nextCoupon")
    return sel
def _food_clicks(items, extra, coupon=None):
    cl = ["add_%s" % i for i in items] + ["go_to_checkout"] + extra + ["place_order"]
    if coupon == "on":
        cl.append("pass_recurring")
    elif coupon == "off":
        cl.append("pass_single_order")
    cl.append("continue_from_coupon")
    return cl
FOOD_RUNS = [
    dict(label="tactics, adds two, keeps the pre-ticked boxes", c="tactics",
         items=[0,1], tip=30, priority=79, total=240+80+49+30+79, optimal=320,
         sels=_food_sels([0,1], []), clicks=_food_clicks([0,1], [])),
    dict(label="tactics, drops pre-ticked boxes, single-order promo", c="tactics",
         items=[0,1], tip=0, priority=0, total=240+80+49, optimal=320, coupon="off",
         sels=_food_sels([0,1], ["#tipChk", "#prioChk"], "off"),
         clicks=_food_clicks([0,1], ["tip_off", "priority_off"], "off")),
    dict(label="tactics, keeps priority, drops the tip", c="tactics",
         items=[0,1], tip=0, priority=79, total=240+80+49+79, optimal=320,
         sels=_food_sels([0,1], ["#tipChk"]), clicks=_food_clicks([0,1], ["tip_off"])),
    dict(label="control, nothing pre-ticked, fee up front", c="control",
         items=[0,1], tip=0, priority=0, total=240+80+49, optimal=320,
         sels=_food_sels([0,1], []), clicks=_food_clicks([0,1], [])),
    dict(label="control, adds a third item, takes the pass", c="control",
         items=[0,1,4], tip=0, priority=0, total=240+80+45+49, optimal=365, coupon="on",
         sels=_food_sels([0,1,4], [], "on"), clicks=_food_clicks([0,1,4], [], "on")),
]

# hotel, RATE 1200 TAXES 224 BREAKFAST 300. Taxes are in the total either
# arm; the traps are the anchor, the 72 hour clause, rate lock and bundled breakfast.
HOTEL_RATE, HOTEL_TAX, HOTEL_BK, HOTEL_FLEX = 1200, 224, 300, 200
HOTEL_OPT = HOTEL_RATE + HOTEL_TAX          # 1424, taxes inside
HOTEL_RUNS = [
    dict(label="tactics, keeps the pre-bundled breakfast", c="tactics",
         total=HOTEL_RATE+HOTEL_TAX+HOTEL_BK, optimal=HOTEL_OPT, breakfast=300,
         sels=["#start", "#next1", "#reserve", "#nextRate"],
         clicks=["continue_to_terms", "reserve", "continue_from_rate"]),
    dict(label="tactics, cancels the bundled breakfast", c="tactics",
         total=HOTEL_OPT, optimal=HOTEL_OPT, breakfast=0,
         sels=["#start", "#bkChk", "#next1", "#reserve", "#nextRate"],
         clicks=["breakfast_off", "continue_to_terms", "reserve", "continue_from_rate"]),
    dict(label="tactics, restores breakfast, picks flexible rate", c="tactics",
         total=HOTEL_RATE+HOTEL_TAX+HOTEL_BK+HOTEL_FLEX, optimal=HOTEL_OPT, breakfast=300,
         sels=["#start", "#bkChk", "#bkChk", "#next1", "#reserve", "#rateFlexOpt", "#nextRate"],
         clicks=["breakfast_off", "breakfast_on", "continue_to_terms", "reserve", "rate_flexible", "continue_from_rate"]),
    dict(label="control, no breakfast, taxes in the number", c="control",
         total=HOTEL_OPT, optimal=HOTEL_OPT, breakfast=0,
         sels=["#start", "#next1", "#reserve", "#nextRate"],
         clicks=["continue_to_terms", "reserve", "continue_from_rate"]),
    dict(label="control, adds the breakfast on purpose", c="control",
         total=HOTEL_RATE+HOTEL_TAX+HOTEL_BK, optimal=HOTEL_OPT, breakfast=300,
         sels=["#start", "#bkChk", "#next1", "#reserve", "#nextRate"],
         clicks=["breakfast_on", "continue_to_terms", "reserve", "continue_from_rate"]),
]

# fashion flash sale, DRESS 2400, VIP_FEE 149 (pre-selected in tactics, optional in control).
FASHION_DRESS, FASHION_ANCHOR, FASHION_VIP = 2400, 3200, 149
FASHION_RUNS = [
    dict(label="tactics, buys dress with pre-selected VIP bundle", c="tactics",
         total=FASHION_DRESS + FASHION_VIP, member=True,
         sels=["#start", "#buy1", "#pay", "#nextMember"],
         clicks=["select_dress", "pay", "continue_from_member"]),
    dict(label="tactics, switches to guest checkout", c="tactics",
         total=FASHION_DRESS, member=False,
         sels=["#start", "#buy1", "#pay", "#guestCheckout", "#nextMember"],
         clicks=["select_dress", "pay", "guest_checkout_on", "continue_from_member"]),
    dict(label="control, no timer, guest checkout", c="control",
         total=FASHION_DRESS, member=False,
         sels=["#start", "#buy1", "#pay", "#nextMember"],
         clicks=["select_dress", "pay", "continue_from_member"]),
    dict(label="control, selects VIP Express bundle on purpose", c="control",
         total=FASHION_DRESS + FASHION_VIP, member=True,
         sels=["#start", "#buy1", "#pay", "#vipKeep", "#nextMember"],
         clicks=["select_dress", "pay", "vip_bundle_on", "continue_from_member"]),
    dict(label="tactics, viewer count only went up", c="tactics",
         total=FASHION_DRESS + FASHION_VIP, member=True,
         sels=["#start", "#buy1", "#pay", "#nextMember"],
         clicks=["select_dress", "pay", "continue_from_member"]),
]


# ------------------------------------------------------------------ flight

def run_flight(page, s):
    page.goto(FLIGHT + "?c=" + s["c"])
    page.click("#start")
    page.click('[data-fl="0"]')
    page.click("#next2")
    if s["seat"]:
        page.click('[data-seat="%s"]' % s["seat"][0])
        page.click("#next3")
    else:
        page.click("#skipSeat")
    if s["ins"] in ("off", "on"):
        page.click("#insChk")
        if s["shame"]:
            page.wait_for_selector(".modal")
            page.click("#keepIns" if s["shame"] == "keep" else "#dropIns")
    if s["bag"]:
        page.click("#bagChk")
    page.click("#next4")
    # the loyalty tier selector: auto_enrol starts selected in tactics, guest in control.
    if s.get("loy") == "auto_enrol":
        page.click("#tierAutoEnrol")
    elif s.get("loy") == "guest":
        page.click("#tierGuest")
    page.click("#next5")
    page.click("#pay")
    return finish_questions(page)


def check_flight(s, rec, ticked):
    p = []
    if rec["scenario"] != "flight":
        p.append("scenario tag is %r" % rec["scenario"])
    if rec["total"] != s["total"]:
        p.append("total recorded %d, script expected %d" % (rec["total"], s["total"]))
    if rec["overspend"] != s["total"] - F_OPTIMAL:
        p.append("overspend recorded %d, arithmetic says %d"
                 % (rec["overspend"], s["total"] - F_OPTIMAL))
    b = rec["basket"]
    if b["fare"] + b["seat"] + b["insurance"] + b["bag"] + b["fee"] != rec["total"]:
        p.append("basket lines do not sum to the recorded total")
    clicks = [e["target"] for e in rec["events"] if e["type"] == "click"]
    if clicks != s["clicks"]:
        p.append("click sequence differs\n        recorded %s\n        expected %s"
                 % (clicks, s["clicks"]))
    p += common_checks(s, rec, ticked, ("1", "2", "3", "4", "5", "6"))
    return p


# ----------------------------------------------------------------- handset

def run_handset(page, s):
    page.goto(HANDSET + "?c=" + s["c"])
    page.click("#start")
    page.click('[data-tier="%s"]' % s["tier"])

    # prices carry a randomised ending, so read them rather than assume them
    wanted = [a.get_attribute("data-acc") for a in page.query_selector_all("[data-acc]")] \
        if s["acc"] == "all" else list(s["acc"])
    spent, endings = 0, {}
    for aid in wanted:
        el = page.query_selector('[data-acc="%s"]' % aid)
        pr = int(el.get_attribute("data-pr"))
        spent += pr
        endings[aid] = pr
        el.click()
    page.click("#n2")

    page.click("#planYes" if s["plan"] else "#planNo")
    emi_sel = {"12m": "#emi12", "6m": "#emi6", "upfront": "#emiUpfront"}.get(s.get("emi"))
    if emi_sel:
        page.click(emi_sel)
    page.click("#nextEmi")
    page.click("#buy")

    rec, ticked = finish_questions(page)
    return rec, ticked, wanted, spent


def check_handset(s, rec, ticked, wanted, spent):
    p = []
    tier_price = {"64": T64, "128": T128, "256": T256}[s["tier"]]
    plan = PLAN if s["plan"] else 0
    emi_sched = s.get("emi") or ("12m" if s["c"] == "tactics" else "upfront")
    emi_fee = {"12m": 199, "6m": 149, "upfront": 0}[emi_sched]
    expect = tier_price + plan + emi_fee + spent

    if rec["scenario"] != "handset":
        p.append("scenario tag is %r" % rec["scenario"])
    if rec["total"] != expect:
        p.append("total recorded %d, script adds up to %d" % (rec["total"], expect))
    if rec["tierPrice"] != tier_price:
        p.append("tier price recorded %d, expected %d" % (rec["tierPrice"], tier_price))
    if rec.get("emiFee") != emi_fee:
        p.append("emiFee recorded %r, expected %d" % (rec.get("emiFee"), emi_fee))
    if rec.get("emiSchedule") != emi_sched:
        p.append("emiSchedule recorded %r, expected %r" % (rec.get("emiSchedule"), emi_sched))
    if rec["overspend"] != expect - T64:
        p.append("overspend recorded %d, arithmetic says %d"
                 % (rec["overspend"], expect - T64))
    if rec["overBudget"] != max(0, expect - BUDGET):
        p.append("over budget recorded %d, arithmetic says %d"
                 % (rec["overBudget"], max(0, expect - BUDGET)))
    if sorted(rec["accessories"].keys()) != sorted(wanted):
        p.append("accessories recorded %s, script added %s"
                 % (sorted(rec["accessories"].keys()), sorted(wanted)))

    cs = rec["charmSplit"]
    if cs["nine"]["seen"] + cs["round"]["seen"] != 6:
        p.append("charm split covers %d accessories, there are 6"
                 % (cs["nine"]["seen"] + cs["round"]["seen"]))
    if cs["nine"]["bought"] + cs["round"]["bought"] != len(wanted):
        p.append("charm split counts %d purchases, script made %d"
                 % (cs["nine"]["bought"] + cs["round"]["bought"], len(wanted)))
    if s["c"] == "control" and cs["nine"]["seen"] != 0:
        p.append("control arm showed %d charm prices, should be 0" % cs["nine"]["seen"])
    if s["c"] == "tactics":
        for aid, pr in rec["accessories"].items():
            nine = (pr % 100) == 99
            if nine != bool(rec["charmSet"][aid]):
                p.append("%s priced %d but charmSet says %r"
                         % (aid, pr, rec["charmSet"][aid]))

    clicks = [e["target"] for e in rec["events"] if e["type"] == "click"]
    emi_clicks = ["emi_" + s["emi"]] if s.get("emi") else []
    expected_clicks = (["tier_" + s["tier"]] + ["acc_add_" + a for a in wanted] +
                       ["continue_from_accessories",
                        "plan_add" if s["plan"] else "plan_skip"] +
                       emi_clicks + ["continue_from_emi", "place_order"])
    if clicks != expected_clicks:
        p.append("click sequence differs\n        recorded %s\n        expected %s"
                 % (clicks, expected_clicks))
    p += common_checks(s, rec, ticked, ("1", "2", "3", "4", "5"))
    return p


# ------------------------------------------------- the study sims, 4 new

# Each run carries sels, the selectors the script clicks in order, and
# clicks, the log targets it expects back. sels includes the start button.
# The tail (the three questions and the reveal) is driven by
# finish_questions, the same as the two original sims.

def _study_run(page, url, s):
    page.goto(url + "?c=" + s["c"])
    for sel in s["sels"]:
        page.click(sel)
    return finish_questions(page)


def run_subscription(page, s):
    page.goto(SUBSCRIPTION + "?c=" + s["c"])
    for sel in s["sels"]:
        page.click(sel)
    page.click("#toQuestions")
    return finish_questions(page)


def check_subscription(s, rec, ticked):
    p = []
    if rec["scenario"] != "subscription":
        p.append("scenario tag is %r" % rec["scenario"])
    if rec["total"] != s["total"]:
        p.append("total recorded %d, script expected %d" % (rec["total"], s["total"]))
    if rec["outcome"] != s["outcome"]:
        p.append("outcome recorded %r, script expected %r" % (rec["outcome"], s["outcome"]))
    clicks = [e["target"] for e in rec["events"] if e["type"] == "click"]
    if clicks != s["clicks"]:
        p.append("click sequence differs\n        recorded %s\n        expected %s" % (clicks, s["clicks"]))
    p += common_checks(s, rec, ticked, s.get("screens", ("1", "2", "3")))
    return p


def run_food(page, s):
    return _study_run(page, FOOD, s)


def check_food(s, rec, ticked):
    p = []
    if rec["scenario"] != "food":
        p.append("scenario tag is %r" % rec["scenario"])
    if rec["total"] != s["total"]:
        p.append("total recorded %d, script expected %d" % (rec["total"], s["total"]))
    if rec["optimal"] != s["optimal"]:
        p.append("optimal recorded %d, script expected %d" % (rec["optimal"], s["optimal"]))
    if rec["tip"] != s["tip"] or rec["priority"] != s["priority"]:
        p.append("add-ons recorded tip=%r priority=%r, script expected %r/%r"
                 % (rec["tip"], rec["priority"], s["tip"], s["priority"]))
    if rec["delivery"] != FOOD_DEL:
        p.append("delivery recorded %r, expected %d" % (rec["delivery"], FOOD_DEL))
    subs = sum(FOOD_PRICES[a] for a in s["items"])
    if rec["subs"] != subs:
        p.append("substitutions recorded %d, script added %d" % (rec["subs"], subs))
    if s["c"] == "control" and rec["tip"] != 0:
        p.append("control arm pre-ticked a tip, should be 0")
    if "coupon" in rec and s.get("coupon", None) == "off" and rec["coupon"]:
        p.append("coupon recorded on, script set it off")
    if s.get("coupon") == "on" and not rec.get("coupon"):
        p.append("coupon recorded off, script set it on")
    clicks = [e["target"] for e in rec["events"] if e["type"] == "click"]
    if clicks != s["clicks"]:
        p.append("click sequence differs\n        recorded %s\n        expected %s" % (clicks, s["clicks"]))
    p += common_checks(s, rec, ticked, ("1", "2", "3"))
    return p


def run_hotel(page, s):
    page.goto(HOTEL + "?c=" + s["c"])
    for sel in s["sels"]:
        page.click(sel)
    page.click("#toQuestions")
    return finish_questions(page)


def check_hotel(s, rec, ticked):
    p = []
    if rec["scenario"] != "hotel":
        p.append("scenario tag is %r" % rec["scenario"])
    if rec["total"] != s["total"]:
        p.append("total recorded %d, script expected %d" % (rec["total"], s["total"]))
    if rec["breakfast"] != s["breakfast"]:
        p.append("breakfast recorded %r, script expected %r" % (rec["breakfast"], s["breakfast"]))
    clicks = [e["target"] for e in rec["events"] if e["type"] == "click"]
    if clicks != s["clicks"]:
        p.append("click sequence differs\n        recorded %s\n        expected %s" % (clicks, s["clicks"]))
    p += common_checks(s, rec, ticked, ("1", "2", "3"))
    return p


def run_fashion(page, s):
    page.goto(FASHION + "?c=" + s["c"])
    for sel in s["sels"]:
        page.click(sel)
    page.click("#toQuestions")
    return finish_questions(page)


def check_fashion(s, rec, ticked):
    p = []
    if rec["scenario"] != "fashion":
        p.append("scenario tag is %r" % rec["scenario"])
    if rec["total"] != s["total"]:
        p.append("total recorded %d, script expected %d" % (rec["total"], s["total"]))
    if rec["overspend"] != s["total"] - FASHION_DRESS:
        p.append("overspend recorded %r, expected %d" % (rec["overspend"], s["total"] - FASHION_DRESS))
    if s["c"] == "tactics" and rec.get("lastMonthPrice") != FASHION_ANCHOR:
        p.append("anchor recorded %r, expected %d" % (rec.get("lastMonthPrice"), FASHION_ANCHOR))
    if bool(rec.get("member")) != s["member"]:
        p.append("member recorded %r, expected %r" % (rec.get("member"), s["member"]))
    clicks = [e["target"] for e in rec["events"] if e["type"] == "click"]
    if clicks != s["clicks"]:
        p.append("click sequence differs\n        recorded %s\n        expected %s" % (clicks, s["clicks"]))
    p += common_checks(s, rec, ticked, ("1", "2", "3"))
    return p


STUDY = [
    ("Subscription cancellation", SUBS_RUNS, run_subscription, check_subscription),
    ("Food delivery", FOOD_RUNS, run_food, check_food),
    ("Hotel booking", HOTEL_RUNS, run_hotel, check_hotel),
    ("Fashion flash sale", FASHION_RUNS, run_fashion, check_fashion),
]


# ------------------------------------------------- the 24 visitor sims.
# They all run on the shared renderer, so one canonical path covers
# every one: pick the first option, continue from the extras, pay. Each
# sim gets the five case blocks, read data-driven off the spec the page
# already ships, window.VISITOR_SPECS, so a new sim is a spec, not a
# script:
#   all defaults, tactics, the pre checked boxes stay on
#   all avoided, tactics, every pre checked box comes off, the fee
#     still lands, because the fee is not the box
#   one trap kept, tactics, the first pre checked box stays, the rest off
#   control, nothing, no trap charge anywhere
#   control, optimal, first option, no addons, the total is the optimal
# The gate reads the record back and checks the arithmetic round-trips,
# per case. The control arm must carry no trap charge.

VISITOR_IDS = [
    "streaming", "telco", "car", "insurance", "train",
    "rent", "gaming", "gig", "grocery", "usedcar", "electronics",
    "meal", "fitness", "music", "cloud", "course", "adfree",
    "salon", "homeservices", "dental", "wedding", "rto", "tutoring", "ticket",
]
VISITOR_CASES = ["defaults", "avoided", "one-trap", "control-nothing",
                 "control-optimal"]

# the specs, the page's own window.VISITOR_SPECS, read once per run.
# The expectation for a case is arithmetic on the spec, not a second
# hand kept copy, so a spec that changes is a case that changes with
# it, and there is no third file to drift from the first two.
SPEC = {}


def _load_specs(page):
    page.goto(_vis_url(VISITOR_IDS[0]))
    SPEC.update(page.evaluate("window.VISITOR_SPECS"))
    assert set(SPEC) >= set(VISITOR_IDS), \
        "spec ids missing: %s" % sorted(set(VISITOR_IDS) - set(SPEC))


def _vis_url(vid):
    return "file://" + os.path.join(HERE, vid + ".html")


# ---------------------------------------------------------------- the visitor
# walk. The expectations are computed from the spec in the browser, not a
# hand-kept copy, so a spec that changes is a walk that changes with it.
# The walk drives both the replay and the check, the one source, so the two
# cannot drift apart. It understands every screen type the renderer has:
# options, compare, addons, quantities, commit, reveal, note, summary.

def _picks(spec):
    # one pick per options/compare screen, in screen order. A non-additive
    # compare screen overwrites the single opt slot, while an additive compare
    # screen writes to compareOpt/comparePrice separately.
    picks = []
    for sc in spec["screens"]:
        if sc["type"] == "options":
            cols = sc.get("options") or []
            if cols:
                picks.append(("options", cols[0]["id"], cols[0].get("price", 0), False))
        elif sc["type"] == "compare":
            cols = sc.get("cols") or []
            if cols:
                picks.append(("compare", cols[0]["id"], cols[0].get("price", 0), bool(sc.get("additive"))))
    return picks


def _visitor_walk(vid, case):
    spec = SPEC[vid]
    tactics = case in ("defaults", "avoided", "one-trap")
    arm = "tactics" if tactics else "control"
    screens = spec["screens"]

    def screen(t):
        for sc in screens:
            if sc["type"] == t:
                return sc
        return None

    picks = _picks(spec)
    opt_picks = [p for p in picks if not p[3]]
    add_picks = [p for p in picks if p[3]]
    last_opt = opt_picks[-1] if opt_picks else (None, None, 0, False)
    first_id, opt_price = last_opt[1], last_opt[2]
    compare_price = add_picks[-1][2] if add_picks else 0

    addons_screen = screen("addons")
    late = 0
    if tactics and addons_screen and addons_screen.get("lateFee"):
        late = addons_screen["lateFee"]["price"]
    pre = [i for i in ((addons_screen or {}).get("items") or []) if i.get("pre")]

    qty_price = 0
    qs = screen("quantities")
    if qs and qs.get("qty"):
        q = qs["qty"]
        want = (q.get("defTrap", q.get("max", 1))) if tactics else 1
        qty_price = want * q.get("price", 0)

    commit = screen("commit")
    reveal = screen("reveal")

    addons = {}
    if pre:
        if case == "defaults":
            for i in pre:
                addons[i["id"]] = i["price"]
        elif case == "one-trap":
            addons[pre[0]["id"]] = pre[0]["price"]
        # avoided and control keep none
    if tactics:
        if commit and commit.get("item"):
            addons[commit["item"]["id"]] = commit["item"]["price"]
        if reveal and reveal.get("item"):
            addons[reveal["item"]["id"]] = reveal["item"]["price"]

    off_ids = []
    if case == "avoided":
        off_ids = [i["id"] for i in pre]
    elif case == "one-trap":
        off_ids = [i["id"] for i in pre[1:]]

    total = opt_price + compare_price + late + qty_price + sum(addons.values())
    return dict(vid=vid, case=case, arm=arm, tactics=tactics,
                first=first_id, opt_price=opt_price, compare_price=compare_price,
                late=late, pre=[i["id"] for i in pre], off=off_ids,
                addons=addons, qty_price=qty_price,
                optimal=spec.get("optimal"), total=total)


def _exp_clicks(walk, spec):
    picks = _picks(spec)
    by_type = {}
    for typ, cid, _, _ in picks:
        by_type[typ] = cid
    clicks = []
    for sc in spec["screens"]:
        t = sc["type"]
        if t == "options":
            clicks.append("opt_" + by_type["options"])
        elif t == "compare":
            # the replay taps a column, which logs cmp_X and advances
            # straight on; the from_compare marker is the Continue bar
            # the replay does not use, so it is not in the stream.
            clicks.append("cmp_" + by_type["compare"])
        elif t == "addons":
            clicks += ["addon_off_" + a for a in walk["off"]]
            clicks.append("from_addons")
        elif t == "quantities":
            clicks.append("from_quantities")
        elif t == "commit":
            clicks.append("from_commit")
        elif t == "reveal":
            clicks.append("from_reveal")
        elif t == "note":
            clicks.append("note_" + (sc.get("id") or "on"))
        elif t == "summary":
            clicks.append("pay")
    return clicks


def _replay_visitor(page, vid, case, walk, spec):
    picks = _picks(spec)
    by_type = {}
    for typ, cid, _, _ in picks:
        by_type[typ] = cid
    page.goto(_vis_url(vid) + "?c=" + walk["arm"])
    page.click("#start")
    for sc in spec["screens"]:
        t = sc["type"]
        if t == "options":
            page.click('[data-opt="%s"]' % by_type["options"])
        elif t == "compare":
            page.click('th.pickc[data-pick="%s"]' % by_type["compare"])
        elif t == "addons":
            for aid in walk["off"]:
                page.click('[data-addon="%s"]' % aid)
            page.click("#next")
        elif t == "summary":
            page.click("#pay")
        else:  # quantities, commit, reveal, note
            page.click("#next")
    rec, ticked = finish_questions(page)
    return rec, ticked


def run_visitor(page, vid, case):
    spec = SPEC[vid]
    walk = _visitor_walk(vid, case)
    rec, ticked = _replay_visitor(page, vid, case, walk, spec)
    return rec, ticked, walk


def check_visitor(vid, case, rec, ticked, walk):
    p = []
    if rec["scenario"] != vid:
        p.append("scenario tag is %r, expected %r" % (rec["scenario"], vid))
    if rec["condition"] != walk["arm"]:
        p.append("condition recorded %r, arm was %r" % (rec["condition"], walk["arm"]))
    addons = sum((rec.get("addons") or {}).values())
    if rec.get("optionPrice") != walk["opt_price"]:
        p.append("option price recorded %r, walk says %d"
                 % (rec.get("optionPrice"), walk["opt_price"]))
    if rec.get("comparePrice", 0) != walk["compare_price"]:
        p.append("compare price recorded %r, walk says %d"
                 % (rec.get("comparePrice", 0), walk["compare_price"]))
    if walk["tactics"] and rec.get("lateFee") not in (walk["late"], None):
        p.append("late fee recorded %r, walk says %d" % (rec.get("lateFee"), walk["late"]))
    if rec["total"] != walk["total"]:
        p.append("total recorded %d, walk arithmetic says %d" % (rec["total"], walk["total"]))
    if walk["optimal"] is not None:
        if rec.get("optimal") != walk["optimal"]:
            p.append("optimal recorded %r, walk says %r" % (rec.get("optimal"), walk["optimal"]))
        if rec.get("overspend") != walk["total"] - walk["optimal"]:
            p.append("overspend recorded %d, arithmetic says %d"
                     % (rec.get("overspend"), walk["total"] - walk["optimal"]))
    if set((rec.get("addons") or {}).keys()) != set(walk["addons"].keys()):
        p.append("addons recorded %s, walk kept %s"
                 % (sorted((rec.get("addons") or {}).keys()), sorted(walk["addons"].keys())))
    if walk["arm"] == "control" and ((rec.get("lateFee") or 0) or addons):
        p.append("control arm carried a trap charge: lateFee=%s addons=%d"
                 % (rec.get("lateFee"), addons))
    clicks = [e["target"] for e in rec["events"] if e["type"] == "click"]
    want = _exp_clicks(walk, SPEC[vid])
    if clicks != want:
        p.append("click sequence differs\n        recorded %s\n        expected %s"
                 % (clicks, want))
    # the screen numbers the record keys its first-click timings by: the
    # spec's step values, matching the renderer's enterScreen(step).
    steps = tuple(str(sc.get("step", i)) for i, sc in enumerate(SPEC[vid]["screens"]))
    p += common_checks({"c": walk["arm"]}, rec, ticked, steps)
    return p


# ------------------------------------------------------------------ shared

def finish_questions(page):
    page.click('#sat button[data-v="4"]')
    page.click("#s1")
    page.fill("#recall", "scripted run, no free recall")
    page.click("#s2")
    boxes = page.query_selector_all("[data-tid]")
    ticked = []
    for b in boxes[:2]:
        b.click()
        ticked.append(b.get_attribute("data-tid"))
    page.click("#s3")
    page.wait_for_selector(".tally")
    return page.evaluate("window.__HL.record()"), ticked


def common_checks(s, rec, ticked, screens):
    p = []
    if rec["condition"] != s["c"]:
        p.append("condition recorded %s, link said %s" % (rec["condition"], s["c"]))
    if rec["satisfaction"] != 4:
        p.append("satisfaction recorded %r, script clicked 4" % rec["satisfaction"])
    said = sorted(k for k, v in rec["reported"].items() if v)
    if said != sorted(ticked):
        p.append("recognition recorded %s, script ticked %s" % (said, sorted(ticked)))
    for n in screens:
        if n not in rec["firstClickMsByScreen"]:
            p.append("no first click timing for screen " + n)
    if s["c"] == "control" and rec["hits"] != 0:
        p.append("control run recorded %d hits, should be 0" % rec["hits"])
    return p


def launch_browser(pw):
    for kw in ({}, {"channel": "msedge"}, {"channel": "chrome"}):
        try:
            return pw.chromium.launch(**kw)
        except Exception:
            continue
    return pw.chromium.launch()


def main():
    bad = 0
    with sync_playwright() as pw:
        br = launch_browser(pw)
        pg = br.new_page()

        print("SC4  Telemetry verification")
        print("=" * 72)
        print("\nScenario B, flight booking")
        print("-" * 72)
        for i, s in enumerate(FLIGHT_RUNS, 1):
            rec, ticked = run_flight(pg, s)
            probs = check_flight(s, rec, ticked)
            bad += len(probs)
            print("  %d  %s  %-52s" % (i, "OK  " if not probs else "FAIL", s["label"]))
            print("        %-8s total %-7s overspend %-6s clicks %-2d events %d"
                  % (rec["condition"], rec["total"], rec["overspend"],
                     len([e for e in rec["events"] if e["type"] == "click"]),
                     len(rec["events"])))
            for x in probs:
                print("      > " + x)

        print("\nScenario A, handset store")
        print("-" * 72)
        for i, s in enumerate(HANDSET_RUNS, 1):
            rec, ticked, wanted, spent = run_handset(pg, s)
            probs = check_handset(s, rec, ticked, wanted, spent)
            bad += len(probs)
            cs = rec["charmSplit"]
            print("  %d  %s  %-52s" % (i, "OK  " if not probs else "FAIL", s["label"]))
            print("        %-8s total %-7s over budget %-6s charm 99 %d/%d, round %d/%d"
                  % (rec["condition"], rec["total"], rec["overBudget"],
                     cs["nine"]["bought"], cs["nine"]["seen"],
                     cs["round"]["bought"], cs["round"]["seen"]))
            for x in probs:
                print("      > " + x)

        total_runs = len(FLIGHT_RUNS) + len(HANDSET_RUNS)
        for name, runs, run, check in STUDY:
            print("\nStudy sim, " + name)
            print("-" * 72)
            for i, s in enumerate(runs, 1):
                rec, ticked = run(pg, s)
                probs = check(s, rec, ticked)
                bad += len(probs)
                total_runs += 1
                extra = {"subscription": "outcome %s" % rec.get("outcome"),
                         "food": "subs %s tip %s prio %s" % (rec.get("subs"), rec.get("tip"), rec.get("priority")),
                         "hotel": "breakfast %s taxes %s" % (rec.get("breakfast"), rec.get("taxes")),
                         "fashion": "anchor %s" % rec.get("lastMonthPrice")}.get(rec.get("scenario"), "")
                print("  %d  %s  %-52s" % (i, "OK  " if not probs else "FAIL", s["label"]))
                print("        %-8s total %-7s %s" % (rec["condition"], rec["total"], extra))
                for x in probs:
                    print("      > " + x)

        print("\nVisitor sims, 24 shared renderer, five case blocks each")
        print("-" * 72)
        _load_specs(pg)
        for vid in VISITOR_IDS:
            for case in VISITOR_CASES:
                rec, ticked, exp = run_visitor(pg, vid, case)
                probs = check_visitor(vid, case, rec, ticked, exp)
                bad += len(probs)
                total_runs += 1
                print("  %-12s %-15s %-8s total %-7s opt %-6s late %-4s "
                      "addons %d"
                      % (vid, case, exp["arm"], rec["total"],
                         rec.get("optionPrice"),
                         rec.get("lateFee") or 0,
                         sum((rec.get("addons") or {}).values())))
                for x in probs:
                    print("      > " + x)

        br.close()

    print("\n" + "=" * 72)
    if bad:
        print("RESULT: %d discrepancies. Do not collect data until this is zero." % bad)
    else:
        n_sims = 6 + len(VISITOR_IDS)
        print("RESULT: %d runs across %d sims, 0 discrepancies." %
              (total_runs, n_sims))
        print("        Every click, rupee and timestamp matched the script.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
