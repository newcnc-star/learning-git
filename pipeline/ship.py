#!/usr/bin/env python3
"""Ship one verified report through the gate, index rebuild, commit and push.

One-shot, no daemon. Fails closed: any gate failure stops the pipeline.
Usage: python3 pipeline/ship.py reports/<file>.md
"""
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
REMOTE = "https://github.com/newcnc-star/learning-git.git"


def run(cmd, cwd=ROOT):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    out = (p.stdout + p.stderr).strip()
    if out:
        print(out)
    return p.returncode, out


def main():
    if len(sys.argv) < 2:
        print("usage: python3 pipeline/ship.py reports/<file>.md", file=sys.stderr)
        return 2
    report = sys.argv[1]
    if not (ROOT / report).is_file():
        print("report not found:", report, file=sys.stderr)
        return 2

    # 1) gate: single report then whole repo
    rc, _ = run([sys.executable, "verify.py", report])
    if rc != 0:
        print("SHIP BLOCKED: report failed gate"); return rc
    rc, _ = run([sys.executable, "rebuild_index.py"])
    if rc != 0:
        print("SHIP BLOCKED: rebuild failed"); return rc
    rc, _ = run([sys.executable, "verify.py"])
    if rc != 0:
        print("SHIP BLOCKED: repo failed gate"); return rc

    # 2) commit
    run(["git", "add", "-A"])
    rc, out = run(["git", "-c", "user.name=喵大", "-c", "user.email=handoff@local",
                   "commit", "-q", "-m", "ingest: %s" % pathlib.Path(report).stem])
    if rc != 0 and "nothing to commit" not in out:
        print("SHIP BLOCKED: commit failed"); return rc

    # 3) push with bounded retry (network TLS jitter on this host)
    for attempt in range(1, 4):
        rc, out = run(["git", "push", "-q", REMOTE, "main"])
        if rc == 0:
            break
        print("push attempt %d failed, retrying..." % attempt)
        time.sleep(2)
    if rc != 0:
        # fallback: Contents API bypasses local git/proxy TLS failures (api.github.com stays 200)
        print("git push failed after 3 attempts; falling back to Contents API")
        rc, out = run([sys.executable, "pipeline/api_push.py", report, "index.json"])
        if rc != 0:
            print("SHIP BLOCKED: API push also failed"); return rc
        print("SHIP OK (API fallback)")
        return 0

    # 4) verify raw reachability
    raw = "https://raw.githubusercontent.com/newcnc-star/learning-git/main/" + report
    for attempt in range(1, 4):
        rc, out = run(["curl", "-sS", "--max-time", "20", "-o", "/dev/null", "-w", "%{http_code}", raw])
        if out.strip() == "200":
            break
        time.sleep(2)
    print("SHIP OK: raw=%s  %s" % (out.strip(), raw))
    return 0 if out.strip() == "200" else 1


if __name__ == "__main__":
    sys.exit(main())
