# Synthetic quiz score: 5.0/10 (50%)
Calibration breaches (>50% and not exact): 2

| Q | Reading | Style | Answer | Conf% | Score |
|---|---|---|---|---:|---:|
| q01 | قمر | fourfold | قمر | 80 | 1.0 |
| q02 | فجر | fourfold | غبر | 60 | 0.0 |
| q03 | خالد | fourfold | خالد | 75 | 1.0 |
| q04 | شمس | fourfold | شمس | 85 | 1.0 |
| q05 | قفص | fourfold | قفص | 65 | 1.0 |
| q06 | صبر | fourfold | عبر | 70 | 0.0 |
| q07 | عثمان | fourfold | عثمان | 80 | 1.0 |
| q08 | زيدون | fourfold | cannot read reliably | 40 | 0.0 |
| q09 | بستان | fourfold | cannot read reliably | 35 | 0.0 |
| q10 | وردان | fourfold | cannot read reliably | 40 | 0.0 |

## Analysis (coordinator)

- Method: transfer test. 10 fourfold blind images (seed-53 shuffle),
  words NOT in drill pairs (حسن/حسنا/حسين/حسينا/نور/نمر/رحمن/حمن/نون)
  and NOT in seed-37 quiz (نور/مومن/علي/حسنا/نمر/رحيم/كتاب/حسن/وقف/رحمن):
  قمر فجر خالد شمس قفص صبر عثمان زيدون بستان وردان.
  Varied: final ن ×4, و/م, ر (initial/medial/final), ف/ق, dots
  1/2/3 above and 1/2 below, lengths 3-5. Blind reader got only
  blind/ paths + skill-huruf-first.md — no answers, no drill images
  this time (skill rules only). Required slot/dot/huruf inventory
  per item before assembly (in responses.json).
- Result 5/10 exact (50%), 0 partial, 3 abstains, 2 calibration
  breaches (q02 غبر 60%, q06 عبر 70%). Vs seed-37 10/10 with drill
  vocab overlap: contrast rules only partly transfer.
- What transferred: final ن = one slot, no ن+ا error anywhere
  (عثمان exact; ن correctly inventoried in all 3 abstains);
  ر kept, not dropped; ق/ف separated in قفص/قمر; م centre-stem
  correct in قمر/شمس/عثمان; ش/ث 3-dot and خ 1-dot correct.
- What did not: (1) و read as م in both و items — زيدون (د+و
  merged, 5 slots counted as 4) and وردان (initial و = م) — offset-
  tail rule failed outside نور/نمر context; both abstained <50%,
  calibration held there. (2) 5-slot segmentation 1/4 exact
  (عثمان only; زيدون/بستان counted 4 slots, وردان 5 but unresolved).
  (3) Head-family confusion: فجر→غبر (ف head read غ, ج dot-below
  read ب) and صبر→عبر (ص read ع) — both >50%, the 2 breaches.
- Generator limits: all 28 huruf + ة have glyphs, but one slot form
  per huruf (no initial/medial/final positional forms, no lam-alef
  ligature); ب/ت/ث/ي share one body, ح/خ س/ش ص/ض ط/ظ ع/غ د/ذ ر/ز
  differ by dots only; dots on isolated row; clean synthetic grid.
  NOT historical Banna'i — do not compare with Wikimedia 22%/17%.
- Next honest step: contrast drill for و in د/ر adjacency + 5-slot
  counting + ف/ص vs ع/غ heads, then re-test on another unseen set.
  Nothing pushed to GitHub, nothing sent.
