#!/usr/bin/env python3
"""Rank the mystery-niche idea bank and write the CSV and Markdown outputs.

Source of truth: ideas/ideas-source.psv (pipe-separated, one idea per line).
Outputs:        ideas/200-shorts-ideas.csv and ideas/200-shorts-ideas.md

Ranking: score = demand + shareability (each 1-10). Ties go to higher shareability,
then higher demand. "First 30" picks the top-ranked ideas while capping each topic
cluster and format, so the first month tests the whole niche instead of one corner.

Usage: python3 tools/build_ideas.py
"""

from __future__ import annotations

import csv
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "ideas" / "ideas-source.psv"
OUT_CSV = ROOT / "ideas" / "200-shorts-ideas.csv"
OUT_MD = ROOT / "ideas" / "200-shorts-ideas.md"

CLUSTERS = {
    "VAN": "Vanished",
    "SEA": "Ghost Ships & Lost Expeditions",
    "SIG": "Signals, Skies & Internet Mysteries",
    "ART": "Impossible Artifacts, Codes & Heists",
    "PLC": "Forbidden & Impossible Places",
    "SUR": "Survived the Impossible",
    "HIS": "Unbelievable History & Secret Projects",
    "SOL": "Solved at Last",
    "NAT": "Nature's Anomalies",
    "CON": "Hoaxes, Cons & Coincidences",
}
FORMATS = {
    "CASE": "Case File",
    "SOLVED": "Solved at Last",
    "SURVIVE": "Survived the Impossible",
    "SHOULDNT": "Shouldn't Exist",
    "PLACE": "Don't Go Here",
    "LISTEN": "Listen Closely",
    "LEGEND": "Legend vs. Record",
    "DECLASS": "Declassified",
    "TWIST": "The Con (twist ending)",
    "CHAIN": "Coincidence Chain",
}
TRIGGERS = {"Curiosity", "Dread", "Awe", "Disbelief", "Closure", "Admiration",
            "Unease", "Outrage", "Debate", "Amusement"}
FLAGS = {
    "V": "real victims: respectful tone, no gore, no sensational thumbnail",
    "L": "legend or disputed details: label what is legend vs. record",
    "R": "recent developments: re-verify facts the week you publish",
}
FIRST_N, CLUSTER_CAP, FORMAT_CAP, VICTIM_CAP = 30, 4, 6, 8


def tier(score: int) -> str:
    if score >= 18:
        return "S"
    if score >= 17:
        return "A"
    if score >= 15:
        return "B"
    return "C"


def load() -> list[dict]:
    ideas, errors = [], []
    for n, line in enumerate(SRC.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("|")
        if len(parts) != 9:
            errors.append(f"line {n}: expected 9 fields, got {len(parts)}")
            continue
        title, cluster, fmt, trigger, demand, share, hook, why, flags = (p.strip() for p in parts)
        flag_list = [f for f in flags.split(",") if f]
        try:
            d, s = int(demand), int(share)
        except ValueError:
            errors.append(f"line {n}: scores must be integers")
            continue
        for value, valid, label in ((cluster, CLUSTERS, "cluster"), (fmt, FORMATS, "format"),
                                    (trigger, TRIGGERS, "trigger")):
            if value not in valid:
                errors.append(f"line {n}: unknown {label} {value!r}")
        if not (1 <= d <= 10 and 1 <= s <= 10):
            errors.append(f"line {n}: scores must be 1-10")
        if any(f not in FLAGS for f in flag_list):
            errors.append(f"line {n}: unknown flag in {flags!r}")
        ideas.append(dict(title=title, cluster=cluster, format=fmt, trigger=trigger, demand=d,
                          share=s, hook=hook, why=why, flags=flag_list, src_order=len(ideas) + 1))
    titles = Counter(i["title"] for i in ideas)
    errors += [f"duplicate title: {t}" for t, c in titles.items() if c > 1]
    if errors:
        sys.exit("\n".join(errors))
    for i in ideas:
        i["id"] = f"M{i['src_order']:03d}"
        i["score"] = i["demand"] + i["share"]
        i["tier"] = tier(i["score"])
    ideas.sort(key=lambda i: (-i["score"], -i["share"], -i["demand"], i["src_order"]))
    for rank, i in enumerate(ideas, 1):
        i["rank"] = rank
    return ideas


def first_batch(ideas: list[dict]) -> list[dict]:
    picked, by_cluster, by_format, victims = [], Counter(), Counter(), 0
    for i in ideas:
        if by_cluster[i["cluster"]] >= CLUSTER_CAP or by_format[i["format"]] >= FORMAT_CAP:
            continue
        if "V" in i["flags"] and victims >= VICTIM_CAP:
            continue
        picked.append(i)
        by_cluster[i["cluster"]] += 1
        by_format[i["format"]] += 1
        victims += "V" in i["flags"]
        if len(picked) == FIRST_N:
            break
    return picked


def write_csv(ideas: list[dict]) -> None:
    with OUT_CSV.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["rank", "id", "tier", "score", "demand", "shareability", "title", "cluster",
                    "format", "emotional_trigger", "hook", "why_it_captures_attention", "flags"])
        for i in ideas:
            w.writerow([i["rank"], i["id"], i["tier"], i["score"], i["demand"], i["share"], i["title"],
                        CLUSTERS[i["cluster"]], FORMATS[i["format"]], i["trigger"], i["hook"], i["why"],
                        ",".join(i["flags"])])


