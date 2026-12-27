#!/usr/bin/env python3
"""Shorts Scorecard: rank your Shorts against your own baseline.

Reads a content-tracker CSV (see templates/content-tracker.csv) and prints:
  * channel baseline (rolling medians over the last N Shorts)
  * outliers to remix (views >= OUTLIER_MULTIPLE x median)
  * per-Short diagnosis of the weakest funnel stage (hook / retention / conversion)
  * league tables by hook type and by pillar

Standard library only. Usage:
    python3 tools/shorts_scorecard.py templates/content-tracker.csv [--window 30] [--outlier 3] [--markdown report.md]
"""

from __future__ import annotations

import argparse
import csv
import statistics
import sys
from collections import defaultdict
from pathlib import Path

NUMERIC = [
    "length_s", "views", "engaged_views", "viewed_pct", "avg_pct_viewed",
    "avg_view_duration_s", "likes", "comments", "shares", "subs_gained",
]

# Starter heuristics (docs/06 §3). Replaced in practice by your own medians.
BENCHMARKS = {
    "viewed_pct": (60, 75, 85),          # weak < 60 <= ok < 75 <= strong < 85 <= excellent
    "avg_pct_viewed": (70, 90, 110),
    "subs_per_1k": (0.5, 1.5, 3.0),
    "shares_per_1k": (1.0, 3.0, 8.0),
}
STAGES = [  # (metric, funnel stage label, fix hint)
    ("viewed_pct", "HOOK", "new hook archetype, stronger first frame, text hook in 0.5 s"),
    ("avg_pct_viewed", "RETENTION", "check the retention-curve drop, add re-hooks, cut 20%, move payoff to the end"),
    ("subs_per_1k", "CONVERSION", "series bridge or promise line, on-niche topic, clearer identity"),
]


def to_float(value: str | None) -> float | None:
    if value is None:
        return None
    value = value.strip().replace(",", "").replace("%", "")
    if not value:
        return None
    try:
        return float(value)
    except ValueError:
        return None


def per_1k(numerator: float | None, views: float | None) -> float | None:
    if numerator is None or not views:
        return None
    return numerator / views * 1000


