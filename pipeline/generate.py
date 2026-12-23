#!/usr/bin/env python3
"""Synthetic square-grid Arabic renderer for reading drills.

Level-1 synthetic: isolated huruf on a strict module grid (stroke=gap=1),
RTL, dots as separate square modules above/below. NOT a historical
Banna'i facsimile and not packed-panel calligraphy -- it exists so the
quiz loop has unlimited auto-labelled items. Styles: linear, framed,
diamond (rotate 45deg, reader must rotate back).
"""
import argparse, json, random
from pathlib import Path
from PIL import Image, ImageDraw

# 5 wide x 5 body rows; dot rows added above (row -1) / below (row 5)
GLYPHS = {
 "ا": ["..#..","..#..","..#..","..#..","..#.."],
 "ل": ["..#..","..#..","..#..","..#..",".###."],
 "م": [".###.","#...#","#...#",".###.","..#.."],
 "ه": [".###.","#...#","#...#","#...#",".###."],
 "ح": [".....",".####","#....","#....",".####"],
 "ع": [".###.","#...#",".###.","#....",".####"],
 "س": [".....","#.#.#","#.#.#","#####","....."],
 "ب": [".....",".....",".....","#...#",".###."],
 "ن": ["#...#","#...#","#...#","#...#",".###."],
 "ي": [".....",".....",".....","#...#",".###."],
 "و": [".###.","#...#","#...#",".###.","...#."],
 "ق": [".###.","#...#","#...#",".###.","....."],
 "ف": [".###.","#...#",".###.","#....","#####"],
 "ر": [".....",".....",".###.","....#","...#."],
 "ك": ["..#..","..#.#","..##.","..#.#","..#.."],
 "ت": [".....",".....",".....","#...#",".###."],
 "ث": [".....",".....",".....","#...#",".###."],
 "خ": [".....",".####","#....","#....",".####"],
 "د": [".....",".###.","#...#","....#","....#"],
 "ذ": [".....",".###.","#...#","....#","....#"],
 "ز": [".....",".....",".###.","....#","...#."],
 "ش": [".....","#.#.#","#.#.#","#####","....."],
 "ص": [".###.","#...#",".####","....#",".###."],
 "ض": [".###.","#...#",".####","....#",".###."],
 "ط": ["..#..","..#..",".###.","#...#",".###."],
 "ظ": ["..#..","..#..",".###.","#...#",".###."],
 "غ": [".###.","#...#",".###.","#....",".####"],
 "ج": [".....",".####","....#","....#",".###."],
 "ة": [".###.","#...#","#...#","#...#",".###."],
}
DOTS_ABOVE = {"ن":1,"ف":1,"ق":2,"ت":2,"ث":3,"خ":1,"ذ":1,"ز":1,"ش":3,"ض":1,"ظ":1,"غ":1,"ة":2}
DOTS_BELOW = {"ب":1,"ي":2,"ج":1}
DOT_X = {1:[2], 2:[1,3], 3:[0,2,4]}
NORMALIZE = str.maketrans("إأآٱىؤئ", "اااايوي")

def normalize(text): return text.translate(NORMALIZE).replace("ّ","").replace("ٰ","")

def cells_for(text):
    """Return set of (x,y) filled cells, RTL words, huruf isolated."""
    text = normalize(text)
    words = text.split()
    # layout left-to-right in image = last word first; within word last letter first
    seq = []
    for wi, word in enumerate(reversed(words)):
        for ch in reversed(word):
            seq.append(ch)
        if wi < len(words)-1: seq.append(" ")
    cells, x = set(), 0
    for ch in seq:
        if ch == " ":
            x += 3; continue
        if ch not in GLYPHS: raise ValueError(f"no glyph for {ch!r}")
        for ry, row in enumerate(GLYPHS[ch]):
            for rx, c in enumerate(row):
                if c == "#": cells.add((x+rx, ry+1))
        for dx in DOT_X.get(DOTS_ABOVE.get(ch,0), []): cells.add((x+dx, 0))
        for dx in DOT_X.get(DOTS_BELOW.get(ch,0), []): cells.add((x+dx, 6))
        x += 6
    return cells, max(x-1,1), 7

def render(text, style="linear", module=28, fg=(10,60,40), bg=(250,248,240)):
    cells, w, h = cells_for(text)
    pad = 2
    img = Image.new("RGB", ((w+2*pad)*module, (h+2*pad)*module), bg)
    d = ImageDraw.Draw(img)
    for cx, cy in cells:
        x0, y0 = (cx+pad)*module, (cy+pad)*module
        d.rectangle([x0, y0, x0+module-1, y0+module-1], fill=fg)
    if style == "framed":
        d.rectangle([module//2, module//2, img.width-module//2-1, img.height-module//2-1],
                    outline=(180,140,40), width=module//3)
    elif style == "diamond":
        img = img.rotate(45, expand=True, fillcolor=bg, resample=Image.NEAREST)
    elif style != "linear":
        raise ValueError(style)
    return img

PHRASES = ["الله","محمد","علي","يونس","وقف","سلام","نور","كتاب",
           "سبحان الله","بسم الله","حسبنا الله","لا اله الا الله",
           "الله اكبر","نور علي نور","محمد علي","حسن","حسين","فاطمة",
           "رحمن","رحيم"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="pipeline/quiz-synthetic")
    ap.add_argument("--n", type=int, default=10)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--phrases", nargs="*", help="override phrase pool")
    a = ap.parse_args()
    rng = random.Random(a.seed)
    pool = a.phrases or PHRASES
    picks = rng.sample(pool, min(a.n, len(pool)))
    out = Path(a.out); (out/"blind").mkdir(parents=True, exist_ok=True)
    answers = []
    for i, phrase in enumerate(picks, 1):
        style = rng.choice(["linear","linear","framed","diamond"])
        name = f"q{i:02d}.png"
        render(phrase, style).save(out/"blind"/name)
        answers.append({"id": f"q{i:02d}", "file": name, "reading": phrase, "style": style})
    (out/"answers.json").write_text(json.dumps(answers, ensure_ascii=False, indent=2))
    print(f"{len(answers)} items -> {out}/blind (answers in {out}/answers.json, keep from reader)")

if __name__ == "__main__":
    main()
