#!/usr/bin/env python3
"""Generate staging/review.md — the human review checklist for draft reports.

Aligns with GitHub required reviews + Anthropic human grader: machine gate
(verify.py --staging) passes first, then a human checks [x] per draft to
approve. No [x] => nothing ships. One-shot, no daemon.

Usage: python3 pipeline/review.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
STAGING = ROOT / "staging"


def fm(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    d = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            d[k.strip()] = v.strip()
    return d


def main():
    drafts = sorted(STAGING.glob("*.md"))
    drafts = [p for p in drafts if p.name != "review.md"]
    if not drafts:
        print("no staging drafts to review")
        return 0

    lines = [
        "# 待审清单（人工闸门 / required review）",
        "",
        "机器闸门 `verify.py --staging` 已先跑过；以下每条请老大过目后把 `[ ]` 改成 `[x]` 表示 Approve。",
        "只把 `[x]` 的移入 `reports/` 入库；未勾选一律不进 main。打回的写明原因，留在 staging 留痕。",
        "",
        "| 过目 | id | 一句话结论 | 纠错/UNVERIFIED | 一手源 |",
        "|---|---|---|---|---|",
    ]
    for p in drafts:
        f = fm(p.read_text(encoding="utf-8"))
        body = p.read_text(encoding="utf-8")
        unver = sorted(set(re.findall(r"\bUNVERIFIED\b", body)))
        corr = "有纠错" if "纠错" in body or "CORRECTION" in f.get("status", "") else "无纠错"
        notes = corr + (" / 含UNVERIFIED" if unver else "")
        lines.append(
            "| [ ] | %s | %s | %s | %s |"
            % (f.get("id", p.stem), f.get("key_finding", "").replace("|", "/"), notes, f.get("source_url", ""))
        )
    lines += [
        "",
        "## 过目要点（对照 Anthropic research-agent 三项检查）",
        "- groundedness：结论是否都能追溯到一手源？",
        "- source quality：用的是一手源还是被转述的营销标题？",
        "- coverage：有无遗漏关键代价/边界/反例？",
        "",
        "确认后执行：`python3 pipeline/approve.py`",
    ]
    out = STAGING / "review.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("generated %s (%d draft(s))" % (out, len(drafts)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
