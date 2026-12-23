# Synthetic quiz score: 3.0/10 (30%)
Calibration breaches (>50% and not exact): 6

| Q | Reading | Style | Answer | Conf% | Score |
|---|---|---|---|---:|---:|
| q01 | فاطمة | negative | خالق | 60 | 0.0 |
| q02 | وقف | fourfold | وقف | 85 | 1.0 |
| q03 | حسن | negative | حسنا | 70 | 0.0 |
| q04 | رحمن | hexagon | حمنا | 45 | 0.0 |
| q05 | نور | hexagon | نمر | 75 | 0.0 |
| q06 | محمد | fourfold | محمد | 90 | 1.0 |
| q07 | نور | fourfold | نمر | 75 | 0.0 |
| q08 | حسين | hexagon | حسينا | 70 | 0.0 |
| q09 | يونس | negative | يونس | 90 | 1.0 |
| q10 | حسين | fourfold | حسينا | 70 | 0.0 |

## Analysis (coordinator)

- By style: fourfold 2/4 (وقف, محمد exact; نور->نمر, حسين->حسينا),
  negative 1/3 (يونس exact; فاطمة->خالق, حسن->حسنا),
  hexagon 0/3 (رحمن->حمنا, نور->نمر, حسين->حسينا).
- Systematic huruf errors, not random: final ن tall-stem glyph read as
  ن+ا (extra ا) in 4/4 ن-final items; و loop read as م in both نور items
  (و tail vs م centre stem too subtle in synthetic glyphs); ر small
  glyph dropped (رحمن); فاطمة huruf segmentation failed (ف/ط/ة).
- Calibration poor: 6 breaches, wrong answers at 60-75%. Confidence
  gate not applied when huruf "traced cleanly" but assembly invented.
- v1 run (seed 11, dots adjacent to body): 4/10, 5 breaches —
  report-v1-dot-adjacency.md. Dot-gap fix helped وقف/يونس dots but
  overall score fell on a different/harder pick set; do not compare
  directly. Synthetic Level-3 (30-40%) is far below Level-1/2 clean
  linear/joined (100%) and closer to real-panel difficulty direction,
  but still synthetic glyph quirks, not historical Banna'i.
- Next drill: contrast ن-final vs ن+ا, و vs م, ر small glyph, ف/ط/ة
  segmentation; then re-quiz new seed. Real panels remain separate.
