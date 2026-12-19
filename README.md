# FOXY contribution graph 🦊

Spells **FOXY** in green squares, sized for GitHub's real graph: **52 visible weeks × 7 rows**.

- **FOXY width:** 37 weeks (7-wide letters, 3-column spacing) — leaves margin inside the 52-week window
- **Height:** full 7 rows, top (Sun) to bottom (Sat), single-pixel strokes for readability at square size
- **Start:** Sunday 2026-12-20 · **Last pixel:** 2027-09-04 · 61 on-days × 8 commits = 488 total
- Future days only — no backdating. Miss a day = that pixel stays dim.
- At completion FOXY occupies the rightmost 37 columns of the rolling 52-week window; ~8 weeks later it sits centred, as in `preview.html`.

```
#######....#####....#.....#...#.....#
#.........#.....#....#...#.....#...#.
#.........#.....#.....#.#.......#.#..
######....#.....#......#.........#...
#.........#.....#.....#.#........#...
#.........#.....#....#...#.......#...
#..........#####....#.....#......#...
```

## Files
- `preview.html` — 52-column GitHub-style preview, hover squares for dates
- `plan.json` — every on-day + commit count
- `run_today.py` — daily runner, dry-run by default

## Setup
1. Create a dedicated repo (e.g. `littlefoxy067/foxy-graph`), clone it.
2. Make sure git email = your GitHub email (else squares don't count).
3. Run daily:
   ```
   python3 run_today.py --repo ~/foxy-graph-repo            # dry run
   python3 run_today.py --repo ~/foxy-graph-repo --execute  # commit + push
   ```
   Automate with cron / GitHub Actions schedule so it fires on on-days.

## Honest caveats
- Graph counts **all** your repos. Commits on OFF days fill background pixels and blur the letters — keep off-days low, or accept a noisy background (your graph is already busy Aug–Dec).
- Shading is relative: 8/day should read dark green, but if you do 20+ real commits another day, contrast shifts. Tune `commits` in plan.json.
- Private repo commits count if "Private contributions" is on in profile settings.

## Daily loop (GitHub Actions)
`.github/workflows/foxy-graph.yml` runs daily 06:17 Africa/Nairobi.
`foxy_daily.py` computes the pixel from the grid anchored 2026-12-20,
repeating every 52 weeks (364 days) forever — FOXY on loop.
On-days: 8 commits authored as littlefoxy067 (noreply email, so squares count).
Off-days/gap weeks: no commits. Idempotent if re-run same day.
