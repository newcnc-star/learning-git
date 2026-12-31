#!/usr/bin/env python3
"""Push local files to GitHub via Contents API (bypasses local git/proxy TLS fail).

Reads PAT from ~/.git-credentials (https://<user>:<token>@github.com).
Only pushes files whose local content differs from remote, to avoid no-op commits.
Usage: python3 pipeline/api_push.py <file1> [<file2> ...]
"""
import base64
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO = "newcnc-star/learning-git"
API = "https://api.github.com/repos/%s/contents/" % REPO


def token():
    s = (pathlib.Path.home() / ".git-credentials").read_text().strip()
    m = re.match(r"https://([^:@]+):([^@]+)@github\.com", s)
    if not m:
        raise RuntimeError("no github PAT in ~/.git-credentials")
    return m.group(2)


def api(path, method="GET", data=None, tok=None):
    req = urllib.request.Request(API + path, method=method,
        data=json.dumps(data).encode() if data is not None else None,
        headers={"Authorization": "token " + tok,
                 "Accept": "application/vnd.github+json",
                 "User-Agent": "handoff-api-push"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()


def main():
    files = sys.argv[1:]
    if not files:
        print("usage: python3 pipeline/api_push.py <file> ...", file=sys.stderr)
        return 2
    tok = token()
    ok = 0
    for f in files:
        p = pathlib.Path(f)
        if not p.is_absolute():
            p = ROOT / f
        if not p.is_file():
            print("MISS", f); continue
        rel = p.relative_to(ROOT).as_posix()
        content = p.read_bytes()
        st, d = api(rel, tok=tok)
        remote_sha = d.get("sha") if st == 200 else None
        if st == 200:
            remote_bytes = base64.b64decode(d["content"])
            if remote_bytes == content:
                print("SKIP (unchanged)", rel); ok += 1; continue
        payload = {"message": "ingest: %s" % pathlib.Path(rel).name,
                   "content": base64.b64encode(content).decode(), "branch": "main"}
        if remote_sha:
            payload["sha"] = remote_sha
        st2, d2 = api(rel, "PUT", payload, tok)
        tag = "OK" if st2 in (200, 201) else "FAIL"
        print(tag, st2, rel)
        if st2 in (200, 201):
            ok += 1
    return 0 if ok == len(files) else 1


if __name__ == "__main__":
    sys.exit(main())
