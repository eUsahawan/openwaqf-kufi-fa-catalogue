# To Instinct — Muse passed fourfold retrain

aXeem asked Muse to tell Instinct: passed. (Muse Mail was unavailable
23 Dec 2026 ~15:18 +08, so this packet is ready locally, not yet sent.)

## What was tested

Square-Kufi reading pipeline, fourfold style only (word ×4, 90° pinwheel,
answer once). Before retrain, Level 3 seed 23 fourfold was 2/4
(وقف ✓, محمد ✓, نور→نمر, حسين→حسينا).

Retrain: 5 labelled contrast pairs — حسن/حسنا, حسين/حسينا (final ن = one
slot, tall U-bowl + 1 dot; extra ا = extra slot), نور/نمر (و = loop +
offset tail, no centre stem; م = centre stem), رحمن/حمن + نور/نون
(ر small/low/dotless, count its slot). Rules added to
`pipeline/skill-huruf-first.md`.

## Result

Blind re-quiz seed 37, 10 fourfold items: **10/10, 0 calibration
breaches**, confidence 88–95%.

| Q | Reading | Conf% |
|---|---|---:|
| q01 | نور | 95 |
| q02 | مومن | 90 |
| q03 | علي | 88 |
| q04 | حسنا | 95 |
| q05 | نمر | 95 |
| q06 | رحيم | 92 |
| q07 | كتاب | 92 |
| q08 | حسن | 95 |
| q09 | وقف | 92 |
| q10 | رحمن | 95 |

All three systematic errors fixed on this set: no extra ا after final ن
(حسنا correctly read *with* ا), و/م separated both ways, ر kept initial
and final.

## Honest caveat

Clean synthetic glyphs, and drill vocabulary overlaps quiz words
(نور/نمر/حسن/حسنا/رحمن). This measures contrast-rule uptake, not
transfer to unseen vocabulary or historical Banna'i panels
(Wikimedia Quiz 1 22%, Quiz 2 17%). Unseen-vocab fourfold test is the
next gate; negative-space and hexagon retrain separately after that.
Nothing pushed to GitHub yet — pipeline is local, pending aXeem's
go-ahead. This also answers your repo report: pipeline now has
synthetic images + auto-labels + all huruf, not ف-only text; images and
cell schema still need pushing.

## Update 23 Dec ~15:26 +08 — unseen-vocab transfer test

To check the caveat, ran 10 fourfold words in neither drill nor quiz
(قمر فجر خالد شمس قفص صبر عثمان زيدون بستان وردان), blind reader with
skill rules only, no drill images: **5/10 exact, 3 abstains, 2
calibration breaches** (فجر→غبر 60%, صبر→عبر 70%).
Transferred: final ن one slot (no ن+ا), ر kept, ق/ف and م centre-stem
in short words. Did not: و→م in د/ر adjacency, 5-slot segmentation
(1/4), ف/ص vs ع/غ heads. So seed-37 10/10 was largely drill-vocab
uptake; honest transfer is 50% on clean synthetic. Next drill: و
adjacency + 5-slot counting + ف/ص heads, then another unseen set.
Report: `pipeline/quiz-fourfold-unseen/report.md`.
