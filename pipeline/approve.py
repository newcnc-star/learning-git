#!/usr/bin/env python3
"""Human-approval hard gate: promote only [x]-checked drafts from staging to reports.

Two independent gates (Swiss Cheese / GitHub required checks + required reviews):
  1) machine: verify.py --staging must pass for ALL drafts (fail-closed)
  2) human: staging/review.md must have [x] on each draft to approve
Then rebuild index -> full verify -> commit -> push (API fallback) -> raw check.

One-shot, no daemon. Nothing ships without an explicit [x].
Usage: python3 pipeline/approve.py
"""
import pathlib
import re
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
STAGING = ROOT / "staging"
REPORTS = ROOT / "reports"
REVIEW = STAGING / "review.md"
REMOTE = "https://github.com/newcnc-star/learning-git.git"


def run(cmd, cwd=ROOT):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    out = (p.stdout + p.stderr).strip()
    if out:
        print(out)
    return p.returncode, out


def fm_id(p):
    m = re.match(r"^---\n(.*?)\n---\n", p.read_text(encoding="utf-8"), re.S)
    if not m:
        return p.stem
    for line in m.group(1).splitlines():
        if line.startswith("id:"):
            return line.split(":", 1)[1].strip()
    return p.stem


def approved_ids():
    if not REVIEW.is_file():
        return None
    ids = set()
    for line in REVIEW.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*\[x\]\s*\|\s*([^|]+?)\s*\|", line, re.I)
        if m:
            ids.add(m.group(1).strip())
    return ids


def main():
    drafts = sorted(p for p in STAGING.glob("*.md") if p.name != "review.md")
    if not drafts:
        print("APPROVE BLOCKED: no staging drafts")
        return 1

    # gate 1: machine
    rc, _ = run([sys.executable, "verify.py", "--staging"])
    if rc != 0:
        print("APPROVE BLOCKED: staging failed machine gate")
        return rc

    # gate 2: human
    ok = approved_ids()
    if ok is None:
        print("APPROVE BLOCKED: staging/review.md missing (run pipeline/review.py)")
        return 1
    staged = {fm_id(p): p for p in drafts}
    unknown = ok - set(staged)
    if unknown:
        print("APPROVE BLOCKED: [x] ids not in staging:", ", ".join(sorted(unknown)))
        return 1
    if not ok:
        print("APPROVE BLOCKED: no [x] checked in review.md (nothing ships)")
        return 1

    # promote only approved
    for doc_id in sorted(ok):
        p = staged[doc_id]
        dst = REPORTS / p.name
        if dst.exists():
            print("APPROVE BLOCKED: report already exists:", dst.name)
            return 1
        shutil.move(str(p), str(dst))
        print("PROMOTED:", p.name)

    # archive review evidence (do not delete)
    hist = STAGING / "history"
    hist.mkdir(exist_ok=True)
    stamp = time.strftime("%Y%m%d-%H%M%S")
    shutil.move(str(REVIEW), str(hist / ("review-%s.md" % stamp)))

    # full gate + index
    rc, _ = run([sys.executable, "rebuild_index.py"])
    if rc != 0:
        print("APPROVE BLOCKED: rebuild failed"); return rc
    rc, _ = run([sys.executable, "verify.py"])
    if rc != 0:
        print("APPROVE BLOCKED: full repo failed gate"); return rc

    run(["git", "add", "-A"])
    rc, out = run(["git", "-c", "user.name=喵大", "-c", "user.email=handoff@local",
                   "commit", "-q", "-m", "approve: %s" % ",".join(sorted(ok))])
    if rc != 0 and "nothing to commit" not in out:
        print("APPROVE BLOCKED: commit failed"); return rc

    for attempt in range(1, 4):
        rc, _ = run(["git", "push", "-q", REMOTE, "main"])
        if rc == 0:
            break
        print("push attempt %d failed, retrying..." % attempt)
        time.sleep(2)
    if rc != 0:
        print("git push failed; falling back to Contents API")
        rc, _ = run([sys.executable, "pipeline/api_push.py", "index.json"] +
                    ["reports/" + staged[i].name for i in sorted(ok)])
        if rc != 0:
            print("APPROVE BLOCKED: push failed"); return rc

    # one-shot projection into local Obsidian reading room (no daemon)
    run([sys.executable, "pipeline/sync_obsidian.py"])

    print("APPROVE OK: %d report(s) shipped" % len(ok))
    return 0


if __name__ == "__main__":
    sys.exit(main())
