#!/usr/bin/env python3
"""Private local wedding closure reminders; no automatic messaging."""
import argparse
from datetime import date, timedelta
from tempfile import NamedTemporaryFile
from pathlib import Path
from wedding_agent import load_data, open_instinct, ROOT
import json

def reminders(data, days=7):
    today = date.today()
    for task in data.get("tasks", []):
        if task.get("status") in ("done", "cancelled"):
            continue
        try:
            due = date.fromisoformat(task.get("due", ""))
            if due > today + timedelta(days=days):
                continue
            status = "OVERDUE" if due < today else "DUE"
        except (ValueError, TypeError):
            status = "NEEDS DATE"
        yield f"{status} | {task.get('due', 'TBD')} | {task.get('title', 'Task')} | {task.get('owner', 'Unassigned')}"

def main():
    p = argparse.ArgumentParser()
    p.add_argument("command", choices=["reminders", "instinct-reminders", "add"])
    p.add_argument("--days", type=int, default=7)
    p.add_argument("--title")
    p.add_argument("--due")
    p.add_argument("--owner", default="Unassigned")
    a = p.parse_args()
    if not (ROOT / "data.json").exists():
        p.error("Create private data.json first; fictional data is not used for closure.")
    data = load_data()
    if a.command == "add":
        if not a.title or not a.due:
            p.error("--title and --due YYYY-MM-DD required")
        date.fromisoformat(a.due)
        data.setdefault("tasks", []).append(dict(title=a.title, due=a.due, owner=a.owner, status="open"))
        file = NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=ROOT, prefix="data.json.tmp-", delete=False
        )
        tmp = Path(file.name)
        try:
            with file:
                json.dump(data, file, indent=2, ensure_ascii=False)
            tmp.replace(ROOT / "data.json")
        finally:
            tmp.unlink(missing_ok=True)
        print("Task saved locally.")
        return
    rows = list(reminders(data, a.days))
    if not rows:
        print("No upcoming or overdue tasks.")
        return
    if a.command == "instinct-reminders":
        open_instinct(data, "Private reminder review for me only. Do not contact anyone or make payments. Ask before taking any action.\n" + "\n".join(rows))
    else:
        print("\n".join(rows))

if __name__ == "__main__":
    main()
