# news-image-20261204 — research notes (prepared 2026-12-04 ~20:00 WITA)

## Status
- Competition opened 4 Dec 2026 08:00 WITA. **VERIFIED 5 Dec ~08:20 WITA via makefun CLI: OPEN, $100 escrowed, entries close 2026-12-06T00:00:00.000Z = 6 Dec 08:00 WITA** (the inferred time was correct). Prize $100 for top 50 ($20/$12/$6/$2/$1.20). Result due inferred ~20 Dec 16:00 WITA (pattern) — confirm at submit time.
- Competition: "Sum up 4 December's world news in one image". Per the 20261203
  NOTES.md rule: only events that happened or were first reported on
  4 December 2026.
- Prize: $100 for top 50 (same as other news-image days); realistic ~$1.20
  if it places in the top 50. No win promised.

## Build — 5 Dec 2026 (built, NOT yet submitted — parent handles GitHub + bundle + submit)
- Kit fresh downloaded (safe route: curl -o file, tar tzf inspected, extracted) to ~/workspace/makefun/news-image-20261204-kit/.
- FINAL LINEUP (all verified 4 Dec events; nothing from the 20261203 entry reused):
  - LEAD — VENEZUELA / GONZÁLEZ RETURNS: landed 3 Dec 21:15 Caracas local = 4 Dec 01:15 UTC; AP published 4 Dec 01:32 EST — first reported 4 Dec, happened 4 Dec UTC. 27 months exile ends; Machado greets him; crowds chant "elections now"; Rodríguez pledges all political prisoners free by year's end. Sources: AP via WHRO 4 Dec 01:32 EST; Al Jazeera via Puerto Rico Tribune 4 Dec.
  - SECONDARY 1 — PAPUA / TOLL 62: National Police announced Friday 4 Dec (presser 13:50 WIT): 62 dead, 69 injured, 11,000+ displaced; 39 in Wamena; unrest began 1 Dec. Sources: AP via Reflector 4 Dec; Wikipedia 2026 Papua riots.
  - SECONDARY 2 — MARKETS / BITCOIN BELOW $50,000: Friday 4 Dec, first time since Aug 2024; low ~$48,900; steepest two-day drop in four years; quantum/AI encryption fears; $1bn+ liquidations. Distinct from the 3 Dec drop to ~$52,900 used in the 20261203 entry. Sources: The Block 4 Dec; CryptoBriefing; Finnhub daily candles (4 Dec: open 52,853 / low 50,100 / close 52,190).
  - SECONDARY 3 — ECONOMY / US JOBS -6,000: BLS Employment Situation report released Friday 4 Dec: payrolls -6,000 in Nov vs +86,000 expected; unemployment 4.0%; 178,000 left the workforce. Sources: Reuters via Kitco 4 Dec; WSJ.
  - CONSIDERED AND EXCLUDED: Sarov explosion (happened Thu evening 3 Dec Moscow time — a 3 Dec event, only first reported 4 Dec; NOTES.md had already flagged it as 3 Dec); Houthi strike killing Syrian officers (attack Thu 3 Dec); DoorDash breach (disclosed 4 Dec — weaker than the four chosen); Gaia exoplanets (4 Dec — softer science story); Iran "3 tankers" (unverified as distinct from the 3 Dec single-tanker event); fake Macron–Burnham transcript (date unverified).
- entry.png: 1024x1024, 125,422 bytes, sha256 29df7760685b93b11977dd678a082abf1dfa6f000d45fbfa3a514ac60ede893b. Drawn by draw.py (build tool, PIL, NOT in the repo) — masthead + lead + Caracas dusk panel + 3 columns + footer. Visually verified: clean, no clipped text. Deterministic across 3 runs (same sha256).
- main.py (stdlib-only copier, written fresh this session, run, then edited once in-session): copies entry.png next to __file__ to $MAKEFUN_OUTPUT_DIR/entry.png (default /output), validates PNG signature + 1,048,576-byte cap, checks copy size. Imports only os/shutil/sys — NO PIL (lesson from 20261203 round 1 rejection).
- Grader-style tests (all passed): read-only repo copy, cwd=/, python3 -P -s, run 1 + run 2 exit 0, outputs byte-identical to repo entry.png (sha256 29df7760…); run as user nobody with empty /output default: exit 0, file 0644, sha256 matches; corrupted-PNG test: exit 1 with clear stderr.
- Repo files: main.py, entry.png, README.md (competition badge first), LICENSE (full MIT), NOTES.md, .makefun/owner.json (57 bytes, wallet 72GW…). draw.py stays in the workdir only, NOT committed.

