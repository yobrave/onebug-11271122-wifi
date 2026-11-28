import json, os, pathlib

MAX = 20
HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "entry.txt"

def relay():
    raw = SRC.read_bytes()
    word = raw.decode("utf-8").strip()
    if any(ch.isspace() for ch in word):
        return {"wifi_word": None, "signal": "dropped", "why": "single word only"}
    if not word or len(word) > MAX:
        return {"wifi_word": None, "signal": "dropped", "why": "length 1..%d required" % MAX}
    dest = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(word.encode("utf-8"))
    return {"wifi_word": word, "signal": "full_bars", "chars": len(word)}

if __name__ == "__main__":
    print(json.dumps(relay()))
