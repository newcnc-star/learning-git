#!/usr/bin/env python3
"""Rebuild index.json from reports/*.md frontmatter.

Run after adding or editing a report, then commit both the report and index.json.
Usage: python3 rebuild_index.py
"""
import json
import pathlib
import re

REPO = "newcnc-star/learning-git"
BASE = "https://raw.githubusercontent.com/%s/main/" % REPO
ROOT = pathlib.Path(__file__).resolve().parent
FIELDS = ["id", "title", "date", "source_url", "source_layer", "origin", "status", "key_finding"]


def main():
    entries = []
    for p in sorted((ROOT / "reports").glob("*.md")):
        text = p.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            raise SystemExit("skip (no frontmatter): %s" % p)
        fm = {}
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                fm[k.strip()] = v.strip()
        tags = [t.strip() for t in fm.get("tags", "[]").strip("[]").split(",") if t.strip()]
        rel = p.relative_to(ROOT).as_posix()
        e = {k: fm.get(k, "") for k in FIELDS}
        e["tags"] = tags
        e["report_path"] = rel
        e["raw_url"] = BASE + rel
        entries.append(e)
    out = {
        "schema_version": 1,
        "repo": REPO,
        "generated_by": "rebuild_index.py",
        "protocol": "README.md",
        "entries": entries,
    }
    (ROOT / "index.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("rebuilt index.json: %d entries" % len(entries))


if __name__ == "__main__":
    main()
