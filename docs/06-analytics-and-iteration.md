# 06 — Analytics & Iteration Loop

The algorithm doesn't tell you what it wants. Your data does. This doc turns YouTube Studio numbers into decisions.

---

## 1. The Shorts funnel (KPI tree)

```
IMPRESSIONS in the feed
   │  ① HOOK        → "Viewed vs. swiped away" %   (did they stay?)
   ▼
VIEWS
   │  ② RETENTION   → Average % viewed, retention curve, rewatches (did they finish or loop?)
   ▼
ENGAGED VIEWERS
   │  ③ RESONANCE   → Shares, comments, likes per 1K views (did it move them?)
   ▼
   │  ④ CONVERSION  → Subscribers gained per 1K views (do they want more?)
   ▼
SUBSCRIBERS ──► returning viewers ──► long-form / products
```

Find the **first broken stage** and fix that. A conversion problem can't be fixed while the hook is broken.

## 2. Where to find each metric (YouTube Studio)
| Metric | Location |
|---|---|
| Viewed vs. swiped away | Video analytics → Engagement / Overview (Shorts) |
| Average % viewed, average view duration | Video analytics → Engagement |
| Retention curve | Video analytics → Engagement → Audience retention |
| Views vs. engaged views | Video analytics (views count every start/replay since Mar 2025; engaged views use the older method) |
| Subscribers gained | Video analytics → Audience / Overview |
| Shares, comments, likes | Video analytics → Engagement |
| Traffic sources (Shorts feed, search, channel page) | Video analytics → Reach |

Export per-Short data (Studio → Analytics → Advanced mode → Content type: Shorts → Export) into `templates/content-tracker.csv`.

## 3. Starter benchmarks (heuristics, not official)

These are working ranges used by Shorts creators and vary a lot by niche and length. Use them for your first 30 Shorts, then replace them with **your own medians** (the scorecard computes these).

| Metric | Weak | OK | Strong | Excellent |
|---|---|---|---|---|
| Viewed vs. swiped away | < 60% | 60–75% | 75–85% | > 85% |
| Average % viewed (≤40 s Shorts) | < 70% | 70–90% | 90–110% | > 110% (looping) |
| Subscribers per 1K views | < 0.5 | 0.5–1.5 | 1.5–3 | > 3 |
| Shares per 1K views | < 1 | 1–3 | 3–8 | > 8 |
| Comments per 1K views | < 0.5 | 0.5–2 | 2–5 | > 5 |

## 4. Diagnosis flowchart

```
Is "viewed vs. swiped away" below your median?
 ├─ YES → HOOK PROBLEM
 │     • First frame not distinctive (static, dark, similar to feed)?
 │     • Delay before first word? Text hook missing or unreadable?
 │     • Promise too vague, or topic not interesting to a cold viewer?
 │     → Re-test the same topic with a new hook archetype (doc 03 §2)
 └─ NO → Is average % viewed below your median?
        ├─ YES → RETENTION PROBLEM
        │     • Find the drop on the retention curve: what happened 1 s before?
        │     • Slow middle? Add re-hooks; cut 20%.
        │     • Payoff too early? Move it to the end.
        │     • Too long for the idea? Shorten.
        └─ NO → Are subs per 1K views below your median?
               ├─ YES → CONVERSION PROBLEM
               │     • Off-niche topic attracting the wrong viewers?
               │     • No identity: no face, voice, series or recurring format?
               │     • No reason to expect more: add a series bridge or promise line.
               │     • Channel page doesn't sell: fix the banner, the grid and the pinned series.
               └─ NO → Is reach still low despite strong metrics?
                     • Topic ceiling too small → broaden the angle (Reach pillar)
                     • Give it time: Shorts often pick up days or weeks later
                     • Remix it with a stronger hook. The content works; the door doesn't.
```

## 5. The winner-remix loop (the engine of growth)

Every Monday:
1. Run `python3 tools/shorts_scorecard.py templates/content-tracker.csv`.
2. **Outliers** (≥3× median views, or top 10%) go on the remix list. For each, make:
   - the **sequel** ("Part 2", next item)
   - the **inverse** (opposite claim, worst instead of best)
   - the **zoom-in** (one point from it, expanded)
   - the **re-hook** (same content, new first 3 seconds, different visual), published 3–6 weeks later with new footage or a new angle so it isn't a near-duplicate
3. **Underperformers** (bottom 20% on 2+ funnel stages) go to post-mortem. Write down one lesson; don't remake them.
4. Update the **hook-type** and **pillar** league tables (the scorecard prints them). Shift next week's mix toward what's winning.

## 6. Experiment discipline
- Change **one variable** at a time (hook, length, format, pillar, time of day).
- Judge on **≥5 Shorts** per variant, not one. Shorts results vary a lot from video to video.
- Write the hypothesis in the tracker's `notes` column before publishing: e.g., `H: face-first hook beats text-first`.

## 7. Review cadence
| Cadence | Time | Inputs | Decisions |
|---|---|---|---|
| Daily | 5 min | First-hour stats | Reply to comments; note anomalies |
| Weekly | 30 min | Scorecard, [weekly review template](../templates/weekly-review.md) | Remix list, next week's mix, 1 experiment |
| Monthly | 2 hrs | Month-over-month medians, pillar table, subs per 1K | Pillar rebalance, cadence, roadmap gate check |
| Quarterly | Half day | Intake re-check, competitor re-scan, platform rules | Positioning, new series, hires, monetization |
