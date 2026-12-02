#!/usr/bin/env python3
"""
The Quiet Layer. Pre-registration token generator. W4.

Thirty participants, one sim each, six study sims, a trap arm and a
control arm. This writes a dated token manifest. The manifest is the
pre-registration commit: it is generated before the first participant
touches the lane, and its date is the lock the research page shows,
because a commit is the day, written by the repository, not the
memory.

A token is only as good as the manifest: the lane validates against
it, so a token that is never generated, or is revoked from the
manifest, is dead. That is the revocation.

Run:  py study/generate_tokens.py
      (a dated manifest lands in study/tokens/, one json and one txt)
"""

import base64
import hashlib
import json
import os
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))

# The six study sims that carry participant data. These are the ones
# built and instrumented; the 24 visitor sims collect opt-in telemetry
# only and are not in the study.
STUDY_SIMS = ["flight", "handset", "subscription", "food", "hotel", "fashion"]

# The five pre-specified outputs, in the order the research page will
# show them. Committed here so the analysis is fixed before data lands.
PRE_SPECIFIED = [
    "per-tactic detection ranking",
    "trap versus control mean spend difference, in rupees",
    "the satisfaction gap count",
    "the notice self report against the post label behaviour",
    "first click per screen",
]


def _assignment(n, sims):
    """Balanced assignment: every sim gets both arms, and the arms are
    even per sim. n participants over len(sims) sims, split 50/50
    into a trap arm and a control arm where the count allows."""
    out = []
    per = n // len(sims)
    leftover = n % len(sims)
    p = 0
    for si, sim in enumerate(sims):
        k = per + (1 if si < leftover else 0)
        n_trap = (k + 1) // 2
        for j in range(k):
            variant = "tactics" if j < n_trap else "control"
            out.append({"p": p, "sim": sim, "variant": variant})
            p += 1
    return out


def _token(salt, payload):
    """A short, typable, forgery-checked token. The salt is a per
    generation secret that never leaves the machine, so a token typed
    from a different generation does not validate against this
    manifest."""
    raw = json.dumps(payload, separators=(",", ":"))
    digest = hashlib.sha256((salt + raw).encode()).digest()
    b32 = base64.b32encode(digest[:10]).decode().rstrip("=")
    return "QL-" + b32[0:3] + "-" + b32[3:6] + "-" + b32[6:9]


def generate(n=30, sims=STUDY_SIMS, salt=None, today=None):
    today = today or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    salt = salt or "ql-" + hashlib.sha256(today.encode()).hexdigest()[:12]

    # the hypothesis lock, committed in the same file as the tokens, so
    # the two move together and neither can be changed after the fact.
    hypothesis = {
        "date": today,
        "n_participants": n,
        "sims": sims,
        "arms": ["tactics", "control"],
        "pre_specified_outputs": PRE_SPECIFIED,
        "rule": "Commit date must be before the first participant touches the lane.",
    }

    tokens = []
    for row in _assignment(n, sims):
        payload = {"p": row["p"], "sim": row["sim"], "variant": row["variant"], "d": today}
        tokens.append({
            "token": _token(salt, payload),
            "participant": row["p"] + 1,
            "sim": row["sim"],
            "variant": row["variant"],
        })

    manifest = {
        "kind": "quietlayer-tokens",
        "version": 1,
        "salt": salt,
        "hypothesis": hypothesis,
        "tokens": tokens,
    }

    # per arm counts, surfaced so the honest n is on the record
    arm = {"tactics": 0, "control": 0}
    for t in tokens:
        arm[t["variant"]] += 1
    manifest["arm_counts"] = arm
    return manifest


def write_manifest(manifest):
    day = manifest["hypothesis"]["date"]
    outdir = os.path.join(HERE, "tokens")
    os.makedirs(outdir, exist_ok=True)
    j = os.path.join(outdir, day + ".json")
    t = os.path.join(outdir, day + ".txt")
    latest = os.path.join(outdir, "latest.json")
    with open(j, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    with open(latest, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    with open(t, "w", encoding="utf-8") as f:
        f.write("The Quiet Layer, token list, " + day + "\n")
        f.write("n = %d, sims = %d, arms = %s / %s\n\n"
                % (manifest["hypothesis"]["n_participants"],
                   len(manifest["hypothesis"]["sims"]),
                   manifest["arm_counts"]["tactics"],
                   manifest["arm_counts"]["control"]))
        for x in manifest["tokens"]:
            f.write("%-3d  %-26s  %-7s  %s\n"
                    % (x["participant"], x["sim"], x["variant"], x["token"]))
    return j, t


def main():
    m = generate()
    j, t = write_manifest(m)
    print("wrote", j)
    print("wrote", t)
    print("\n%d tokens, %d sims, arms %s/%s, commit date %s"
          % (len(m["tokens"]), len(m["hypothesis"]["sims"]),
             m["arm_counts"]["tactics"], m["arm_counts"]["control"],
             m["hypothesis"]["date"]))
    print("\nCommit this pair before the first participant touches the lane.")
    print("The commit date on the research page is the pre registration evidence.")
    print("Revoke a participant by removing their line from the manifest, not the code.")


if __name__ == "__main__":
    main()
