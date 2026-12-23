#!/usr/bin/env python3
"""Level-3 synthetic: fourfold rotation, negative space, hexagon sector.

Conventions (given to reader in skill-huruf-first.md):
- Fourfold: one joined word repeated 4x, rotated 90deg each side of a
  square (pinwheel). Answer = the word ONCE.
- Negative-space: one joined word in WHITE cells cut out of a solid dark
  field (figure/ground inverted; dots are white squares too). Answer = word.
- Hexagon: one joined word repeated 6x, rotated 60deg around a centre
  (sector/tangential). Isolate one sector, rotate to baseline.
  Answer = the word ONCE.
Still clean synthetic grid, not historical Banna'i facsimile.
"""
import argparse, json, random
from pathlib import Path
from PIL import Image, ImageDraw
from generate import GLYPHS, DOTS_ABOVE, DOTS_BELOW, DOT_X, normalize
from generate_level2 import NON_JOINING

STRIP_H = 9  # dot row + gap + 5 body rows + gap + dot row

def word_cells(word):
    """Joined word with a blank gap row between dots and body.

    Level-1/2 renderer puts dots adjacent to the body, so ق/ف dots read
    as prongs and ي dots as a tooth-dip (Level-3 v1 quiz: 4/10, dots
    systematically missed). Here dots are isolated squares.
    """
    letters = list(reversed(normalize(word)))
    cells, x = set(), 0
    for i, ch in enumerate(letters):
        if ch not in GLYPHS: raise ValueError(ch)
        for ry, row in enumerate(GLYPHS[ch]):
            for rx, c in enumerate(row):
                if c == "#": cells.add((x + rx, ry + 2))
        for dx in DOT_X.get(DOTS_ABOVE.get(ch, 0), []): cells.add((x + dx, 0))
        for dx in DOT_X.get(DOTS_BELOW.get(ch, 0), []): cells.add((x + dx, 8))
        if i < len(letters) - 1 and letters[i + 1] not in NON_JOINING:
            cells.add((x + 5, 5))  # baseline connector
        x += 6
    return cells, max(x - 1, 1)

FG = (10, 60, 40)
BG = (250, 248, 240)
GOLD = (180, 140, 40)


def cells_image(cells, w, h, module=24, fg=FG, bg=BG, pad=2):
    img = Image.new("RGB", ((w + 2 * pad) * module, (h + 2 * pad) * module), bg)
    d = ImageDraw.Draw(img)
    for cx, cy in cells:
        x0, y0 = (cx + pad) * module, (cy + pad) * module
        d.rectangle([x0, y0, x0 + module - 1, y0 + module - 1], fill=fg)
    return img


def render_fourfold(word, module=24):
    wc, w = word_cells(word)
    side = w + STRIP_H
    cells = set()
    # top strip, then rotate 90/180/270 CW around centre
    top = {(cx + STRIP_H, cy) for cx, cy in wc}
    cur = top
    for _ in range(4):
        cells |= cur
        cur = {(side - 1 - y, x) for x, y in cur}
    # centre marker (decoration, not a dot/letter)
    c = side // 2
    cells.add((c, c))
    img = cells_image(cells, side, side, module)
    # recolour centre marker gold
    d = ImageDraw.Draw(img)
    x0, y0 = (c + 2) * module, (c + 2) * module
    d.rectangle([x0, y0, x0 + module - 1, y0 + module - 1], fill=GOLD)
    return img


def render_negative(word, module=26):
    wc, w = word_cells(word)
    side = max(w, STRIP_H) + 4
    x0, y0 = (side - w) // 2, (side - STRIP_H) // 2
    white = {(cx + x0, cy + y0) for cx, cy in wc}
    cells = {(x, y) for x in range(side) for y in range(side)} - white
    return cells_image(cells, side, side, module)


def render_hexagon(word, module=17, canvas=980):
    wc, w = word_cells(word)
    strip = Image.new("RGBA", (w * module, STRIP_H * module), (0, 0, 0, 0))
    d = ImageDraw.Draw(strip)
    for cx, cy in wc:
        d.rectangle([cx * module, cy * module,
                     cx * module + module - 1, cy * module + module - 1],
                    fill=FG + (255,))
    img = Image.new("RGB", (canvas, canvas), BG)
    radius = int(canvas * 0.36)
    for k in range(6):
        layer = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
        layer.alpha_composite(
            strip, ((canvas - strip.width) // 2,
                    canvas // 2 - radius - strip.height // 2))
        layer = layer.rotate(-60 * k, resample=Image.NEAREST,
                             center=(canvas // 2, canvas // 2))
        img.paste(Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB"),
                  (0, 0))
    # centre marker
    d = ImageDraw.Draw(img)
    c, r = canvas // 2, module // 2
    d.rectangle([c - r, c - r, c + r, c + r], fill=GOLD)
    return img


RENDER = {"fourfold": render_fourfold, "negative": render_negative,
          "hexagon": render_hexagon}
POOLS = {
    "fourfold": ["محمد", "علي", "نور", "سلام", "وقف", "حسين"],
    "negative": ["علي", "الله", "يونس", "فاطمة", "حسن", "كتاب"],
    "hexagon": ["سبحان", "رحمن", "نور", "سلام", "حسين", "وقف"],
}
COUNTS = {"fourfold": 4, "negative": 3, "hexagon": 3}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="pipeline/quiz-level3")
    ap.add_argument("--seed", type=int, default=11)
    a = ap.parse_args()
    rng = random.Random(a.seed)
    picks = []
    for style, n in COUNTS.items():
        picks += [(p, style) for p in rng.sample(POOLS[style], n)]
    rng.shuffle(picks)
    out = Path(a.out)
    (out / "blind").mkdir(parents=True, exist_ok=True)
    answers = []
    for i, (phrase, style) in enumerate(picks, 1):
        name = f"q{i:02d}.png"
        RENDER[style](phrase).save(out / "blind" / name)
        answers.append({"id": f"q{i:02d}", "file": name,
                        "reading": phrase, "style": style})
    (out / "answers.json").write_text(
        json.dumps(answers, ensure_ascii=False, indent=2))
    print(f"{len(answers)} level3 items -> {out}/blind")


if __name__ == "__main__":
    main()
