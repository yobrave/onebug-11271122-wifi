# wifi word pipeline r45 — walrus compact style
import hashlib
import json
import os
from pathlib import Path

home = Path(__file__).resolve().parent
if (blob := (home / "entry.txt").read_text(encoding="utf-8")):
    yard = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    yard.mkdir(parents=True, exist_ok=True)
    (yard / "entry.txt").write_text(blob, encoding="utf-8")
print(json.dumps({"stamp": hashlib.md5(blob.encode("utf-8")).hexdigest()[:12], "word": blob.strip()[:24]}))
