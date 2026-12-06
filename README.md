# Saturday, 5 December 2026 — the world in one day, in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/kakashihcm/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/kakashihcm/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

My entry for the make.fun bounty "Sum up 5 December's world news in one image": https://make.fun/bounty/news-image-20261205

It is a single 1024×1024 illustrated front page, drawn with Pillow and DejaVu
fonts. The masthead names the day — Saturday, 5 December 2026 — and the page
carries 29 dated stories across 5 continents (Asia, Europe, Africa, North
America, Oceania): one big drawn lead scene, twelve smaller scene cards, a
world-map strip whose pins carry the story numbers, a date-check band that
separates what happened on the day from what was only reported on it, and
sixteen sourced briefs. Unconfirmed claims are marked as reported.

## What happened that day

1. **Strait of Hormuz (lead)** — a US F-16 goes down near the strait on
   Friday in the Iran war; the pilot ejects off Oman and an unmanned boat
   picks him up, "in good shape". Iran claims friendly fire by another F-16;
   the cause is under investigation (CENTCOM/AP/Reuters).
2. **Indonesia** — Papua independence-anniversary riots leave 62 dead, 69
   injured and about 11,000 displaced; fake news is blamed for fuelling the
   violence (AP/AFP).
3. **Russia** — a powder charge detonates at the Sarov nuclear-weapons
   research centre, killing five staff; officials say there is no radiation
   leak (AP).
4. **Diplomacy** — Putin will skip Trump's 14–15 December G20 summit in
   Florida; Lavrov leads Russia's delegation.
5. **Europe** — outgoing ECB chief Christine Lagarde is chosen unanimously
   on Friday to chair the World Economic Forum, starting in March
   (WEF/Reuters).
6. **China** — a truck fire in Fujian's Jikeng tunnel kills 26; the driver
   is arrested (CCTV/Al Jazeera).
7. **Korea** — Kim Jong-un returns home from China saying ties are at a
   "new level".
8. **Ukraine war** — the EU releases €1.8 billion for Ukraine's air defence
   as Kyiv strikes bases in Crimea.
9. **United States** — Nidal Hasan is executed by firing squad at Fort Hood,
   the first US military execution since 1961, after the Supreme Court
   refuses a delay (AP/BBC).
10. **Mediterranean** — a migrant boat sinks off Tunisia, 23 dead.
11. **India** — the RBI hikes its repo rate 50 points to 6%; onion prices
    tumble 41% in a month.
12. **Gaza** — a winter storm floods shelters; 71 schools destroyed.
13. **Sport & nature** — Gukesh and Sindarov draw in the world chess
    championship; four cheetah cubs at Kuno lift India's cheetahs to 66.
14. **Gambia** — voters drop marbles into drums as President Barrow seeks a
    third term against Darboe and Bensouda; results due Sunday (AP/Reuters).
15. **Saudi Arabia** — a Houthi ballistic missile fired toward Riyadh is
    intercepted; a pier at Farasan port is hit, no injuries (Reuters).
16. **Pakistan** — BLF gunmen storm the Reko Diq copper-gold mine, taking
    about 30 hostages and killing 8; about 950 people are rescued
    (CNN/AP/Reuters).
17. **Ukraine** — air defence downs all 25 cruise missiles in an overnight
    strike; 123 drones attack, ballistic missiles hit Kyiv and the Kaniv
    dam, 4 killed (Reuters).
18. **Claim/disputed** — Iran says it seized a US unmanned vessel in the
    strait overnight; CENTCOM denies it (Press TV/WSJ).
19. **Unverified** — Iran claims tankers hit mines and caught fire in
    Hormuz; none are named (IRGC via Reuters/AP).
20. **Qatar** — at the Doha Forum, leaders voice frustration at the unclear
    US–Iran war exit; Iran's foreign minister warns things can go out of
    control "at any moment" (AP).
21. **United Kingdom** — MI6 chief Metreweli warns at Doha about AI risks,
    cyber disruption and Russian activity (AP).
22. **United States** — Mike Waltz is named White House press secretary
    from 1 January (AP).
23. **Space** — China's Tianwen-2 samples asteroid Kamoalewa from 30 metres
    away, ahead of a 2027 return.
24. **Zambia** — generic lenacapavir HIV prevention at about $40 per person
    a year reaches some 190,000 people, with Uganda and Zimbabwe next
    (Global Fund/Unitaid).
25. **Technology** — Cognition raises over $3 billion at a $78 billion
    valuation as its Devin coding agent spreads to banks like Citi.
26. **United States** — November payrolls fall by 6,000; unemployment is
    4.0% (BLS).
27. **Ukraine** — an FPV drone by a Christmas tree in Zaporizhzhia wounds
    six people, including two children (ISW/Kyiv Post).
28. **United States** — John Bolton is sentenced to six months in prison in
    the classified-information memoir case (AP).
29. **Croatia** — hundreds of dachshunds join a Christmas parade in Zagreb
    (AP).

## How the entry works

`tools/render.py` draws `entry.png` (1024×1024, well under the 1 MiB limit)
deterministically — same bytes on every run. `main.ts` is the entrypoint: it
copies `entry.png` into the output folder, creating that folder only when it
is missing and never deleting it, so two runs always produce identical
output.

## Running it

Draw the image again (only needed when rebuilding it):

```sh
python3 tools/render.py
```

Run the entrypoint (the grader runs it with `/output` as the output folder):

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
```

## What's in here

- `entry.png` — the finished front page (1024×1024 PNG).
- `main.ts` — entrypoint: copies `entry.png` to the output folder.
- `tools/render.py` — the script that draws the front page.
- `LICENSE` — MIT license.
