# wifi one-word tagger - u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72
# round 1127-1122: exactly one word, no inner whitespace, staged out.
import json, os, sys

WORD_CEIL = 240
DEN = os.path.dirname(os.path.abspath(__file__))


def sniff():
    with open(os.path.join(DEN, "entry.txt"), encoding="utf-8") as fh:
        return fh.read().strip()


def one_word(t):
    if not t:
        return "no word"
    if any(ch.isspace() for ch in t):
        return "spaces inside: not one word"
    if len(t) > WORD_CEIL:
        return "word too long: %d" % len(t)
    return None


def drop(t):
    yard = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(yard, exist_ok=True)
    leaf = os.path.join(yard, "entry.txt")
    with open(leaf, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(t + "\n")
    return leaf


def main():
    t = sniff()
    complaint = one_word(t)
    if complaint:
        print(json.dumps({"ok": False, "complaint": complaint}))
        return 1
    leaf = drop(t)
    print(json.dumps({"ok": True, "word": t, "leaf": leaf,
                      "bounty": "u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72",
                      "kind": "one word", "round": "1127-1122"}))
    return 0


sys.exit(main())
