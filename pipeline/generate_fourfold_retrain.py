#!/usr/bin/env python3
"""Fourfold-only retrain: labelled contrast drill + blind re-quiz (new seed).

Drill pairs target Level-3 seed-23 systematic errors:
- final ن read as ن+ا (حسن/حسنا, حسين/حسينا)
- و loop read as م (نور/نمر)
- small ر dropped (رحمن/حمن, نور/نون)
Quiz: 10 fourfold items only, answer = word once.
"""
import argparse, json, random
from pathlib import Path
from generate_level3 import render_fourfold

DRILL_PAIRS = [
    ("حسن", "حسنا", "final ن = ONE huruf: tall U-bowl walls + 1 dot above, in ONE 6-module slot. حسنا has an EXTRA slot left of ن with a central ا column."),
    ("حسين", "حسينا", "same: count slots right-to-left; extra ا = extra slot, not the ن bowl wall."),
    ("نور", "نمر", "و = loop + tail down-RIGHT offset below loop, NO centre stem, non-joining gap after it. م = loop + CENTRE stem below loop."),
    ("رحمن", "حمن", "initial ر is small/low (rows 3-5 only): arc head + tail, dotless (ز has dot above), non-joining. Count the rightmost slot; do not drop it."),
    ("نور", "نون", "final ر = small low arc+tail at leftmost slot; final ن = tall U-bowl + 1 dot above. Height + dot decide."),
]
QUIZ_POOL = ["حسن", "حسين", "نور", "رحمن", "محمد", "وقف", "سلام", "يونس", "كتاب", "علي", "حسنا", "نمر", "رحيم", "ناصر", "مومن", "حامد"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="pipeline/quiz-fourfold-retrain")
    ap.add_argument("--seed", type=int, default=37)
    a = ap.parse_args()
    out = Path(a.out)
    (out / "drill").mkdir(parents=True, exist_ok=True)
    (out / "blind").mkdir(parents=True, exist_ok=True)
    manifest = []
    for i, (left, right, rule) in enumerate(DRILL_PAIRS, 1):
        for tag, word in (("a", left), ("b", right)):
            name = f"drill{i:02d}{tag}-{word}.png"
            render_fourfold(word).save(out / "drill" / name)
            manifest.append({"file": name, "reading": word, "pair": i, "rule": rule})
    (out / "drill" / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2))
    rng = random.Random(a.seed)
    picks = rng.sample(QUIZ_POOL, 10)
    answers = []
    for i, phrase in enumerate(picks, 1):
        name = f"q{i:02d}.png"
        render_fourfold(phrase).save(out / "blind" / name)
        answers.append({"id": f"q{i:02d}", "file": name, "reading": phrase, "style": "fourfold"})
    (out / "answers.json").write_text(json.dumps(answers, ensure_ascii=False, indent=2))
    print(f"drill {len(manifest)} labelled + quiz 10 fourfold seed={a.seed} -> {out}")

if __name__ == "__main__":
    main()
