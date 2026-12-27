#!/usr/bin/env python3
"""Watch the antops jobs for the issues of a coordination plan.

Used by the `coordinate-watch` prompt, through Claude Code's Monitor tool: every line this prints in
`watch` mode wakes the agent, so it prints only changes worth looking at and is otherwise silent.

    coordinate-watch.py snapshot ISSUE...
        One JSON line per issue: its antops jobs, newest first, with only the fields that matter
        for a status table. An issue that has never been submitted has an empty job list.

    coordinate-watch.py watch --state FILE [--interval SECONDS] [--stuck-hours HOURS] ISSUE...
        Poll `antops list --json` and print one line for each change to a job of these issues:
        a new job, a change of state, verdict or Linear status, an overdue notice, a waiting
        error, or a job that has been running longer than --stuck-hours. That last line is not
        printed for a job type antops sends its own overdue notice for, such as a testnet run,
        since those run for hours when all is well. Lines that need the user start with
        `ATTENTION:`. The last seen state is kept in FILE, so a restarted watch
        reports what changed while it was down and nothing twice. The first watch on a new FILE
        takes a baseline and prints one line saying so.

Jobs are matched on their issue, and also on `migration_issue`, so the maintenance run antops queues
for a merged change's registry migration is reported against the plan issue that carried it.
"""

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import tempfile
import time

TRACKED = (
    "state",
    "verdict",
    "linear_status",
    "overdue_notified_at",
    "waiting_on",
    "waiting_error",
    "acknowledged_at",
)
BAD_STATES = {"failed", "stalled", "needs_review", "canceled"}
# Types antops has its own overdue tripwire for. They run for hours when all is well, so the
# --stuck-hours line would fire on every one of them. antops's notice, printed as `overdue`,
# covers them.
OWN_TRIPWIRE = {"testnet-run", "maintenance-run", "research"}
BAD_VERDICTS = {"FAIL", "FAILED", "BLOCKED", "ABANDONED", "CI-FAILING", "NOT-REVIEWED", "WARN"}


def say(line):
    print(line, flush=True)


def load_jobs(issues):
    out = subprocess.run(
        ["antops", "list", "--json"], capture_output=True, text=True, timeout=60
    )
    if out.returncode != 0:
        lines = (out.stderr or out.stdout).strip().splitlines()
        raise RuntimeError(lines[-1] if lines else f"exit {out.returncode}")
    jobs = {}
    for job in json.loads(out.stdout)["jobs"]:
        if job["issue"] in issues or job.get("migration_issue") in issues:
            jobs[str(job["id"])] = job
    return jobs


def label(job):
    name = f"{job['issue']} {job['type']} job {job['id']}"
    if job.get("migration_issue"):
        name += f" (migration run for {job['migration_issue']})"
    return name


def tracked(job):
    rec = {k: job.get(k) for k in TRACKED}
    rec["waiting_on"] = sorted(map(str, rec["waiting_on"] or []))
    return rec


def parse_time(value):
    if not value:
        return None
    return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))


def describe_new(job):
    bits = [f"{label(job)} submitted, {job['state']}"]
    if job.get("verdict"):
        bits.append(f"verdict {job['verdict']}")
    if job.get("waiting_on"):
        bits.append(f"waiting on {', '.join(map(str, job['waiting_on']))}")
    attention = job["state"] in BAD_STATES or job.get("verdict") in BAD_VERDICTS
    return attention, "; ".join(bits)


