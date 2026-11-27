# wifi r3 — single-word gate, minimal assert style
import json, os

WORD_CAP = 20


def pick_word():
    here = os.path.abspath(os.path.dirname(__file__))
    handle = open(os.path.join(here, "entry.txt"), encoding="utf-8")
    word = handle.read().strip()
    handle.close()
    assert word, "entry empty"
    return word


def ship(word):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(folder, exist_ok=True)
    open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8").write(word)


def main():
    w = pick_word()
    ship(w)
    ok = len(w) <= WORD_CAP and " " not in w
    print(json.dumps({"word": w, "chars": len(w), "ships": ok}))


if __name__ == "__main__":
    main()
