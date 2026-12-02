#!/usr/bin/env python3
"""
W3, agent one: the standing cross-checker.

Runs on every build and on demand, and keeps the two catalogue JSONs true.
A catalogue that is not re-checked is the AUDIT.md nine stale claims, again,
so the sweep that caught them now lives in a gate rather than in a round.

Three classes of result.

STRUCTURAL, a hard failure that blocks the build:
  required fields on every tactic, per SCHEMA.md
  ancestor ids resolve, no self link, no cycles
  the four law statuses valid, a reference wherever the status is not legal
  every finding points at a real tactic, carries a grade and a source
  duplicate ids and names absent
  years inside 1850 to 2026, founded dates sane
  thin layer lines, under thirty characters
  a tactic cited by no company, the last of which went in round three
  em or en dashes in either data file, the standing zero-dash rule

CLAIMS, the nine-claim class, a dispatch to agent two, not a block. A count
  or a superlative is either verified against the current data, or it is
  written to the audit log as a dispatch item. A sweep that cannot tell a
  stale claim from a deliberate historical one, "had never been reached, it
  has been since", is a sweep that overflags, and the overflag is the
  dispatch. The writer opens each against RESEARCH_BRIEF.md and the
  correction goes through this same gate. The count of claims checked is
  written to the log, not just the passes, because an unlogged sweep is the
  nine claims by schedule.

Plant test, T50: --selftest plants a refutable superlative, a dangling
finding, and a dash in a temp copy and asserts each is named. A plant the
checker misses fails the test.

Run: python3 catalogue/check.py             the gate
      python3 catalogue/check.py --selftest the install test
"""

import datetime
import json
import os
import re
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

LAYERS = ["brand", "language", "pricing", "structure", "interface", "story"]
LAW_JUR = ["india", "eu", "uk", "us"]
LAW_STATUS = {"banned", "restricted", "grey", "legal"}
POTENCY_STATUS = {"published", "contested", "observational", "untested"}
YEAR_CONF = {"documented", "approximate", "uncertain"}
REQUIRED_TACTIC = ["id", "name", "layer", "year", "year_confidence",
                  "mechanism", "how", "ancestor", "origin",
                  "example_global", "example_india", "potency",
                  "visibility", "testable", "testable_note", "law"]

# the em and en dash, the standing zero-dash rule, T38. Assembled so this
# tool's own source carries no instance of the character it polices.
EM = chr(0x2014)
EN = chr(0x2013)

# ---------------------------------------------------------------- word math.
# AUDIT's rewrites spell catalogue counts as words, "these thirty nine
# files", so a digit-only sweep is the sweep that misses them.

_UNITS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
          6: "six", 7: "seven", 8: "eight", 9: "nine"}
_TENS = {2: "twenty", 3: "thirty", 4: "forty", 5: "fifty",
         6: "sixty", 7: "seventy", 8: "eighty", 9: "ninety"}


def _word(n):
    if 0 <= n < 20:
        if n < 10:
            return _UNITS.get(n, "zero")
        return {10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen",
                14: "fourteen", 15: "fifteen", 16: "sixteen",
                17: "seventeen", 18: "eighteen", 19: "nineteen"}[n]
    if 20 <= n < 100:
        t, u = divmod(n, 10)
        return _TENS[t] + (" " + _UNITS[u] if u else "")
    if 100 <= n < 200:
        r = n - 100
        return "one hundred" + (" and " + _word(r) if r else "")
    return None


# every number the catalogue can hold, 1 to 199, in word form, longest
# first so the alternation cannot match a prefix and stop short.
_NUM_WORDS = sorted(_word(n) for n in range(0, 200) if _word(n))
_NUM_WORDS.sort(key=len, reverse=True)
WORD2NUM = {w: i for i, w in enumerate(["zero"] + [_word(n) for n in range(1, 200) if _word(n)])}
_NUM_ALT = r"(\d+|" + "|".join(_NUM_WORDS) + r")"


def _parse_num(word):
    if word is None:
        return None
    w = word.strip().lower()
    if w.isdigit():
        return int(w)
    return WORD2NUM.get(w)


# group 1 is the whole number, one alternation, so the noun is group 2.
CLAIM_RE = re.compile(
    _NUM_ALT + r"\s+(?:previous\s+|company\s+)?(files|entries|tactics|"
               r"companies|audits)\b", re.I)