def load(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8-sig") as fh:
        rows = []
        for raw in csv.DictReader(fh):
            row = {k.strip(): (v or "").strip() for k, v in raw.items() if k}
            for key in NUMERIC:
                row[key] = to_float(row.get(key))
            if row["views"] is None:
                continue  # unpublished or not yet measured
            row["subs_per_1k"] = per_1k(row["subs_gained"], row["views"])
            row["shares_per_1k"] = per_1k(row["shares"], row["views"])
            row["comments_per_1k"] = per_1k(row["comments"], row["views"])
            rows.append(row)
    rows.sort(key=lambda r: r.get("publish_date", ""))
    return rows


def median(values) -> float | None:
    vals = [v for v in values if v is not None]
    return statistics.median(vals) if vals else None


def grade(metric: str, value: float | None) -> str:
    if value is None or metric not in BENCHMARKS:
        return "n/a"
    weak, ok, strong = BENCHMARKS[metric]
    if value < weak:
        return "weak"
    if value < ok:
        return "ok"
    if value < strong:
        return "strong"
    return "excellent"


def fmt(value: float | None, digits: int = 1, suffix: str = "") -> str:
    if value is None:
        return "-"
    if abs(value) >= 1000 and digits <= 1:
        return f"{value:,.0f}{suffix}"
    return f"{value:.{digits}f}{suffix}"


def diagnose(row: dict, base: dict) -> tuple[str, str]:
    """Return the first funnel stage that is below baseline (docs/06 §4)."""
    for metric, stage, hint in STAGES:
        value, ref = row.get(metric), base.get(metric)
        if value is not None and ref and value < ref * 0.9:
            return stage, hint
    if row["views"] < (base["views"] or 0):
        return "REACH", "metrics healthy: give it time, broaden the angle, or re-hook and remix later"
    return "OK", "at or above baseline on every stage"


def league(rows: list[dict], key: str) -> list[tuple]:
    groups: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        groups[r.get(key) or "(unset)"].append(r)
    table = []
    for name, items in groups.items():
        table.append((
            name, len(items),
            median(r["views"] for r in items),
            median(r["viewed_pct"] for r in items),
            median(r["avg_pct_viewed"] for r in items),
            median(r["subs_per_1k"] for r in items),
        ))
    table.sort(key=lambda t: (t[2] or 0), reverse=True)
    return table


def build_report(rows: list[dict], window: int, outlier_multiple: float) -> str:
    out: list[str] = []
    recent = rows[-window:]
    base = {m: median(r[m] for r in recent) for m in
            ["views", "viewed_pct", "avg_pct_viewed", "subs_per_1k", "shares_per_1k", "comments_per_1k", "length_s"]}

    out.append(f"# Shorts Scorecard ({len(rows)} Shorts loaded, baseline = last {len(recent)})\n")
    out.append("## Baseline (your medians vs. starter benchmarks)\n")
    out.append("| Metric | Your median | Benchmark grade |")
    out.append("|---|---|---|")
    out.append(f"| Views / Short | {fmt(base['views'], 0)} | - |")
    out.append(f"| Viewed vs. swiped away % | {fmt(base['viewed_pct'])} | {grade('viewed_pct', base['viewed_pct'])} |")
    out.append(f"| Avg % viewed | {fmt(base['avg_pct_viewed'])} | {grade('avg_pct_viewed', base['avg_pct_viewed'])} |")
    out.append(f"| Subs per 1K views | {fmt(base['subs_per_1k'], 2)} | {grade('subs_per_1k', base['subs_per_1k'])} |")
    out.append(f"| Shares per 1K views | {fmt(base['shares_per_1k'], 2)} | {grade('shares_per_1k', base['shares_per_1k'])} |")
    out.append(f"| Length (s) | {fmt(base['length_s'], 0)} | - |")

    total_views = sum(r["views"] for r in rows)
    total_subs = sum(r["subs_gained"] or 0 for r in rows)
    if total_views:
        rate = total_subs / total_views * 1000
        out.append(f"\nAll-time: {total_views:,.0f} views → {total_subs:,.0f} subs "
                   f"({rate:.2f} per 1K). At this rate, 1M subs needs ~{1000 / rate:,.0f}M views."
                   if rate else f"\nAll-time: {total_views:,.0f} views, 0 subs recorded.")

    # Outliers
    out.append(f"\n## Outliers to remix (≥ {outlier_multiple:g}× median views)\n")
    outliers = [r for r in rows if base["views"] and r["views"] >= outlier_multiple * base["views"]]
    if outliers:
        out.append("| ID | Title | Views | × median | Pillar | Hook | Subs/1K |")
        out.append("|---|---|---|---|---|---|---|")
        for r in sorted(outliers, key=lambda r: r["views"], reverse=True):
            out.append(f"| {r.get('id','')} | {r.get('title','')} | {fmt(r['views'], 0)} | "
                       f"{r['views'] / base['views']:.1f}× | {r.get('pillar','')} | {r.get('hook_type','')} | "
                       f"{fmt(r['subs_per_1k'], 2)} |")
        out.append("\nFor each: make the **sequel**, the **inverse**, the **zoom-in**, and a **re-hook** (docs/06 §5).")
    else:
        out.append("No outliers yet. Keep volume up and rotate hook archetypes (docs/03 §2).")

    # Per-Short diagnosis (most recent window)
    out.append(f"\n## Diagnosis — last {len(recent)} Shorts\n")
    out.append("| ID | Date | Views | × med | Viewed % | Avg % viewed | Subs/1K | Weakest stage | Next action |")
    out.append("|---|---|---|---|---|---|---|---|---|")
    for r in reversed(recent):
        stage, hint = diagnose(r, base)
        mult = r["views"] / base["views"] if base["views"] else 0
        out.append(f"| {r.get('id','')} | {r.get('publish_date','')} | {fmt(r['views'], 0)} | {mult:.1f}× | "
                   f"{fmt(r['viewed_pct'])} | {fmt(r['avg_pct_viewed'])} | {fmt(r['subs_per_1k'], 2)} | "
                   f"**{stage}** | {hint} |")

    stage_counts: dict[str, int] = defaultdict(int)
    for r in recent:
        stage_counts[diagnose(r, base)[0]] += 1
    worst = max((s for s in stage_counts if s not in ("OK", "REACH")), key=stage_counts.get, default=None)
    if worst:
        out.append(f"\n**Most common bottleneck:** {worst} ({stage_counts[worst]} of {len(recent)} Shorts). "
                   "Focus next week's experiment here.")

    # League tables
    for key, label in (("hook_type", "Hook type"), ("pillar", "Pillar")):
        out.append(f"\n## League table — {label} (all Shorts, sorted by median views)\n")
        out.append(f"| {label} | n | Median views | Viewed % | Avg % viewed | Subs/1K |")
        out.append("|---|---|---|---|---|---|")
        for name, n, v, vp, apv, spk in league(rows, key):
            flag = "" if n >= 5 else " (n<5, low confidence)"
            out.append(f"| {name}{flag} | {n} | {fmt(v, 0)} | {fmt(vp)} | {fmt(apv)} | {fmt(spk, 2)} |")

    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv", type=Path, help="content tracker CSV")
    ap.add_argument("--window", type=int, default=30, help="Shorts in the rolling baseline (default 30)")
    ap.add_argument("--outlier", type=float, default=3.0, help="outlier threshold, x median views (default 3)")
    ap.add_argument("--markdown", type=Path, help="also write the report to this file")
    ap.add_argument("--exclude", action="append", default=[], metavar="START:END",
                    help="leave out Shorts published in this date range (YYYY-MM-DD:YYYY-MM-DD), "
                         "e.g. a period of known YouTube analytics glitches; repeatable")
    args = ap.parse_args(argv)

    if not args.csv.exists():
        print(f"error: {args.csv} not found", file=sys.stderr)
        return 1
    rows = load(args.csv)
    for spec in args.exclude:
        start, _, end = spec.partition(":")
        if not start or not end:
            print(f"error: --exclude expects START:END, got {spec!r}", file=sys.stderr)
            return 1
        before = len(rows)
        rows = [r for r in rows if not (start <= r.get("publish_date", "") <= end)]
        print(f"(excluded {before - len(rows)} Shorts published {start} to {end})")
    if not rows:
        print("No Shorts with a 'views' value yet. Add rows to the tracker after publishing.")
        return 0

    report = build_report(rows, args.window, args.outlier)
    print(report)
    if args.markdown:
        args.markdown.write_text(report, encoding="utf-8")
        print(f"(report written to {args.markdown})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
