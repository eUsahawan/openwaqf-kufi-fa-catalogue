# Low-time reading pipeline

Coach time ≈ 1 minute (verdict tap). Everything else automatic.

## Pieces

- `skill-huruf-first.md` — reading procedure: orient → dot inventory →
  huruf list → joining → assemble last → confidence gate. Give this to
  the reader agent before every quiz/read.
- `generate.py` — synthetic square-grid renderer (stroke=gap=1 module,
  RTL, square dots). Unlimited auto-labelled items; styles linear /
  framed / diamond. Level-1 isolated huruf, **not** historical Banna'i
  facsimile — packed panels still come from Wikimedia/kufic.info harvest
  (`../data/wikimedia-square-kufic.csv`, 159 files / 31 labelled).
- `score.py` — exact=1, token-overlap≥half=0.5, abstain=0; flags
  calibration breaches (>50% confidence, not exact).

## Loop

```bash
cd workspace/github/openwaqf-kufi-fa-catalogue
python3 pipeline/generate.py --n 10 --seed 42 --out pipeline/quiz-synthetic
# reader agent: blind/ images only + skill-huruf-first.md, no answers.json
# reader writes responses.json [{"id":"q01","answer":"الله","confidence":70}]
python3 pipeline/score.py --responses pipeline/quiz-synthetic/responses.json \
  --out pipeline/quiz-synthetic/report.md
```

Track % per round (Quiz1 Wikimedia 22%, Quiz2 17% — harder/photos).
Synthetic % measures huruf assembly only; do not compare directly with
packed-panel %.

## Level 2 — joined + packed

```bash
python3 pipeline/generate_level2.py --seed 7   # 5 joined + 5 packed
# reader: pipeline/quiz-level2/blind/ only + skill-huruf-first.md
python3 pipeline/score.py --answers pipeline/quiz-level2/answers.json \
  --responses pipeline/quiz-level2/responses.json \
  --out pipeline/quiz-level2/report.md
```

Joined = baseline connector, gap after non-joining huruf. Packed =
words stacked top-to-bottom in square frame.

## Level 3 — fourfold / negative-space / hexagon

```bash
python3 pipeline/generate_level3.py --seed 23  # 4 fourfold + 3 negative + 3 hexagon
# reader: pipeline/quiz-level3/blind/ only + skill-huruf-first.md
python3 pipeline/score.py --answers pipeline/quiz-level3/answers.json \
  --responses pipeline/quiz-level3/responses.json \
  --out pipeline/quiz-level3/report.md
```

Fourfold = word ×4 rotated 90° (answer once). Negative = white word
cut out of dark field. Hexagon = word ×6 rotated 60° (answer once).

## Fourfold retrain — contrast drill + re-quiz

```bash
python3 pipeline/generate_fourfold_retrain.py --seed 37
# reader: quiz-fourfold-retrain/drill/ (labelled) then blind/ only
python3 pipeline/score.py --answers pipeline/quiz-fourfold-retrain/answers.json \
  --responses pipeline/quiz-fourfold-retrain/responses.json \
  --out pipeline/quiz-fourfold-retrain/report.md
```

Drill pairs حسن/حسنا, حسين/حسينا, نور/نمر, رحمن/حمن, نور/نون
(final ن, و/م, ر). Seed-37 blind re-quiz: 10/10, 0 breaches —
contrast uptake on clean synthetic, drill vocab overlaps quiz.
Next: labelled real panels (Wikimedia/kufic.info) — same loop.
GitHub = school (data+scores); Hugging Face later only if a licensed
labelled dataset is worth training on.

## Fourfold unseen-vocab transfer test

`quiz-fourfold-unseen/` — 10 fourfold, words outside drill + seed-37
quiz (قمر فجر خالد شمس قفص صبر عثمان زيدون بستان وردان), reader got
skill rules only (no drill images). Score 5/10, 3 abstains,
2 calibration breaches. Final-ن/ر rules transferred; و→م in د/ر
adjacency, 5-slot segmentation, and ف/ص vs ع/غ heads did not.
Clean synthetic only, not historical Banna'i. Local only, not pushed.

## و adjacency + 5-slot retrain

```bash
python3 pipeline/generate_waw_5slot_retrain.py --seed 71
# reader: quiz-waw-5slot-retrain/drill/ (labelled) then blind/ only
python3 pipeline/score.py --answers pipeline/quiz-waw-5slot-retrain/answers.json \
  --responses pipeline/quiz-waw-5slot-retrain/responses.json \
  --out pipeline/quiz-waw-5slot-retrain/report.md
```

8 contrast pairs (و/م adjacency, 5-vs-4 slots), blind unseen-vocab
re-quiz 10/10, 0 breaches - feature-primed transfer on clean synthetic,
not cold/historical. Next: cold mixed-style set or real labelled panels.
