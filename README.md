# news-image-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Cube-666/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Cube-666/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A newspaper front page that sums up Sunday 6 December 2026's world news in a single image. The top story is the US F-16 that crashed near the Strait of Hormuz, its pilot rescued by an uncrewed drone boat while the Pentagon probes possible friendly fire, and the page also carries the day's other big stories: the militant attack on the Reko Diq mine camp in Pakistan, the tunnel fire in Fujian that killed 26, Gambia voting with glass marbles, the first US military execution since 1961, Mike Waltz named White House press secretary, US payrolls falling by 6,000, India's mehndi joining UNESCO's heritage list, floods swamping Gaza's tent camps, and Barcelona beating Celta Vigo 4–1. Every headline was checked against news reporting of 6 December 2026 before the page was laid out.

The picture itself lives in this repo as `entry.png`. Running the entry does not redraw it — `main.py` copies that finished front page into the output directory, byte for byte, after checking it passes the competition's PNG gate (valid PNG magic bytes, at most 1 MiB, at most 1024×1024 pixels). If any of those checks fails, it stops with a clear error instead of writing anything. `render.py` is the script that drew the front page (Pillow + DejaVu fonts); it is kept in the repo so the image's provenance is visible, but the entry program never runs it.

## The ten stories on the page

All ten were reported on Sunday 6 December 2026, checked against wire-service and major broadcaster reporting of the day (Reuters, Associated Press, BBC, Al Jazeera and other wire and broadcast reports):

1. **US F-16 crashes near Strait of Hormuz** — fighter jet goes down; the pilot is rescued by an uncrewed drone boat as the Pentagon probes possible friendly fire.
2. **Militants hit Reko Diq mine camp, Pakistan** — Baloch militants attack the copper-gold mine camp; eight workers are killed.
3. **Tunnel fire kills 26 in Fujian, China** — a truck tyre fire in the Jikeng highway tunnel traps travellers; 26 people die.
4. **Gambia votes with glass marbles** — voters drop marbles into drums in the presidential election; Adama Barrow seeks a third term, results due today.
5. **US military executes Nidal Hasan** — a firing squad carries out the first US military execution since 1961.
6. **Waltz named press secretary** — Trump names UN Ambassador Mike Waltz as White House press secretary from January 2027.
7. **US payrolls fall by 6,000** — American employers shed 6,000 jobs in November.
8. **Mehndi joins UNESCO heritage list** — India's henna art is added to UNESCO's Intangible Cultural Heritage list.
9. **Floods swamp Gaza tent camps** — heavy flooding swamps tent camps across Gaza.
10. **Barcelona hit Celta 4–1** — Raphinha scores twice as Barcelona beat Celta Vigo 4–1 in La Liga.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That writes `out/entry.png`, an exact copy of the front page. Leave `MAKEFUN_OUTPUT_DIR` unset and it writes to `/output` instead. Python 3.13, standard library only, no dependencies, no network access needed.

To redraw the front page from scratch (builder only, needs Pillow):

```sh
python3 render.py entry.png
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=k11s2hyb&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
