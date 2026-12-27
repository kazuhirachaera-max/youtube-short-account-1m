# 08 — Platform Rules to Build Around (as of December 2026)

YouTube changes Shorts rules often. This page lists the rules this system relies on, how sure each one is, and where it came from. **Re-verify quarterly** in YouTube Help and the YouTube Official Blog before acting on any number.

Status key: ✅ well established · ⚠️ reported in 2026 press, verify against YouTube's own pages before relying on exact figures

---

## 1. Format

| Rule | Status | Notes |
|---|---|---|
| Shorts can be up to **3 minutes** (vertical or square) | ✅ | Since Oct 2024. Longer doesn't mean better; test against your 20–40 s baseline. |
| **Views** count every start/replay; **engaged views** use the older, stricter method | ✅ | Change from 31 Mar 2025. Monetization and eligibility use engaged views. |
| **Custom thumbnails for Shorts** | ⚠️ | Rolled out to Partner Program creators in July 2026. In December 2026 YouTube's CEO reportedly said **all creators** can now set a custom Short cover, on desktop or mobile. |
| **Shorts view-count glitch (Dec 2026)** | ⚠️ | Creators reported Shorts showing 0 views or sudden drops in views and impressions from early December. TeamYouTube acknowledged it and said on 21 Dec that the technical issue was fixed; some creators still report drops after that. **Don't judge, delete or re-upload Shorts based on numbers from roughly 2–24 Dec 2026**, and exclude that window from baselines (`shorts_scorecard.py --exclude 2026-12-02:2026-12-24`). |
| New creation features (Dec 2026) | ⚠️ | "Make with AI" in Effect Maker (build a Shorts effect from a text prompt); GIFs in comments, including on Shorts; a limited Android test of "Help me edit" (editing by chat). |

## 2. Recommendation: the originality update

| Rule | Status | Notes |
|---|---|---|
| Shorts recommendations "further prioritize original content" and **reduce the reach** of content re-uploaded from other creators without meaningful additions | ⚠️ (widely reported) | Reported 1–2 Oct 2026. Clipping isn't banned; adding your own commentary or point of view is the recommended path. Minor technical edits and template swaps don't count. |
| Reused content policy (monetization) | ✅ | Content that reuses others' material without significant original commentary or modification can be ineligible for monetization. |
| Inauthentic (mass-produced, repetitive) content policy | ✅ | Formerly "repetitious content." Templated, near-identical mass uploads are at risk. |

**How this system responds:** the mandatory originality layer (doc 03 §5), the face/voice/opinion-led pillar design (doc 02), and the remix rules (doc 06 §5) all require new footage or a new angle, never near-duplicates.

## 3. Monetization (YouTube Partner Program)

| Rule | Status | Notes |
|---|---|---|
| Shorts ad revenue is pooled; **creators receive 45%** of their allocated share | ✅ | Allocation is based on each creator's share of engaged views (by country). Music licensing costs are deducted first. |
| **Current full-YPP entry**: 1,000 subs + 4,000 public watch hours (12 mo) **or** 10M public Shorts views (90 days) | ✅ (until changed) | |
| **Lower tier (fan funding)**: 500 subs + 3 public uploads (90 days) + 3,000 watch hours **or** 3M Shorts views (90 days) | ✅ (availability varies by country) | Unlocks memberships, Supers and Shopping, not ad revenue. Reported to stay unchanged in 2027. |
| **Reported changes from 1 Feb 2027**: new applicants need 1,000 subs + **8,000** qualified watch hours **or 20M qualified Shorts views (90 days)**; reported requirement of **10M qualified Shorts views per rolling 90 days** to keep earning from the Shorts pool; existing members grandfathered | ⚠️ | Reported Aug 2026. Press accounts differ on the ongoing threshold and on who is grandfathered. Read the official YPP Help page before planning revenue around it. |
| Reported pilot paying some invited creators a minimum for posting a set number of Shorts per month | ⚠️ | Reported Oct 2026. Invitation only. |

**Strategic implication:** if the 2027 thresholds hold, **apply to YPP as soon as you qualify under current rules**, because members are reported to be grandfathered. Either way, don't make AdSense your only revenue. Shorts RPMs are typically a fraction of long-form RPMs, which is why the roadmap adds affiliates, sponsors, products and long-form from Phase 2–3.

## 4. Other policies to respect
- **Altered or synthetic content disclosure** is required for realistic AI-generated or altered media.
- **Music:** use YouTube's audio library or licensed tracks. Copyrighted music can share or divert revenue, or block the video.
- **Fake engagement** (bought views or subscribers, sub-for-sub) violates policy and corrupts your analytics.
- **Made for Kids** settings disable comments and limit features. Set them accurately.

---

## Sources (2026 reporting; checked 4 Dec 2026, updated 27 Dec 2026)
- [YouTube updates Shorts algorithm to put more focus on original content — Social Media Today](https://www.socialmediatoday.com/news/youtube-updates-shorts-algorithm-to-put-more-focus-on-original-content/831976/)
- [YouTube changes Shorts algorithm to favour original videos — Vanguard](https://www.vanguardngr.com/2026/10/youtube-changes-shorts-algorithm-to-favour-original-videos/)
- [YouTube Alters 'Shorts' Algorithm For Originality — MediaPost](https://www.mediapost.com/publications/article/418466/youtube-alters-shorts-algorithm-for-originality.html?edition=144047)
- [2026 YouTube Algorithm Updates: Month-by-Month Guide — AIR Media-Tech](https://air.io/en/trending/youtube-algorithm-in-2026-month-by-month-changes-that-affect-your-views)
- [YouTube Partner Program updates 2027 — YouTube Official Blog](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/)
- [YouTube hopes stricter ad eligibility requirements will make Shorts revenue "meaningful" — Tubefilter](https://www.tubefilter.com/2026/08/10/youtube-partner-program-ad-eligibility-requirements-shorts/)
- [YouTube tightens monetisation rules — exchange4media](https://www.exchange4media.com/industry-briefing-news/youtube-sets-10-million-shorts-views-for-monetisation-from-2027-157245.html)
- [YouTube Partner Program overview & eligibility — YouTube Help](https://support.google.com/youtube/answer/72851)
- [Shorts show 0 views or sudden drop in views — YouTube Help Community](https://support.google.com/youtube/thread/482113939?hl=en)
- [New Shorts get almost no Shorts feed views since Dec 2, 2026 — YouTube Help Community](https://support.google.com/youtube/thread/480325691/new-shorts-get-almost-no-shorts-feed-views-since-dec-2-2026?hl=en)
- [YouTube confirms Shorts 0-views glitch — Buzzincontent](https://www.buzzincontent.com/news/youtube-shorts-showing-0-views-youtube-confirms-glitch-and-says-a-fix-is-coming-12932544)
- [YouTube updates, December 2026 — The Influencer Program](https://theinfluencerprogram.com/news/topic/youtube/)
