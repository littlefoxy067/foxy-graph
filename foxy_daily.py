#!/usr/bin/env python3
"""FOXY contribution graph — daily loop runner.

Pattern: 37-week FOXY (7 rows, Sun-Sat) anchored Sunday 2026-12-20,
repeating every 52 weeks (364 days) so weekday alignment never drifts.
Weeks 37-51 of each cycle are the gap/margin. On-days get 8 commits.
Future/today only — never backdates. Idempotent per day via foxy.log.
"""
import argparse, datetime, json, os, subprocess, sys

ANCHOR = datetime.date(2026, 12, 20)  # Sunday
CYCLE_DAYS = 52 * 7
COMMITS = 8

def load_grid(plan_path):
    plan = json.load(open(plan_path))
    return plan["grid"]

def status_for(day, grid):
    delta = (day - ANCHOR).days
    if delta < 0:
        return False, f"{day} is before anchor {ANCHOR} — OFF"
    cycle_day = delta % CYCLE_DAYS
    week, row = divmod(cycle_day, 7)
    if week >= len(grid[0]):
        return False, f"{day} week {week} is gap/margin — OFF"
    on = grid[row][week] == "#"
    return on, f"{day} cycle week {week} row {row} pixel {'#' if on else '.'} — {'ON' if on else 'OFF'}"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--plan", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "plan.json"))
    ap.add_argument("--execute", action="store_true")
    ap.add_argument("--date", default=None, help="YYYY-MM-DD override (testing)")
    a = ap.parse_args()

    # Nairobi date regardless of runner TZ
    try:
        from zoneinfo import ZoneInfo
        today = datetime.datetime.now(ZoneInfo("Africa/Nairobi")).date()
    except Exception:
        today = datetime.date.today()
    day = datetime.date.fromisoformat(a.date) if a.date else today

    grid = load_grid(a.plan)
    on, msg = status_for(day, grid)
    print(msg)
    if not on:
        return
    print(f"{COMMITS} commits planned.")
    if not a.execute:
        print("Dry run only. Re-run with --execute.")
        return
    if day < today:
        sys.exit("Refusing to backdate commits.")
    if day > today:
        sys.exit("Refusing to future-date commits.")

    log = os.path.join(a.repo, "foxy.log")
    existing = 0
    if os.path.exists(log):
        existing = sum(1 for line in open(log) if line.startswith(f"{day} #"))
    if existing >= COMMITS:
        print(f"Already done today ({existing} entries) — skipping.")
        return
    for i in range(existing, COMMITS):
        with open(log, "a") as f:
            f.write(f"{day} #{i+1}\n")
        subprocess.run(["git", "add", "foxy.log"], cwd=a.repo, check=True)
        subprocess.run(["git", "commit", "-m", f"foxy graph {day} {i+1}/{COMMITS}"],
                       cwd=a.repo, check=True)
    print(f"Committed {COMMITS - existing} (total {COMMITS} today).")

if __name__ == "__main__":
    main()
