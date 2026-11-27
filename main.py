import hashlib
import json
import os
import shutil
from pathlib import Path

src = Path(__file__).resolve().parent / "entry.txt"
folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
folder.mkdir(parents=True, exist_ok=True)
data = src.read_bytes()
shutil.copyfile(src, folder / "entry.txt")
# emit stamp for the selftest gate
print(json.dumps({"stamp": "w-" + hashlib.sha1(data).hexdigest()[:8], "word": data.decode("utf-8").strip()}))
