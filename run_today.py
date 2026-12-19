#!/usr/bin/env python3
"""Make today's FOXY-graph commits in a dedicated repo.

Dry-run by default. Future/today only — never backdates.
Usage:
  python3 run_today.py --repo ~/foxy-graph-repo            # dry run
  python3 run_today.py --repo ~/foxy-graph-repo --execute  # commit + push
Run once a day (cron / Task Scheduler / GitHub Actions schedule).
"""
import argparse, datetime, json, os, subprocess, sys

def sh(repo, *args):
    subprocess.run(args, cwd=repo, check=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True, help="path to dedicated git repo clone")
    ap.add_argument("--plan", default=os.path.join(os.path.dirname(__file__), "plan.json"))
    ap.add_argument("--execute", action="store_true", help="actually commit and push")
    ap.add_argument("--date", default=None, help="override date YYYY-MM-DD (testing; past dates refused with --execute)")
    a = ap.parse_args()

    today = datetime.date.fromisoformat(a.date) if a.date else datetime.date.today()
    plan = json.load(open(a.plan))
    entry = next((d for d in plan["days"] if d["date"] == today.isoformat()), None)

    if entry is None:
        print(f"{today} is an OFF day — no commits. Keep other commits low today.")
        return
    print(f"{today} is ON: {entry['commits']} commits planned.")
    if not a.execute:
        print("Dry run only. Re-run with --execute to commit + push.")
        return
    if today < datetime.date.today():
        sys.exit("Refusing to backdate commits.")
    if not os.path.isdir(os.path.join(a.repo, ".git")):
        sys.exit(f"{a.repo} is not a git repo. Clone your dedicated repo first.")

    log = os.path.join(a.repo, "foxy.log")
    for i in range(entry["commits"]):
        with open(log, "a") as f:
            f.write(f"{today} #{i+1}\n")
        sh(a.repo, "git", "add", "foxy.log")
        sh(a.repo, "git", "commit", "-m", f"foxy graph {today} {i+1}/{entry['commits']}")
    sh(a.repo, "git", "push")
    print("Pushed.")

if __name__ == "__main__":
    main()
