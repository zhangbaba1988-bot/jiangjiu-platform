#!/usr/bin/env python3
# 从 /tmp/entries.json 读取 10 条新文章，插入 knowledge.json（新条目到最前，klg_116~125）
import json, os, sys

ENTRIES = "/tmp/entries.json"
KB = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "backend", "data", "knowledge.json"))
NOW = "2026-11-28T07:00:00"
ICON = {"industry": "📈", "craft": "🔬", "culture": "📜", "tasting": "🍷"}

entries = json.load(open(ENTRIES))
data = json.load(open(KB))
existing = {it["id"] for it in data}

inserted = []
for e in entries:  # entries 已按时间顺序（最旧→最新）；逐条插到最前 => 最新的排最前
    assert e["id"] not in existing, f"{e['id']} 已存在"
    item = {
        "id": e["id"],
        "title": e["title"],
        "category": e["category"],
        "icon": ICON[e["category"]],
        "summary": e["summary"],
        "content": e["content"].strip(),
        "views": 0,
        "created_at": NOW,
        "author": e["author"],
        "source_url": e["source_url"],
        "published_at": e["published_at"],
    }
    data.insert(0, item)
    existing.add(e["id"])
    inserted.append(e["id"])

with open(KB, "w") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)

print("插入:", inserted)
print("总数:", len(data))
print("前3:", [it["id"] for it in data[:3]])