PAIR_RE = re.compile(
    _NUM_ALT + r"\s+tactics\s+and\s+" + _NUM_ALT + r"\s+companies\b", re.I)

# a number this shape is a claim about the catalogue's own size. Counts
# below the floor are genuine small counts, "in two companies", and are
# left alone.
SMALL_FLOOR = 30

SUPERLATIVE = ["the only", "no other", "nowhere else", "the first",
               "never", "the last", "no one else", "the sole"]
LAYER_COURT_FAIL = ["never been reached", "no enforcement history",
                    "never reached", "was never reached", "never named"]


def load(dirpath):
    with open(os.path.join(dirpath, "tactics.json"), encoding="utf-8") as f:
        d = json.load(f)
    with open(os.path.join(dirpath, "companies.json"), encoding="utf-8") as f:
        c = json.load(f)
    return d, c


def sentences(text):
    return [s for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]


class Checker:
    def __init__(self, data_dir, log_path):
        self.dir = data_dir
        self.log_path = log_path
        self.failures = []   # structural, blocks the build
        self.verified = []   # claims confirmed against the data
        self.dispatch = []   # claims for agent two, the writer
        d, c = load(data_dir)
        self.d, self.c = d, c
        self.tactics = d["tactics"]
        self.companies = c["companies"]
        self.tmap = {t["id"]: t for t in self.tactics}
        self.labels = d["layers"]
        self.grades = set(c["meta"]["evidence_grades"])

    def fail(self, entry, check, msg):
        self.failures.append((entry, check, msg))

    def verify(self, entry, msg):
        self.verified.append((entry, msg))

    def add_dispatch(self, entry, msg):
        self.dispatch.append((entry, msg))

    # ------------------------------------------------- structural checks
    def check_structural(self):
        for t in self.tactics:
            for k in REQUIRED_TACTIC:
                if k not in t:
                    self.fail(t["id"], "fields", "missing " + k)
            if t.get("layer") not in LAYERS:
                self.fail(t["id"], "fields",
                          "layer %r is not one of the six" % t.get("layer"))
            if not isinstance(t.get("year"), int) or not 1850 <= t["year"] <= 2026:
                self.fail(t["id"], "years", "year %r outside 1850 to 2026"
                          % t.get("year"))
            if t.get("year_confidence") not in YEAR_CONF:
                self.fail(t["id"], "fields",
                          "year_confidence %r" % t.get("year_confidence"))
            pot = t.get("potency") or {}
            if pot.get("status") not in POTENCY_STATUS:
                self.fail(t["id"], "potency", "status %r" % pot.get("status"))
            for k in ("summary", "source"):
                if not pot.get(k):
                    self.fail(t["id"], "potency", "missing " + k)
            for j in LAW_JUR:
                cell = (t.get("law") or {}).get(j)
                if not isinstance(cell, dict):
                    self.fail(t["id"], "law", "missing " + j)
                    continue
                if cell.get("status") not in LAW_STATUS:
                    self.fail(t["id"], "law",
                              "%s status %r" % (j, cell.get("status")))
                if cell.get("status") != "legal" and not cell.get("ref"):
                    self.fail(t["id"], "law",
                              "%s %s has no reference" % (j, cell["status"]))

        ids = [t["id"] for t in self.tactics]
        for dup in sorted({i for i in ids if ids.count(i) > 1}):
            self.fail(dup, "dupes", "duplicate id")
        names = [t["name"] for t in self.tactics]
        for dup in sorted({n for n in names if names.count(n) > 1}):
            self.fail(dup, "dupes", "duplicate name")

        for co in self.companies:
            for k in ("id", "name", "sector", "founded", "why_here",
                      "layers", "findings"):
                if k not in co:
                    self.fail(co.get("id", "?"), "fields", "missing " + k)
            if not isinstance(co.get("founded"), int) or not 1000 <= co["founded"] <= 2026:
                self.fail(co["id"], "years", "founded %r" % co.get("founded"))
            if not co.get("findings"):
                self.fail(co["id"], "findings", "no findings")
            cids = [x["id"] for x in self.companies]
            if cids.count(co["id"]) > 1:
                self.fail(co["id"], "dupes", "duplicate id")
            for f in co["findings"]:
                if f.get("tactic") not in self.tmap:
                    self.fail(co["id"], "findings",
                              "points at unknown tactic %r" % f.get("tactic"))
                if f.get("grade") not in self.grades:
                    self.fail(co["id"], "findings",
                              "grade %r not in the evidence set"
                              % f.get("grade"))
                if not f.get("source"):
                    self.fail(co["id"], "findings", "finding has no source")
                if not f.get("evidence"):
                    self.fail(co["id"], "findings", "finding has no evidence")

        for t in self.tactics:
            a = t.get("ancestor")
            if a == t["id"]:
                self.fail(t["id"], "ancestors", "its own ancestor")
            elif a and a != "foundational" and a not in self.tmap:
                self.fail(t["id"], "ancestors",
                          "ancestor %r does not resolve" % a)
        for t in self.tactics:
            chain, cur = [], t.get("ancestor")
            while cur and cur != "foundational":
                if cur in chain:
                    self.fail(t["id"], "ancestors", "cycle through "
                                + " -> ".join(chain[-4:]))
                    break
                if cur not in self.tmap:
                    break
                chain.append(cur)
                cur = self.tmap[cur].get("ancestor")

        for co in self.companies:
            for key, line in (co.get("layers") or {}).items():
                if line and len(line.strip()) < 30:
                    self.fail(co["id"], "thin lines",
                              "%s line is %d characters"
                              % (key, len(line.strip())))

        cited = set()
        for co in self.companies:
            for f in co["findings"]:
                cited.add(f["tactic"])
        for t in self.tactics:
            if t["id"] not in cited:
                self.fail(t["id"], "orphans", "cited by no company audit")

        self.check_dashes()

    def check_dashes(self):
        for fn in ("tactics.json", "companies.json"):
            with open(os.path.join(self.dir, fn), encoding="utf-8") as f:
                n = f.read().count(EM) + f.read().count(EN)
            if n:
                self.fail(fn, "dashes", "%d em or en dashes" % n)

    # ------------------------------------------------- claim-level checks
    def layer_maps(self):
        court, rule = set(), set()
        for co in self.companies:
            for f in co["findings"]:
                if f["tactic"] not in self.tmap:
                    continue
                lay = self.tmap[f["tactic"]]["layer"]
                if f["grade"] == "court":
                    court.add(lay)
        for t in self.tactics:
            if t.get("first_named") is not None:
                rule.add(t["layer"])
        return court, rule

    def check_claims(self):
        n_co, n_ta = len(self.companies), len(self.tactics)
        court, rule = self.layer_maps()
        label_aliases = {l.lower(): l for l in LAYERS}
        label_aliases.update({self.labels[l].lower(): l for l in LAYERS})

        for co in self.companies:
            text = co["reading"]
            for m in CLAIM_RE.finditer(text):
                word, noun = m.group(1), m.group(2).lower()
                n = _parse_num(word)
                if n is None or n < SMALL_FLOOR:
                    continue
                expect = n_co if noun in ("files", "companies", "audits") \
                    else n_ta
                if n == expect:
                    self.verify(co["id"], "%s %s matches the current %d"
                                % (word, noun, expect))
                elif n <= max(n_co, n_ta) * 2:
                    self.add_dispatch(co["id"], "%s %s against the current %d; "
                                 "stale or a deliberate historical count, "
                                 "the writer decides"
                                 % (word, noun, expect))
            for m in PAIR_RE.finditer(text):
                a, b = _parse_num(m.group(1)), _parse_num(m.group(2))
                if a is None or b is None:
                    continue
                if a < SMALL_FLOOR and b < SMALL_FLOOR:
                    continue
                if (a, b) == (n_ta, n_co):
                    self.verify(co["id"], "%s and %s matches the current pair"
                                % (m.group(1), m.group(2)))
                else:
                    self.add_dispatch(co["id"], "%s tactics and %s companies "
                                 "against the current %d and %d; stale or "
                                 "historical, the writer decides"
                                 % (m.group(1), m.group(2), n_ta, n_co))

            for sent in sentences(text):
                low = sent.lower()
                if not any(s in low for s in SUPERLATIVE):
                    continue
                layers_here = sorted({lay for alias, lay in
                                      label_aliases.items()
                                      if alias in low})
                contradicted = False
                for lay in layers_here:
                    court_neg = any(k in low for k in LAYER_COURT_FAIL)
                    rule_neg = ("no rule names" in low) or \
                        ("never named" in low)
                    if court_neg and lay in court:
                        self.add_dispatch(co["id"],
                                      "claims the %s layer was never "
                                      "reached by a court, but the current "
                                      "data has court grade findings in it: "
                                      "%s" % (lay, sent[:80] + "..."))
                        contradicted = True
                    elif court_neg:
                        self.verify(co["id"],
                                    "%s layer court claim holds, no court "
                                    "finding in it" % lay)
                    if rule_neg and lay in rule:
                        self.add_dispatch(co["id"],
                                      "claims no rule names a tactic in the "
                                      "%s layer, but one of its tactics "
                                      "carries a first_named year: %s"
                                      % (lay, sent[:80] + "..."))
                        contradicted = True
                    elif rule_neg:
                        self.verify(co["id"],
                                    "%s layer rule claim holds" % lay)
                if not contradicted:
                    self.add_dispatch(co["id"], "superlative, not decidable "
                                 "against the data: " + low[:80])

    def check_duplicate_passages(self):
        grams = {}
        for co in self.companies:
            words = re.sub(r"[^a-z ]", "", co["reading"].lower()).split()
            grams[co["id"]] = set(
                tuple(words[i:i + 6]) for i in range(len(words) - 5))
        ids = list(grams)
        for i in range(len(ids)):
            for j in range(i + 1, len(ids)):
                a, b = ids[i], ids[j]
                shared = len(grams[a] & grams[b])
                if shared >= 15:
                    self.add_dispatch(a + " / " + b,
                                  "%d shared six word runs; the passage may "
                                  "be written twice" % shared)
                elif shared >= 5:
                    self.add_dispatch(a + " / " + b,
                                  "%d shared six word runs, likely a "
                                  "deliberate cross reference" % shared)

    # ------------------------------------------------------------- report
    def run(self):
        self.check_structural()
        self.check_claims()
        self.check_duplicate_passages()
        self._log()
        return self.failures

    def _log(self):
        prev = ""
        if os.path.exists(self.log_path):
            with open(self.log_path, encoding="utf-8") as f:
                prev = f.read()
            if not prev.endswith("\n"):
                prev += "\n"
        else:
            prev = "# Cross-checker audit log\n"
        body = []
        body.append("\n## " + datetime.date.today().isoformat() + "  run\n")
        body.append("Tactics %d  Companies %d  Findings %d\n"
                    % (len(self.tactics), len(self.companies),
                       sum(len(x["findings"]) for x in self.companies)))
        body.append("Claims checked %d (verified %d, dispatch %d), "
                    "structural failures %d\n"
                    % (len(self.verified) + len(self.dispatch),
                       len(self.verified), len(self.dispatch),
                       len(self.failures)))
        if self.failures:
            body.append("\n### Structural failures, blocks the build\n")
            for entry, check, msg in self.failures:
                body.append("- [%s] %s  %s\n" % (entry, check, msg))
        if self.dispatch:
            body.append("\n### Dispatch, agent two opens against the sources\n")
            for entry, msg in self.dispatch:
                body.append("- [%s] %s\n" % (entry, msg))
        with open(self.log_path, "w", encoding="utf-8") as f:
            f.write(prev + "".join(body))


