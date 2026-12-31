#!/usr/bin/env python3
"""One-shot, single-writer projection: handoff reports -> local Obsidian vault.

Benchmark-aligned (see benchmarks/SOURCES.md & local_sources):
  - Git (learning-git) is the single source of truth / ledger.
  - Local Obsidian vault is the human's reading room (local-first primary copy),
    holding a READ-ONLY projection of approved reusable reports.
  - One direction only: handoff -> vault. Never edit these files in the vault
    and push back (Git is async version/backup, not real-time sync; no double-write).
  - One-shot, no daemon, no watchdog (standing rule).

Usage: python3 pipeline/sync_obsidian.py [--commit]
"""
import argparse
import json
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
VAULT = pathlib.Path("/home/q/WorkBuddy/2026-11-29-19-49-34/vault")
DEST = VAULT / "03-RESOURCES 资源" / "Agent交接库-可复用资产"
MOC = DEST / "_MOC 交接库索引.md"
LEDGER = "https://github.com/newcnc-star/learning-git"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--commit", action="store_true", help="commit projection in vault git")
    args = ap.parse_args()

    if not VAULT.is_dir():
        print("SYNC BLOCKED: vault not found:", VAULT, file=sys.stderr)
        return 1
    idx = json.loads((ROOT / "index.json").read_text(encoding="utf-8"))
    entries = [e for e in idx.get("entries", []) if e.get("asset_class") == "reusable"]
    if not entries:
        print("SYNC BLOCKED: no reusable entries in index.json", file=sys.stderr)
        return 1

    DEST.mkdir(parents=True, exist_ok=True)
    keep = set()
    changed = []
    for e in entries:
        src = ROOT / e["report_path"]
        if not src.is_file():
            print("SYNC BLOCKED: missing report:", src, file=sys.stderr)
            return 1
        dst = DEST / src.name
        keep.add(src.name)
        if not dst.exists() or dst.read_bytes() != src.read_bytes():
            shutil.copyfile(src, dst)
            changed.append(src.name)

    # remove stale projections only inside this dedicated folder
    for p in DEST.glob("*.md"):
        if p.name != MOC.name and p.name not in keep:
            p.unlink()
            changed.append("(removed) " + p.name)

    # build MOC (human reading-room index)
    lines = [
        "---",
        "title: Agent交接库-可复用资产（只读投影）",
        "type: moc",
        "created: 2026-12-31",
        "source: " + LEDGER,
        "---",
        "",
        "# Agent 交接库 · 可复用资产（只读投影）",
        "",
        "> 由喵大从交接库单向同步；**此处只读，勿在本目录编辑后回推**。",
        "> 唯一事实源（账本）：`" + LEDGER + "`（`index.json`）→ 本目录是供人阅读的本地视图。",
        "> 运行 `python3 pipeline/sync_obsidian.py` 可重新对齐；**无常驻监听、无看门狗**。",
        "",
        "## 架构（对齐标杆）",
        "- **Git 当唯一账本**：核实报告、纠错、三态结论、来源引用都在 `learning-git`，可 diff / 可回滚 / 可回源。",
        "- **Obsidian 当人的书房**：本地 Markdown 双链 + 图谱可直接阅读，本地优先（Ink & Switch 七条理想）。",
        "- **Agent 按需取**：只读 `index.json` 轻量引用，不把全库塞进上下文；核实由 Agent 抓一手全文逐字读。",
        "- **单写不双写**：交接库 → 本目录单向；Git 是异步版本/备份，不是实时同步，两端都写须人工解冲突。",
        "",
        "## 清单（仅 `asset_class: reusable`）",
        "| 报告 | 一句话结论 | 状态 | 一手源 |",
        "|---|---|---|---|",
    ]
    for e in entries:
        name = pathlib.Path(e["report_path"]).stem
        finding = str(e.get("key_finding", "")).replace("|", "\\|").replace("\n", " ")
        if len(finding) > 110:
            finding = finding[:110] + "…"
        lines.append(
            "| [[%s\\|%s]] | %s | %s | %s |" % (DEST.name + "/" + name, name, finding, e.get("status", ""), e.get("source_url", ""))
        )
    lines += [
        "",
        "## 同步契约",
        "- 触发：`approve.py` 人工闸门放行后，跑一次 `sync_obsidian.py`（一次性，不常驻）。",
        "- 判据：本目录每个 `.md` 与 `learning-git/reports/` 逐字节一致，无残留文件。",
        "",
    ]
    moc_text = "\n".join(lines)
    if not MOC.exists() or MOC.read_text(encoding="utf-8") != moc_text:
        MOC.write_text(moc_text, encoding="utf-8")
        changed.append(MOC.name)

    print("SYNC OK: %d reusable report(s), %d file(s) changed -> %s" % (len(entries), len(changed), DEST))
    for c in changed:
        print("  -", c)

    if args.commit:
        run = lambda cmd: subprocess.run(cmd, cwd=VAULT, capture_output=True, text=True)
        r = run(["git", "add", "--", str(DEST.relative_to(VAULT))])
        if r.returncode != 0:
            print("vault git add failed:", r.stderr, file=sys.stderr)
            return 1
        r = run(["git", "-c", "user.name=喵大", "-c", "user.email=handoff@local",
                 "commit", "-q", "-m", "sync: handoff reusable reports (read-only projection)"])
        if r.returncode != 0 and "nothing to commit" not in (r.stdout + r.stderr):
            print("vault commit failed:", r.stderr, file=sys.stderr)
            return 1
        print("VAULT_COMMIT_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