def describe_change(job, old, new):
    bits, attention = [], False
    for key in TRACKED:
        if old.get(key) == new.get(key):
            continue
        if key == "state":
            bits.append(f"state {old[key]} -> {new[key]}")
            attention |= new[key] in BAD_STATES
        elif key == "verdict":
            bits.append(f"verdict {new[key]}")
            attention |= new[key] in BAD_VERDICTS
        elif key == "linear_status":
            bits.append(f"Linear {old[key]} -> {new[key]}")
        elif key == "overdue_notified_at" and new[key]:
            bits.append("overdue")
            attention = True
        elif key == "waiting_on":
            bits.append(f"waiting on {', '.join(new[key]) or 'nothing'}")
        elif key == "waiting_error" and new[key]:
            bits.append(f"waiting error: {new[key]}")
            attention = True
        elif key == "acknowledged_at" and new[key]:
            bits.append("acknowledged")
    if not bits:
        return False, None
    if new["state"] in BAD_STATES and job.get("note"):
        bits.append(f"note: {job['note']}")
    return attention, f"{label(job)}: " + "; ".join(bits)


def save(path, state):
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(os.path.abspath(path)))
    with os.fdopen(fd, "w") as f:
        json.dump(state, f)
    os.replace(tmp, path)


def watch(args):
    issues = set(args.issues)
    state = None
    if os.path.exists(args.state):
        with open(args.state) as f:
            state = json.load(f)
    failing = False
    while True:
        try:
            jobs = load_jobs(issues)
        except Exception as exc:  # antops down, a bad read: report once, keep polling
            if not failing:
                say(f"ATTENTION: watcher cannot read antops: {exc}")
                failing = True
            time.sleep(args.interval)
            continue
        if failing:
            say("watcher: antops readable again")
            failing = False

        now = dt.datetime.now(dt.timezone.utc)
        if state is None:
            state = {"jobs": {i: tracked(j) for i, j in jobs.items()}, "stuck": []}
            save(args.state, state)
            say(f"watcher: baseline taken, {len(jobs)} jobs across {len(issues)} plan issues")
            time.sleep(args.interval)
            continue

        lines = []
        for jid, job in sorted(jobs.items(), key=lambda kv: int(kv[0])):
            new = tracked(job)
            old = state["jobs"].get(jid)
            if old is None:
                lines.append(describe_new(job))
            else:
                attention, text = describe_change(job, old, new)
                if text:
                    lines.append((attention, text))
            state["jobs"][jid] = new

            claimed = parse_time(job.get("claimed_at"))
            if (
                job["state"] == "running"
                and job["type"] not in OWN_TRIPWIRE
                and claimed
                and now - claimed > dt.timedelta(hours=args.stuck_hours)
                and jid not in state["stuck"]
            ):
                hours = (now - claimed).total_seconds() / 3600
                lines.append((True, f"{label(job)} has been running for {hours:.1f}h"))
                state["stuck"].append(jid)

        for attention, text in lines:
            say(("ATTENTION: " if attention else "") + text)
        if lines:
            save(args.state, state)
        time.sleep(args.interval)


def snapshot(args):
    jobs = load_jobs(set(args.issues))
    keep = (
        "id", "type", "state", "verdict", "linear_status", "note", "submitted_at",
        "claimed_at", "resolved_at", "waiting_on", "waiting_error", "overdue_notified_at",
        "migration_issue", "repo", "ran_model", "log_path",
    )
    for issue in args.issues:
        mine = [j for j in jobs.values() if issue in (j["issue"], j.get("migration_issue"))]
        mine.sort(key=lambda j: j["id"], reverse=True)
        rows = [{k: j.get(k) for k in keep if j.get(k) not in (None, [], "")} for j in mine]
        reviews = [j for j in mine if j["type"] == "review" and j["issue"] == issue]
        say(json.dumps({
            "issue": issue,
            "review_rounds": len(reviews),
            "jobs": rows,
        }))


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("snapshot")
    s.add_argument("issues", nargs="+")
    w = sub.add_parser("watch")
    w.add_argument("--state", required=True)
    w.add_argument("--interval", type=float, default=60)
    w.add_argument("--stuck-hours", type=float, default=3)
    w.add_argument("issues", nargs="+")
    args = p.parse_args()
    try:
        watch(args) if args.cmd == "watch" else snapshot(args)
    except KeyboardInterrupt:
        sys.exit(0)


if __name__ == "__main__":
    main()