def _main_report(data_dir, log_path, quiet):
    ck = Checker(data_dir, log_path)
    failures = ck.run()
    if not quiet:
        print("cross-checker  tactics %d  companies %d"
              % (len(ck.tactics), len(ck.companies)))
        print("claims checked %d  (verified %d, dispatch %d)"
              % (len(ck.verified) + len(ck.dispatch),
                 len(ck.verified), len(ck.dispatch)))
        if failures:
            for entry, check, msg in failures:
                print("FAIL  [%s] %s  %s" % (entry, check, msg))
            print("gate FAILED: %d structural failures, log at %s"
                  % (len(failures), log_path))
            return 1
        print("gate passed: zero structural failures, log at " + log_path)
        return 0
    return 1 if failures else 0


def _plant(company_id, reading=None, extra_finding=None, dash=False):
    with open(os.path.join(HERE, "companies.json"), encoding="utf-8") as f:
        cdata = json.load(f)
    for co in cdata["companies"]:
        if co["id"] == company_id:
            if reading is not None:
                co["reading"] = reading
            if extra_finding:
                co["findings"].append(extra_finding)
            if dash:
                co["reading"] = "Planted dash " + EM + " the check must name it."
            break
    with open(os.path.join(HERE, "companies.json"), "w",
              encoding="utf-8") as f:
        json.dump(cdata, f, indent=1, ensure_ascii=False)
        f.write("\n")