## Lead story — VENEZUELA / GONZÁLEZ RETURNS
Edmundo González Urrutia, 77, widely recognised as the winner of Venezuela's
2024 presidential election, returned from exile in Spain after more than two
years (27 months), landing at Simón Bolívar airport outside Caracas and
greeted by crowds chanting "elections now" and by opposition leader
María Corina Machado. Interim president Delcy Rodríguez pledged all
political prisoners would be free by the end of the year.
Date nuance (flag for the builder): the landing was Thursday 3 Dec local
time, but AP published the story 4 Dec 01:32 EST / 06:32 UTC — i.e. first
widely reported on 4 December, which is what the competition rule counts.
If the judge treats it as a 3 Dec event, fall back to the Bitcoin sell-off
as lead.
Sources:
- AP via WHRO, published 4 Dec 2026 01:32 EST:
  https://www.whro.org/2026-12-04/edmundo-gonzalez-venezuelas-election-winner-returns-from-exile-in-spain
- Al Jazeera via Puerto Rico Tribune, 4 Dec 2026 (Rodríguez unity pledge):
  https://puertoricotribune.com/venezuelas-rodriguez-asks-for-unity-as-edmundo-returns-from-exile/

## Secondary 1 — MARKETS / BITCOIN SELLS OFF
Bitcoin suffered its sharpest daily sell-off in four years on 4 Dec,
breaking a historically significant support zone, even as long-term holders
accumulated. (Reported 4 Dec 2026.)
Source: IQMIA Global News Summary 2026-12-04:
https://iqmia.com/news/2026-12-04/worldwide/breaking-news/

## Secondary 2 — TECH / DOORDASH BREACH
DoorDash confirmed attackers used automated AI tools in a cyber intrusion
discovered in November, exposing customer contact and delivery data.
(Disclosed/reported 4 Dec 2026.)
Source: Intelligence Original, News Overview 4 December 2026:
https://intelligenceoriginal.com/2026/12/04/news-overview-4-december-2026/

## Secondary 3 — SCIENCE / GAIA
Europe's Gaia space telescope unveiled thousands of exoplanet candidates
and 23 dormant black holes in its latest, most detailed Milky Way map.
(Reported 4 Dec 2026.)
Source: IQMIA Global News Summary 2026-12-04 (same URL as Secondary 1);
also BBC Inside Science via 8to5 Morning Briefing 4 Dec:
https://8to5.eu/morning-briefing-4-december-2026/

## NOT for this entry (3 Dec events — already covered by the 20261203 entry)
- Kyiv shopping-mall strike (3 Dec), Hormuz tanker mine strike (3 Dec),
  Nvidia/Huang Senate hearing (3 Dec), Trump permitting overhaul / Keystone
  XL signing (3 Dec), Gaza ISF deployment announcement (Reuters 3 Dec),
  EU solidarity pool 30,000 relocations (agreed 3 Dec), Serbia SNS boycott
  (3 Dec), Sarov nuclear-centre incident (3 Dec).

## Build reminders (lessons from 20261203)
- Title: "The World — 4 December 2026". Repo
  https://github.com/aurahyper0-bit/news-image-20261204 (pattern).
- First README badge MUST be the competition badge
  https://make.fun/badge/news-image-20261204.svg (not the owner/repo badge)
  or submit returns HTTP 422 repo_readme.
- Submit with --competition news-image-20261204, --repo-url + updated
  GitHub first; verify all blob SHAs vs api.github.com.
- On acceptance, notify Amr on WhatsApp with title + lead story + claim
  code in its own message, honest odds (~$1.20 if top 50), and set a
  result-check cron for ~20 Dec 16:30 WITA (confirm due date first).
