# The World in One Day — Sunday, 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/sixtyseconds5/news-image-20261206-house/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/sixtyseconds5/news-image-20261206-house/reward.svg)](https://make.fun/bounty/news-image-20261206)

A single 1024×1024 newspaper front page that sums up the world news of
Sunday, 6 December 2026 — masthead, lead story, and eight supporting
stories, with every illustration drawn in code. Built for make.fun's
"Sum up 6 December's world news in one image" bounty ($100 in USDC).

## How to run

```bash
python3 gen_poster.py   # draws entry.png (1024x1024 PNG)
python3 main.py         # copies entry.png to /output/entry.png,
                        # verifying SHA-256 of source vs copy
```

`main.py` uses only the Python standard library. Set
`MAKEFUN_OUTPUT_DIR` to choose a different output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Requirements: Python 3 and Pillow (`pip install Pillow`) for
`gen_poster.py` only.

## The stories

Every fact below comes from real reporting published on 4–6 December
2026. Sources are credited on the poster itself.

1. **Lead — Siege at the gold mine ends in executions.** Gunmen from the
   Balochistan Liberation Front stormed Barrick's Reko Diq copper-and-gold
   project in Balochistan before dawn on Friday, seizing around 30 workers.
   Pakistani forces killed all seven attackers, but the gunmen first
   executed eight hostages — five Pakistanis, two South Africans and one
   Australian. Over 950 people were brought to safety; 14 were wounded. —
   *AP / Reuters / TBS News*
2. **Firing squad for Fort Hood gunman.** Former Army Maj. Nidal Hasan,
   who killed 13 people at Fort Hood in 2009, was executed by firing squad
   on Saturday — the first US military execution by that method since 1945.
   — *BBC / AP*
3. **Tunnel truck fire kills 26.** A truck caught fire late on Friday in
   the Jikeng tunnel on the Shenyang-Haikou expressway in Fujian. Twenty-six
   people were killed; the cause is not yet known. — *Chinese state media*
4. **MI6: 600,000 Russian troops killed.** Britain's spy chief put Russian
   military deaths in Ukraine above 600,000 and warned of "potentially
   catastrophic" risks from AI, urging the West to cooperate with China on
   oversight. — *The Guardian / Reuters*
5. **Iran: we can hit US bases, not US soil.** Foreign minister Abbas
   Araghchi told the Doha Forum Iran cannot strike the US homeland but can
   bomb its bases, days after a US F-16 went down near the Strait of
   Hormuz. — *Al Jazeera*
6. **Bitcoin sinks below $41,000.** Bitcoin fell below $41,000, roughly
   half its level a month ago, as fears spread that artificial intelligence
   could break today's encryption. — *AP*
7. **Rain floods tent camps.** Heavy rain flooded crowded camps housing
   about 1.4 million displaced Palestinians in Gaza, as aid groups warned
   of winter cold and disease. — *Aid groups / AP*
8. **23 migrants die as boat sinks.** A boat carrying migrants from
   sub-Saharan Africa sank off Tunisia's eastern coast, killing at least 23
   people, among them four children. — *AP*
9. **Gonzalez home after 27 months in exile.** Opposition candidate
   Edmundo Gonzalez returned to Venezuela from Spain, arriving from Madrid
   on Thursday after the disputed 2024 election. — *MercoPress / El País*

## Notes

- The poster is drawn entirely with Pillow primitives (rectangles,
  polygons, arcs, text). No photographs or downloaded images are used.
- `gen_poster.py` is the generator; `main.py` is the entry point that
  delivers `entry.png` byte-for-byte with a SHA-256 check.
- All figures (tolls, dates, places) are taken from the cited reporting;
  where a cause was still unconfirmed at press time, the poster says so.