def selftest():
    tmp = tempfile.mkdtemp(prefix="ql_check_")
    ok = True
    results = []

    def run_on(dirpath, tag):
        ck = Checker(dirpath, os.path.join(dirpath, "CHECK_LOG.md"))
        ck.run()
        results.append((tag, ck))
        return ck

    # 1. a refutable superlative: pricing is in the court set, so "never
    #    reached by a court" is a contradiction the checker must dispatch.
    cd = os.path.join(tmp, "superlative")
    shutil.copytree(HERE, cd,
                    ignore=shutil.ignore_patterns("CHECK_LOG.md", "check.py"))
    with open(os.path.join(cd, "companies.json"), encoding="utf-8") as f:
        cdata = json.load(f)
    for co in cdata["companies"]:
        if co["id"] == "zomato":
            co["reading"] = ("Pricing has never been reached by a court "
                             "grade finding in this catalogue, across two "
                             "centuries.")
    with open(os.path.join(cd, "companies.json"), "w",
              encoding="utf-8") as f:
        json.dump(cdata, f, indent=1, ensure_ascii=False)
        f.write("\n")
    ck = run_on(cd, "superlative")
    named = [d for d in ck.dispatch if d[0] == "zomato"]
    if named:
        print("T50  refutable superlative dispatched on zomato: %s"
              % named[0][1][:50])
    else:
        print("T50  refutable superlative NOT dispatched on zomato")
        ok = False

    # 2. a dangling finding, structural, must block.
    cd = os.path.join(tmp, "dangle")
    shutil.copytree(HERE, cd,
                    ignore=shutil.ignore_patterns("CHECK_LOG.md", "check.py"))
    with open(os.path.join(cd, "companies.json"), encoding="utf-8") as f:
        cdata = json.load(f)
    for co in cdata["companies"]:
        if co["id"] == "tesla":
            co["findings"].append(
                {"tactic": "no-such-tactic", "grade": "court",
                 "evidence": "planted", "source": "plant"})
            break
    with open(os.path.join(cd, "companies.json"), "w",
              encoding="utf-8") as f:
        json.dump(cdata, f, indent=1, ensure_ascii=False)
        f.write("\n")
    ck = run_on(cd, "dangle")
    hit = [f for f in ck.failures if f[0] == "tesla" and f[1] == "findings"]
    if hit:
        print("T50  dangling finding named on tesla: %s" % hit[0][2][:50])
    else:
        print("T50  dangling finding NOT caught on tesla")
        ok = False

    # 3. a dash, structural, must block.
    cd = os.path.join(tmp, "dash")
    shutil.copytree(HERE, cd,
                    ignore=shutil.ignore_patterns("CHECK_LOG.md", "check.py"))
    with open(os.path.join(cd, "companies.json"), encoding="utf-8") as f:
        cdata = json.load(f)
    for co in cdata["companies"]:
        if co["id"] == "wonga":
            co["reading"] = "Planted dash " + EM + " the check must name it."
            break
    with open(os.path.join(cd, "companies.json"), "w",
              encoding="utf-8") as f:
        json.dump(cdata, f, indent=1, ensure_ascii=False)
        f.write("\n")
    ck = run_on(cd, "dash")
    hit = [f for f in ck.failures if f[1] == "dashes"]
    if hit:
        print("T50  dash named on %s" % hit[0][0])
    else:
        print("T50  dash NOT caught")
        ok = False

    # 4. the clean data passes the structural gate.
    cd = os.path.join(tmp, "clean")
    shutil.copytree(HERE, cd,
                    ignore=shutil.ignore_patterns("CHECK_LOG.md", "check.py"))
    ck = run_on(cd, "clean")
    if ck.failures:
        print("T50  clean data should pass, got %d structural failures"
              % len(ck.failures))
        for e, ch, m in ck.failures[:10]:
            print("      [%s] %s %s" % (e, ch, m))
        ok = False
    else:
        print("T50  clean data passes the gate, %d claims checked"
              % (len(ck.verified) + len(ck.dispatch)))
    print("T50 " + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    data_dir = HERE
    log_path = os.path.join(HERE, "CHECK_LOG.md")
    args = [a for a in sys.argv[1:]]
    if "--data" in args:
        data_dir = args[args.index("--data") + 1]
    if "--log" in args:
        log_path = args[args.index("--log") + 1]
    sys.exit(_main_report(data_dir, log_path, "--quiet" in args))
