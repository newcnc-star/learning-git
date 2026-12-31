#!/usr/bin/env python3
"""One-shot Feishu card pull + dedup against the handoff index.

Not a daemon, no polling loop (per standing rule: no watchdogs).
Reads recent interactive cards from a Feishu chat via lark-cli, filters out
cards already registered as `origin` in index.json, and writes a lightweight
task package to inbox/pending.json for the agent to verify one by one.

Usage: python3 pipeline/feishu_pull.py [--chat-id oc_xxx] [--limit 20]
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_CHAT = "oc_751e8b3cda8845eb6b4d948f110975f6"


def parse_card(content):
    m = re.match(r"^\s*<card title=\"(.*?)\">\s*\n?(.*?)\s*</card>", content, re.S)
    if not m:
        return None, None
    title = m.group(1).strip()
    body = re.sub(r"🖼️?[^\n]*\(img_key:[^)]*\)", "", m.group(2)).strip()
    body = re.sub(r"\n{2,}", "\n", body)
    return title, body


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chat-id", default=DEFAULT_CHAT)
    ap.add_argument("--limit", type=int, default=20)
    args = ap.parse_args()

    cmd = ["lark-cli", "im", "+chat-messages-list", "--as", "user",
           "--chat-id", args.chat_id, "--page-size", str(args.limit), "--format", "json"]
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        print("lark-cli failed:", p.stderr or p.stdout, file=sys.stderr)
        return 1
    try:
        data = json.loads(p.stdout)
    except Exception as e:
        print("invalid JSON:", e, file=sys.stderr)
        return 1
    if not data.get("ok"):
        print("lark-cli error:", data.get("error"), file=sys.stderr)
        return 1

    index = json.loads((ROOT / "index.json").read_text(encoding="utf-8"))
    seen = {e.get("origin", "") for e in index.get("entries", [])}

    pending = []
    for msg in data.get("data", {}).get("messages", []):
        if msg.get("msg_type") != "interactive" or msg.get("deleted"):
            continue
        origin = "feishu://%s/%s" % (msg["chat_id"], msg["message_id"])
        if origin in seen:
            continue
        title, body = parse_card(msg.get("content", ""))
        if not title:
            continue
        pending.append({
            "origin": origin,
            "chat_id": msg["chat_id"],
            "message_id": msg["message_id"],
            "create_time": msg.get("create_time"),
            "title": title,
            "snippet": body[:600],
            "message_app_link": msg.get("message_app_link"),
        })

    out = ROOT / "inbox" / "pending.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps({
        "chat_id": args.chat_id,
        "already_in_index": len(seen),
        "pending_count": len(pending),
        "pending": pending,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("pulled: %d new card(s), %d already in index -> %s" % (len(pending), len(seen), out))
    for i, item in enumerate(pending, 1):
        print("  %d. [%s] %s" % (i, item["create_time"], item["title"][:70]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
