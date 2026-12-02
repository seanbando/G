"""Check a Saylo script against the style sheet.

Usage: python3 saylo/tools/check_saylo.py <script.md>

Ignores headings, [VISUAL ...] notes, [PART 2] and the metadata lines at the top.
Reports blocked words, length/runtime, sentence-length spread, the size of
each half (voice tools often cap at 10,000 characters), and the humanization-v2
patterns (docs/humanization-v2.md): "not just X" costumes, signposts, stock
openers, stand-alone short lines, rhetorical questions, overlong sentences,
repeated sentence starters and repeated place-year openers.
"""
import re
import statistics as st
import sys

BLOCKED = [
    "in conclusion", "important to note", "furthermore", "moreover", "consequently", "in summary",
    "wrap things up", "dive in", "dive into", "without further ado", "worth noting", "conversely",
    "notably", "additionally", "subsequently", "unlocking", "embark", "game-changer", "ultimate guide",
    "master the art", "landscape", "realm", "tapestry", "testament", "beacon of hope", "unleash",
    "elevate", "navigating", "various factors", "on one hand", "remains to be seen", "ideally",
    "typically", "generally speaking", "while it may seem", "remember to always", "crucial", "foster",
    "paramount", "have you ever wondered", "fast-paced", "digital age", "modern world", "welcome back",
    "delve", "underscore", "nuanced", "unlock", "optimization", "leverage", "holistic", "synergy",
    "robust", "streamline", "revolutionize", "carefully orchestrated", "multifaceted", "this isn't just",
]
META = re.compile(r"^(#.*|---|Thumbnail.*|Test against.*)$", re.M)


SIGNPOSTS = ["here's the", "here's what", "remember ", "hold onto", "hold on to", "now, ", "think about that",
             "let that sink in", "but here's the thing"]
STOCK = ["picture this", "imagine if", "imagine a", "have you ever", "in a world", "today we're going to",
         "welcome back", "let's talk about"]
COSTUME = re.compile(r"\b(it'?s|this is|that'?s|this isn'?t|it isn'?t|that isn'?t|wasn'?t|isn'?t) (not )?(just|simply|only|a simple)\b", re.I)
WEAK = ["plethora", "myriad", "invaluable", "remarkable", "significant", "substantial", "profound", "essential", "vital"]


def spoken(text):
    if "\n---\n" in text:
        text = text.split("\n---\n", 1)[1]
    text = re.sub(r"\[VISUAL[^\]]*\]|\[PART 2\]", "", text)
    return META.sub("", text)


def main(path):
    raw = open(path, encoding="utf-8").read()
    body = spoken(raw)
    low = body.lower()
    hits = [w for w in BLOCKED if re.search(r"\b" + re.escape(w), low)]
    words = len(body.split())
    prot = re.sub(r"\b([A-Z])\.([A-Z])\.", r"\1\2", body)  # U.S. -> US so it isn't split
    sents = [s for s in re.split(r"(?<=[.!?])\s+|\n+", prot) if s.split()]
    lens = [len(s.split()) for s in sents]
    print(f"Blocked words: {', '.join(hits) if hits else 'none'}")
    print(f"Words: {words}  (~{words/160:.1f} min at 160 wpm; target 2,900-3,400)")
    if len(lens) > 1:
        print(f"Sentences: {len(lens)}  mean {st.mean(lens):.1f}  stdev {st.stdev(lens):.1f}  "
              f"range {min(lens)}-{max(lens)}  <=5 words {sum(l <= 5 for l in lens)*100//len(lens)}%  "
              f">=25 words {sum(l >= 25 for l in lens)*100//len(lens)}%")
    if "[PART 2]" in raw:
        a, b = raw.split("[PART 2]", 1)
        print(f"Part 1: {len(spoken(a)):,} chars  Part 2: {len(spoken(b)):,} chars  (voice-tool limit ~10,000)")
    # humanization-v2 patterns
    issues = []
    s_low = [s.strip() for s in sents]
    for s in s_low:
        l = s.lower()
        for sp in SIGNPOSTS:
            if (l.startswith(sp) if sp in ("now, ", "remember ") else sp in l):
                issues.append(f"SIGNPOST ({sp.strip()}): {s[:90]}")
        if COSTUME.search(s):
            issues.append(f"NOT-JUST-X: {s[:90]}")
        if s.endswith("?") and s not in s_low[-6:]:  # outro comment question is allowed
            issues.append(f"RHETORICAL QUESTION: {s[:90]}")
        n = len(s.split())
        if n <= 3 and not re.fullmatch(r"[A-Z][a-z]*\.?", s.split()[-1] if s.split() else ""):
            issues.append(f"SHORT LINE ({n} words): {s}")
        if n > 40:
            issues.append(f"TOO LONG ({n} words): {s[:90]}")
    first = s_low[0].lower() if s_low else ""
    for st_ in STOCK:
        if st_ in first:
            issues.append(f"STOCK OPENER: {s_low[0][:90]}")
    for w in WEAK:
        if re.search(r"\b" + w + r"\b", low):
            issues.append(f"OVERUSED WORD: {w}")
    stamps = re.findall(r"^[A-Z][A-Za-z .]+, (?:19|20)\d\d\.", body, re.M)
    if len(stamps) > 1:
        issues.append(f"PLACE-YEAR OPENERS x{len(stamps)}: {stamps}")
    for para in [p for p in body.split("\n\n") if p.strip()]:
        ps = [x.split()[0] for x in re.split(r"(?<=[.!?])\s+", para.strip()) if x.split()]
        for w in set(ps):
            if ps.count(w) > 2 and len(w) > 1:
                issues.append(f"STARTER x{ps.count(w)} '{w}' in: {para.strip()[:70]}")
    print(f"Humanization v2: {len(issues)} flag(s)")
    for i in issues:
        print("  -", i)
    print("  Also check by hand: ending vs opening (pattern 6), slogan threes (pattern 5).")
    sys.exit(1 if hits else 0)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
