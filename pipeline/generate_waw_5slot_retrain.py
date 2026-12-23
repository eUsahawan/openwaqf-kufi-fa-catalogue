#!/usr/bin/env python3
"""Fourfold retrain 2: و adjacency vs م + 5-slot counting.

Targets unseen-vocab transfer failures (5/10): و read as م in د/ر
adjacency (زيدون, وردان) and 5-slot words counted as 4.
Drill = labelled minimal/near-minimal contrast pairs; quiz = 10 fourfold
words in NEITHER drill nor any earlier quiz (seed-37, unseen seed-53).
"""
import argparse, json, random
from pathlib import Path
from generate_level3 import render_fourfold

DRILL_PAIRS = [
    ("وردان", "مردان",
     "initial slot: و loop bottom cell is OFFSET right (tail), no centre stem; "
     "م loop bottom cell is CENTRE stem. Both 5 slots - count slots first, "
     "then check bottom cell of slot 1 (rightmost)."),
    ("زيدون", "زيدمن",
     "د+و adjacency: و is its OWN slot after د (5 slots total), tail offset "
     "right, non-joining gap after و. زيدمن slot 4 is م: centre stem. "
     "Do not merge د+و into one slot."),
    ("سودان", "سمدان",
     "medial و after س: own slot, offset tail, gap after it before د. "
     "Medial م: centre stem directly under loop."),
    ("موسم", "ووسم",
     "same frame, slot 1 flips: م centre stem vs و offset tail; slot 2 و "
     "and slot 4 م in موسم - check EVERY loop slot's bottom cell, "
     "do not copy slot 1's verdict to other loops."),
    ("بستان", "بستا",
     "5 vs 4 slots: final ن is a whole extra slot (tall U-bowl + 1 dot "
     "above) left of ا. Count 6-module slots right-to-left BEFORE naming."),
    ("مساجد", "مسجد",
     "5 vs 4 slots: medial ا is a whole slot (central column) between س "
     "and ج. A tall column inside the word = ا slot, not part of neighbours."),
    ("كاتبة", "كاتب",
     "5 vs 4 slots: final ة is a whole slot (loop + 2 dots above) left of ب."),
    ("سلمان", "سلما",
     "5 vs 4 slots: م centre-stem loop is slot 3, then ا slot 4, ن slot 5. "
     "Long words: mark each slot boundary, inventory dots per slot, "
     "assemble last."),
]
# Unseen: not in drill, not seed-37, not unseen seed-53, not level pools.
QUIZ_POOL = ["موزون", "ديوان", "عنوان", "رمضان", "مكتبة",
             "حديقة", "مدارس", "سفينة", "نومان", "ورود"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="pipeline/quiz-waw-5slot-retrain")
    ap.add_argument("--seed", type=int, default=71)
    a = ap.parse_args()
    out = Path(a.out)
    (out / "drill").mkdir(parents=True, exist_ok=True)
    (out / "blind").mkdir(parents=True, exist_ok=True)
    manifest = []
    for i, (left, right, rule) in enumerate(DRILL_PAIRS, 1):
        for tag, word in (("a", left), ("b", right)):
            name = f"drill{i:02d}{tag}-{word}.png"
            render_fourfold(word).save(out / "drill" / name)
            manifest.append({"file": name, "reading": word,
                             "slots": len(word), "pair": i, "rule": rule})
    (out / "drill" / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2))
    rng = random.Random(a.seed)
    picks = QUIZ_POOL[:]
    rng.shuffle(picks)
    answers = []
    for i, phrase in enumerate(picks, 1):
        name = f"q{i:02d}.png"
        render_fourfold(phrase).save(out / "blind" / name)
        answers.append({"id": f"q{i:02d}", "file": name,
                        "reading": phrase, "style": "fourfold",
                        "slots": len(phrase)})
    (out / "answers.json").write_text(
        json.dumps(answers, ensure_ascii=False, indent=2))
    print(f"drill {len(manifest)} labelled + quiz {len(answers)} fourfold "
          f"seed={a.seed} -> {out}")

if __name__ == "__main__":
    main()
