#!/usr/bin/env python3
"""Programmatic gate for the cross-agent handoff repo.

Aligned with Anthropic 'Building effective agents' (programmatic gate on
intermediate steps) and the three-gate criterion G2: machine must block
negative cases, not rely on a human checklist.

Usage: python3 verify.py            # verify all reports + index.json
       python3 verify.py <file.md>  # verify a single candidate report
       python3 verify.py --staging  # verify staging drafts only (no index check)
Exit 0 = all pass, exit 1 = gate blocked (lists reasons).
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = ["id", "title", "date", "source_url", "source_layer", "origin", "asset_class", "status", "key_finding", "tags"]
VALID_STATUS = {"VERIFIED", "VERIFIED_WITH_CORRECTION", "UNVERIFIED"}
# Only reusable technical assets (tools / apps / skills / workflows / local-LLM deploy)
# are allowed into this repo. News/opinion posts stay local in ../info/ and never ship.
VALID_ASSET_CLASS = {"reusable"}
GITHUB_REPO = re.compile(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
TRI_STATES = ["KNOWN", "ADAPTED", "SELF-DESIGNED", "UNVERIFIED"]


def parse_frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, {}
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return m, fm


def check_report(p):
    errs = []
    text = p.read_text(encoding="utf-8")
    m, fm = parse_frontmatter(text)
    if m is None:
        return ["no YAML frontmatter"]
    missing = [k for k in REQUIRED if not fm.get(k)]
    if missing:
        errs.append("missing frontmatter fields: " + ", ".join(missing))
    if fm.get("status") and fm["status"] not in VALID_STATUS:
        errs.append("invalid status: %s" % fm["status"])
    if fm.get("asset_class") not in VALID_ASSET_CLASS:
        errs.append("not a reusable technical asset (asset_class must be 'reusable'; news/opinion posts stay in ../info/)")
    body = text[m.end():]
    urls = re.findall(r"https?://[^\s)\]>\"'，。；]+", body)
    if len(urls) < 1:
        errs.append("no source URL in body")
    if not GITHUB_REPO.search(body):
        errs.append("no GitHub project repo link in body (reusable asset must point to concrete project(s))")
    if "源清单" not in body and "源" not in body:
        errs.append("no source-list section")
    # PRISMA 2020 item 8 / 16a: title/abstract screening is NOT eligibility.
    # Every included report must be backed by verbatim full-text excerpts in a 块库;
    # a report synthesized from card/abstract summaries must be blocked (fail-closed).
    if "块库" not in body:
        errs.append("no 块库 (verbatim full-text excerpt store) — abstract/summary is not eligibility (PRISMA 2020 item 8)")
    verbatim = len(re.findall(r"原文", body))
    if verbatim < 2:
        errs.append("fewer than 2 verbatim full-text excerpts (found %d) — must read first-hand full text verbatim, not card/abstract summary" % verbatim)
    if not re.search(r"一手|逐字|全文", fm.get("source_layer", "")):
        errs.append("source_layer must declare first-hand full-text verification (一手/逐字/全文)")
    states = [s for s in TRI_STATES if s in body]
    if len(states) < 2:
        errs.append("fewer than 2 three-state conclusions (KNOWN/ADAPTED/SELF-DESIGNED/UNVERIFIED)")
    if fm.get("source_url") and not fm["source_url"].startswith("http"):
        errs.append("source_url is not http(s)")
    if fm.get("date") and not re.match(r"^\d{4}-\d{2}-\d{2}$", fm["date"]):
        errs.append("date not YYYY-MM-DD")
    return errs


def check_index():
    idx_path = ROOT / "index.json"
    if not idx_path.exists():
        return ["index.json missing"]
    try:
        data = json.loads(idx_path.read_text(encoding="utf-8"))
    except Exception as e:
        return ["index.json invalid JSON: %s" % e]
    errs = []
    entries = data.get("entries", [])
    reports = sorted((ROOT / "reports").glob("*.md"))
    if len(entries) != len(reports):
        errs.append("index entries %d != reports %d (run rebuild_index.py)" % (len(entries), len(reports)))
    paths = {e.get("report_path") for e in entries}
    for e in entries:
        rp = e.get("report_path", "")
        if rp not in paths or not (ROOT / rp).exists():
            errs.append("index points to missing report: %s" % rp)
        if not e.get("raw_url", "").startswith("https://raw.githubusercontent.com/"):
            errs.append("bad raw_url for %s" % rp)
        if e.get("status") not in VALID_STATUS:
            errs.append("bad status in index for %s" % rp)
    for r in reports:
        if r.relative_to(ROOT).as_posix() not in paths:
            errs.append("report not in index: %s" % r.name)
    return errs


def main():
    errs = []
    args = sys.argv[1:]
    if args == ["--staging"]:
        files = sorted(p for p in (ROOT / "staging").glob("*.md") if p.name != "review.md")
        errs += ["gate: no staging drafts found"] if not files else []
    elif len(args) > 1:
        target = pathlib.Path(args[0])
        files = [target] if target.is_file() else list(target.glob("*.md"))
    elif len(args) == 1:
        target = pathlib.Path(args[0])
        files = [target] if target.is_file() else list(target.glob("*.md"))
    else:
        files = sorted((ROOT / "reports").glob("*.md"))
        errs += ["gate: no reports found"] if not files else []
        errs += check_index()
    for p in files:
        e = check_report(p)
        tag = "PASS" if not e else "BLOCK"
        print("[%s] %s" % (tag, p.name))
        for line in e:
            print("    - " + line)
        errs += ["%s: %s" % (p.name, line) for line in e]
    if errs:
        print("GATE BLOCKED: %d issue(s)" % len(errs))
        return 1
    print("GATE PASSED: %d report(s) + index" % len(files))
    return 0


if __name__ == "__main__":
    sys.exit(main())