def md_escape(text: str) -> str:
    return text.replace("|", "\\|")


def write_md(ideas: list[dict]) -> None:
    out = ["# 200 Shorts Ideas — Cinematic Mystery & Unbelievable Stories", "",
           "_Generated by `tools/build_ideas.py` from `ideas/ideas-source.psv`. Edit the source and re-run; "
           "don't edit this file by hand._", "",
           "**Ranking:** score = audience demand (1–10) + shareability (1–10). Ties go to shareability. "
           "Scores are research-based estimates. Validate them with the protocol in "
           "[docs/09 §8](../docs/09-viral-research-engine.md#8-scoring-method--validation), then re-score from your own data.", "",
           "**Tiers:** S = 18–20 · A = 17 · B = 15–16 · C = ≤14", "",
           "**Flags:** " + " · ".join(f"`{k}` {v}" for k, v in FLAGS.items()), ""]

    tiers = Counter(i["tier"] for i in ideas)
    out += ["## Overview", "", "| Tier | Ideas |", "|---|---|"]
    out += [f"| {t} | {tiers.get(t, 0)} |" for t in "SABC"]
    out += ["", "| Cluster | Ideas | Avg score | Top idea |", "|---|---|---|---|"]
    for code, name in CLUSTERS.items():
        items = [i for i in ideas if i["cluster"] == code]
        if items:
            avg = sum(i["score"] for i in items) / len(items)
            out.append(f"| {name} | {len(items)} | {avg:.1f} | {items[0]['title']} |")
    fmts = Counter(i["format"] for i in ideas)
    out += ["", "| Format | Ideas |", "|---|---|"]
    out += [f"| {FORMATS[f]} | {n} |" for f, n in fmts.most_common()]

    out += ["", f"## The first {FIRST_N}: launch slate", "",
            f"Highest-ranked ideas, capped at {CLUSTER_CAP} per cluster, {FORMAT_CAP} per format and "
            f"{VICTIM_CAP} victim-sensitive stories, so month one tests the whole niche. "
            "Publish in this order, one a day.", "",
            "| # | Rank | Idea | Cluster | Format | Trigger | Score |", "|---|---|---|---|---|---|---|"]
    for n, i in enumerate(first_batch(ideas), 1):
        out.append(f"| {n} | {i['rank']} | {md_escape(i['title'])} | {CLUSTERS[i['cluster']]} | "
                   f"{FORMATS[i['format']]} | {i['trigger']} | {i['score']} |")

    out += ["", "## Full ranked list", ""]
    current = None
    for i in ideas:
        if i["tier"] != current:
            current = i["tier"]
            out += [f"### Tier {current}", ""]
        flags = f" · ⚠ {','.join(i['flags'])}" if i["flags"] else ""
        out += [f"**{i['rank']}. {i['title']}** `{i['id']}`  ",
                f"Demand {i['demand']} · Share {i['share']} · **{i['score']}** · {FORMATS[i['format']]} · "
                f"{CLUSTERS[i['cluster']]} · {i['trigger']}{flags}  ",
                f"> {i['hook']}  ",
                f"**Why it works:** {i['why']}", ""]
    OUT_MD.write_text("\n".join(out), encoding="utf-8")


def main() -> int:
    ideas = load()
    write_csv(ideas)
    write_md(ideas)
    tiers = Counter(i["tier"] for i in ideas)
    print(f"{len(ideas)} ideas ranked → {OUT_CSV.relative_to(ROOT)}, {OUT_MD.relative_to(ROOT)}")
    print("tiers:", dict(sorted(tiers.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
