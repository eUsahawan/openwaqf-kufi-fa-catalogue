#!/usr/bin/env python3
"""Level-2 synthetic: joined huruf + packed-square stacking.

Conventions (given to reader in skill-huruf-first.md):
- Joined: huruf in a word share a baseline connector row; a gap in the
  connector follows non-joining huruf (ا و ر ز د ذ ة). RTL.
- Packed: words stacked top-to-bottom inside a square frame, each word
  joined as above, centred. Still synthetic, not historical Banna'i.
"""
import argparse, json, random
from pathlib import Path
from PIL import Image, ImageDraw
from generate import GLYPHS, DOTS_ABOVE, DOTS_BELOW, DOT_X, normalize

NON_JOINING = set("اورزدذة")  # do not connect to following letter (leftwards)
BASE_Y = 4  # connector row within 7-row cell (dots above y0, below y6)

def word_cells(word):
    """Joined word cells, visual L-to-R = last letter first. Returns cells,w."""
    letters = list(reversed(normalize(word)))
    cells, x = set(), 0
    for i, ch in enumerate(letters):
        if ch not in GLYPHS: raise ValueError(ch)
        for ry, row in enumerate(GLYPHS[ch]):
            for rx, c in enumerate(row):
                if c == "#": cells.add((x+rx, ry+1))
        for dx in DOT_X.get(DOTS_ABOVE.get(ch,0), []): cells.add((x+dx, 0))
        for dx in DOT_X.get(DOTS_BELOW.get(ch,0), []): cells.add((x+dx, 6))
        # connector to next visual letter (left) unless this letter,
        # in reading order the *previous* (right) letter, is non-joining.
        # letters[i] is right of letters[i+1]; join exists if letters[i+1]
        # (earlier in reading order) connects forward.
        if i < len(letters)-1 and letters[i+1] not in NON_JOINING:
            cells.add((x+5, BASE_Y))
        x += 6
    return cells, max(x-1, 1)

def phrase_cells_joined(text):
    words = normalize(text).split()
    cells, x = set(), 0
    for wi, word in enumerate(reversed(words)):
        wc, w = word_cells(word)
        cells |= {(cx+x, cy) for cx, cy in wc}
        x += w + 3
    return cells, x-3, 7

def phrase_cells_packed(text):
    words = normalize(text).split()
    rows = [word_cells(w) for w in words]  # reading order top-to-bottom
    width = max(w for _, w in rows)
    height = len(rows)*8 - 1
    side = max(width, height) + 4  # square field incl. frame margin
    cells = set()
    # frame
    for i in range(side):
        cells |= {(i,0),(i,side-1),(0,i),(side-1,i)}
    y0 = (side - height)//2
    for ri, (wc, w) in enumerate(rows):
        x0 = (side - w)//2
        cells |= {(cx+x0, cy+y0+ri*8) for cx, cy in wc}
    return cells, side, side

def render(text, style, module=26, fg=(10,60,40), bg=(250,248,240)):
    if style == "joined": cells, w, h = phrase_cells_joined(text)
    elif style == "packed": cells, w, h = phrase_cells_packed(text)
    else: raise ValueError(style)
    pad = 2
    img = Image.new("RGB", ((w+2*pad)*module, (h+2*pad)*module), bg)
    d = ImageDraw.Draw(img)
    for cx, cy in cells:
        x0, y0 = (cx+pad)*module, (cy+pad)*module
        d.rectangle([x0, y0, x0+module-1, y0+module-1], fill=fg)
    return img

JOINED_POOL = ["وقف","سلام","يونس","كتاب","حسين","نور","رحمن","فاطمة","محمد","علي"]
PACKED_POOL = ["سبحان الله","بسم الله","حسبنا الله","لا اله الا الله","الله اكبر",
               "نور علي نور","محمد علي","الله نور","سلام عليكم","رحمن رحيم"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="pipeline/quiz-level2")
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    rng = random.Random(a.seed)
    picks = ([(p,"joined") for p in rng.sample(JOINED_POOL,5)] +
             [(p,"packed") for p in rng.sample(PACKED_POOL,5)])
    rng.shuffle(picks)
    out = Path(a.out); (out/"blind").mkdir(parents=True, exist_ok=True)
    answers = []
    for i,(phrase,style) in enumerate(picks,1):
        name = f"q{i:02d}.png"
        render(phrase, style).save(out/"blind"/name)
        answers.append({"id":f"q{i:02d}","file":name,"reading":phrase,"style":style})
    (out/"answers.json").write_text(json.dumps(answers,ensure_ascii=False,indent=2))
    print(f"10 level2 items -> {out}/blind")

if __name__ == "__main__":
    main()
