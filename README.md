# World news of 5 December 2026, in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/kakashihcm/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/kakashihcm/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

My entry for the make.fun bounty "Sum up 5 December's world news in one image": https://make.fun/bounty/news-image-20261205

It is a single 1024×1024 illustrated front page, drawn with Pillow and DejaVu
fonts. The masthead names the day — Saturday, 5 December 2026 — and the page
carries 13 sourced stories across 6 continents, each with its own small drawn
scene, led by the F-16 lost near the Strait of Hormuz and the drone boat that
rescued its pilot.

## What happened that day

1. **Strait of Hormuz (lead)** — a US F-16 goes down near the strait in the
   Iran war; the pilot ejects off Oman and an unmanned Saronic Corsair boat
   picks him up. Trump says the pilot is "in good shape"; the cause is under
   investigation.
2. **Indonesia** — Papua independence-anniversary riots leave 62 dead, 69
   injured and about 11,000 displaced; police blame fake news for fuelling
   the violence.
3. **Russia** — a powder charge detonates in a conventional-munitions shop at
   the Sarov nuclear-weapons research centre, killing five staff; officials
   say there is no radiation leak.
4. **Diplomacy** — Putin will skip Trump's 14–15 December G20 summit in
   Florida; Lavrov leads Russia's delegation.
5. **Europe** — outgoing ECB chief Christine Lagarde is elected chair of the
   World Economic Forum, to take over in March.
6. **China** — a truck fire in Fujian's Jikeng tunnel kills 26.
7. **Korea** — Kim Jong-un returns home from China saying ties are at a
   "new level".
8. **Ukraine war** — the EU releases €1.8 billion for Ukraine's air defence
   as Kyiv strikes bases in Crimea.
9. **United States** — the Supreme Court refuses to halt the firing-squad
   execution of Fort Hood shooter Nidal Hasan, the first US military
   execution since 1961.
10. **Mediterranean** — a migrant boat sinks off Tunisia, 23 dead.
11. **India** — the RBI hikes its repo rate 50 points to 6% against
    inflation; onion prices tumble 41% in a month.
12. **Gaza** — a winter storm floods shelters and destroys 71 schools and
    hundreds of makeshift classrooms.
13. **Sport & nature** — Gukesh and Sindarov draw in the world chess
    championship; four cheetah cubs at Kuno lift India's cheetahs to 66.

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
