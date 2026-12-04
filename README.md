# YouTube Shorts Operating System — Road to 1M

A complete, repeatable system for building a Shorts channel that maximizes **reach**, **retention**, and **subscriber conversion**. It is designed to be run weekly, measured honestly, and improved from your own data rather than from guesswork.

> **Start here:** this system is niche-agnostic until you fill in [`docs/00-intake.md`](docs/00-intake.md). The niche, audience, competitor and goal analysis in docs 01–02 is a method plus worked scoring sheets. It becomes *your* analysis once the intake is filled in. Send it back and the pillars, hooks and roadmap can be tailored line by line.

---

## The system at a glance

```
            ┌──────────────── STRATEGY (quarterly) ────────────────┐
            │ 00 Intake → 01 Niche/Audience/Competitors → 02 Pillars│
            └───────────────────────────┬──────────────────────────┘
                                        ▼
  ┌──────────────────────── PRODUCTION (weekly) ────────────────────────┐
  │ Idea bank → 03 Script (Hook-Value-Loop) → Record → 04 Edit → QA gate │
  └───────────────────────────────┬─────────────────────────────────────┘
                                  ▼
  ┌──────────────── DISTRIBUTION (daily) ─────────────────┐
  │ 05 Publish (title, thumbnail, timing) → first-hour care │
  └───────────────────────────────┬────────────────────────┘
                                  ▼
  ┌────────────── FEEDBACK (weekly + monthly) ──────────────┐
  │ 06 Scorecard → diagnose → remix winners / kill losers    │──┐
  └──────────────────────────────────────────────────────────┘  │
                     ▲                                          │
                     └───────────── 07 Roadmap gates ◄──────────┘
```

| # | Document | What it gives you | Cadence |
|---|----------|-------------------|---------|
| 00 | [Intake](docs/00-intake.md) | The facts the rest of the system needs about your niche, audience, competitors and goals | Once, then quarterly |
| 01 | [Niche, Audience & Competitors](docs/01-niche-audience-competitors.md) | Niche scoring matrix, audience avatar, competitor teardown method, positioning statement | Quarterly |
| 02 | [Content Pillars](docs/02-content-pillars.md) | 3–4 pillar architecture, the 70/20/10 mix, series design, idea generation engines | Monthly review |
| 03 | [Scripting Framework](docs/03-scripting-framework.md) | Hook-Value-Loop structure, 12 hook archetypes, retention devices, word budgets | Every video |
| 04 | [Editing Workflow](docs/04-editing-workflow.md) | Batch pipeline, editing spec, pacing rules, QA checklist | Weekly batch |
| 05 | [Publishing System](docs/05-publishing-system.md) | Schedule, titles, thumbnails, metadata, first-hour protocol, cross-format funnel | Daily |
| 06 | [Analytics & Iteration](docs/06-analytics-and-iteration.md) | KPI tree, benchmarks, diagnosis flowchart, the winner-remix loop | Weekly / monthly |
| 07 | [Growth Roadmap](docs/07-growth-roadmap.md) | Phase gates 0 → 1K → 10K → 100K → 1M, team and monetization plan | Monthly check |
| 08 | [Platform Rules (Dec 2026)](docs/08-platform-rules-2026.md) | Current algorithm and monetization facts to build around, with sources | Re-verify quarterly |
| 09 | [Viral Research Engine](docs/09-viral-research-engine.md) | **Niche: cinematic mystery & unbelievable stories (faceless).** Formats, hooks, topics, editing style, emotional triggers, scoring and the weekly research workflow | Weekly research, monthly re-score |

### Idea bank: 200 ranked Shorts ideas
- [`ideas/200-shorts-ideas.md`](ideas/200-shorts-ideas.md): ranked by audience demand + shareability, with hook, format, trigger and *why it works* for every idea, plus a 30-Short launch slate
- [`ideas/200-shorts-ideas.csv`](ideas/200-shorts-ideas.csv): the same data, sortable in a spreadsheet
- [`ideas/ideas-source.psv`](ideas/ideas-source.psv): the source of truth. Edit it, then run `python3 tools/build_ideas.py`

### Templates & tools
- [`templates/script-template.md`](templates/script-template.md): one-page script plus pre-flight check
- [`templates/competitor-teardown.md`](templates/competitor-teardown.md): structured competitor breakdown
- [`templates/weekly-review.md`](templates/weekly-review.md): the 30-minute weekly review agenda
- [`templates/idea-bank.csv`](templates/idea-bank.csv): scored idea backlog
- [`templates/content-tracker.csv`](templates/content-tracker.csv): per-Short performance log (feeds the scorecard)
- [`tools/build_ideas.py`](tools/build_ideas.py): validates and re-ranks the idea bank and regenerates the CSV, the Markdown and the launch slate
- [`tools/shorts_scorecard.py`](tools/shorts_scorecard.py): ranks your Shorts against **your own** baseline, finds outliers to remix, and diagnoses each Short's weakest stage (hook, retention or conversion)

```bash
python3 tools/shorts_scorecard.py templates/content-tracker.csv
python3 tools/shorts_scorecard.py tools/sample/sample-tracker.csv   # demo data
```

---

## The 7 operating laws

1. **The swipe is the first vote. Win it in the first 1–2 seconds.** Nothing else matters if viewers swipe away. Visual hook + verbal hook + text hook, all landing at once.
2. **Retention is the currency.** Shorts are distributed in expanding test batches. Each batch that watches through and rewatches earns the next, larger batch.
3. **Originality is now an explicit ranking factor.** Since YouTube's October 2026 update, re-uploads and lightly edited clips lose reach. Your face, voice, opinion, data or footage is the moat. See [08](docs/08-platform-rules-2026.md).
4. **Subscribers come from a promise, not a video.** A viewer subscribes when they believe the *next* video will be good too. Series, recurring formats and a consistent identity convert. One-off viral randomness doesn't.
5. **Volume buys data, data buys quality.** Early on, publishing more gives you more tests. Later, remix proven winners. Never let volume push your quality below your own median.
6. **Compare against yourself, not against the internet.** Benchmarks get you started. Your rolling 30-Short median is the real bar.
7. **Systemize before you scale.** Every step that works twice becomes a checklist. Every checklist eventually becomes someone else's job.

## Weekly operating rhythm (solo creator, ~12–15 hrs/week)

| Day | Block | Output |
|-----|-------|--------|
| Mon | Weekly review (30 min) + ideation (60 min) | Scorecard run, 3 winners to remix, 10 new scored ideas |
| Tue | Scripting (2 hrs) | 7–10 scripts through the pre-flight check |
| Wed | Recording (2–3 hrs) | All A-roll and B-roll for the week |
| Thu | Editing batch 1 (3 hrs) | 4–5 finished Shorts |
| Fri | Editing batch 2 + QA (3 hrs) | 4–5 finished Shorts, titles and thumbnails, scheduled |
| Daily | Publish + first-hour care (15 min) | Pinned comment, replies, note any anomalies |
| Monthly | Strategy review (2 hrs) | Pillar mix adjusted, roadmap gate checked |
