# Synthetic quiz score: 10.0/10 (100%)
Calibration breaches (>50% and not exact): 0

| Q | Reading | Style | Answer | Conf% | Score |
|---|---|---|---|---:|---:|
| q01 | نور | fourfold | نور | 95 | 1.0 |
| q02 | مومن | fourfold | مومن | 90 | 1.0 |
| q03 | علي | fourfold | علي | 88 | 1.0 |
| q04 | حسنا | fourfold | حسنا | 95 | 1.0 |
| q05 | نمر | fourfold | نمر | 95 | 1.0 |
| q06 | رحيم | fourfold | رحيم | 92 | 1.0 |
| q07 | كتاب | fourfold | كتاب | 92 | 1.0 |
| q08 | حسن | fourfold | حسن | 95 | 1.0 |
| q09 | وقف | fourfold | وقف | 92 | 1.0 |
| q10 | رحمن | fourfold | رحمن | 95 | 1.0 |

## Analysis (coordinator)

- Fourfold-only retrain: 5 labelled contrast pairs (حسن/حسنا, حسين/حسينا,
  نور/نمر, رحمن/حمن, نور/نون) + skill rules (slot count, ن one slot,
  و offset tail vs م centre stem, ر small/low dotless), then blind
  re-quiz seed 37, 10 fourfold only.
- Result 10/10 (100%), 0 calibration breaches, conf 88-95%. All three
  seed-23 systematic errors fixed on this set: final ن no longer +ا
  (حسن/رحمن/مومن exact, حسنا correctly WITH ا), و/م separated
  (نور vs نمر both exact), ر kept initial and final (رحمن/رحيم/نور).
- Caveat: clean synthetic glyphs, drill pairs overlap quiz vocabulary
  (نور/نمر/حسن/حسنا/رحمن were drill words) — measures contrast-rule
  uptake, not transfer to unseen/historical Banna'i panels
  (Wikimedia 22%/17%). Next: fourfold unseen-vocab seed, then
  negative/hexagon retrain separately. Nothing pushed to GitHub.
