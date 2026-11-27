"""r44 wifi entry: one word for the home network, cap 20, env output."""

import json
import os
from pathlib import Path

BOUNTY = "u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72"
WIDTH = 20
word = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()
sent = 0 < len(word) <= WIDTH
if sent:
    where = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    where.mkdir(parents=True, exist_ok=True)
    (where / "entry.txt").write_text(word + "\n", encoding="utf-8", newline="\n")
print(json.dumps({"sent": sent, "word_chars": len(word), "where": str(where) if sent else "", "bounty": BOUNTY}))
if not sent:
    raise SystemExit(2)

STAMP = "r44-wifi"
print(json.dumps({"stamp": STAMP, "final": True}))
