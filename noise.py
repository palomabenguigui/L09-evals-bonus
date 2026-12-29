# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Add reproducible noise to a text: character-level or word-level (English and Hebrew)."""
import argparse
import random
import re
from pathlib import Path

ROWS_EN = ["qwertyuiop", "asdfghjkl", "zxcvbnm"]
ROWS_HE = ["/'קראטוןםפ", "שדגכעיחלךף", "זסבהנמצתץ"]  # Israeli SI-1452 layout
NEIGHBOURS: dict[str, str] = {}
for ROWS in (ROWS_EN, ROWS_HE):
    for r, row in enumerate(ROWS):
        for c, ch in enumerate(row):
            near = row[max(c - 1, 0):c] + row[c + 1:c + 2]
            for dr in (-1, 1):
                if 0 <= r + dr < len(ROWS):
                    other = ROWS[r + dr]
                    near += other[max(c - 1, 0):c + 1] if dr == 1 else other[c:c + 2]
            NEIGHBOURS[ch] = "".join(x for x in near if x.isalpha())

WORDS = (
    "banana spaceship violin umbrella volcano penguin lantern marble trumpet "
    "cactus glacier pyramid kettle dolphin saxophone mushroom compass pillow "
    "tornado giraffe lemon anchor puzzle thunder carpet whistle orchid rocket "
    "bicycle pancake lighthouse tulip cannon button garden mirror ladder"
).split()

WORDS_HE = (
    "בננה חללית כינור מטרייה פינגווין פנס גולה חצוצרה קקטוס קרחון פירמידה "
    "קומקום דולפין פטרייה מצפן כרית סופה לימון עוגן פאזל רעם שטיח משרוקית "
    "סחלב טיל אופניים פנקייק מגדלור צבעוני תותח כפתור גינה מראה סולם"
).split()

WORD_RE = re.compile(r"[A-Za-z]+(?:['-][A-Za-z]+)*|[\u05d0-\u05ea]+")


def is_hebrew(ch: str) -> bool:
    return "\u05d0" <= ch <= "\u05ea"


def _pick(rng: random.Random, n: int, level: float) -> list[int]:
    """Choose round(level * n) distinct positions out of n, sorted."""
    return sorted(rng.sample(range(n), round(level * n)))


def _match_case(src: str, new: str) -> str:
    return new.upper() if src.isupper() and len(src) > 1 else (
        new.capitalize() if src[0].isupper() else new)


def char_noise(text: str, level: float, seed: int) -> str:
    """Corrupt a fraction `level` of the letters (neighbour, delete or swap)."""
    rng = random.Random(seed)
    chars = list(text)
    letters = [i for i, ch in enumerate(chars) if (ch.isascii() and ch.isalpha()) or is_hebrew(ch)]
    used: set[int] = set()
    for pos in _pick(rng, len(letters), level):
        i = letters[pos]
        op = rng.choice(["neighbour", "delete", "swap"])
        if i in used:
            continue
        used.add(i)
        if op == "neighbour" and chars[i].lower() in NEIGHBOURS:
            new = rng.choice(NEIGHBOURS[chars[i].lower()])
            chars[i] = new.upper() if chars[i].isupper() else new
        elif op == "swap" and i + 1 < len(chars) and chars[i + 1].isalpha() \
                and i + 1 not in used:
            used.add(i + 1)
            chars[i], chars[i + 1] = chars[i + 1], chars[i]
        else:  # delete (also the fallback when swap/neighbour is impossible)
            chars[i] = ""
    return "".join(chars)


def word_noise(text: str, level: float, seed: int) -> str:
    """Replace a fraction `level` of the words with random unrelated words."""
    rng = random.Random(seed)
    matches = list(WORD_RE.finditer(text))
    chosen = set(_pick(rng, len(matches), level))
    out, last = [], 0
    for k, m in enumerate(matches):
        out.append(text[last:m.start()])
        if k in chosen:
            out.append(_match_case(m.group(), rng.choice(WORDS_HE if is_hebrew(m.group()[0]) else WORDS)))
        else:
            out.append(m.group())
        last = m.end()
    out.append(text[last:])
    return "".join(out)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    p.add_argument("--type", choices=["char", "word"], required=True)
    p.add_argument("--level", type=float, default=0.2)
    p.add_argument("--seed", type=int, default=42)
    a = p.parse_args()
    if not 0 <= a.level <= 1:
        p.error("--level must be between 0 and 1")
    text = Path(a.file).read_text(encoding="utf-8")
    fn = char_noise if a.type == "char" else word_noise
    print(fn(text, a.level, a.seed), end="")


if __name__ == "__main__":
    main()
