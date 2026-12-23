# Synthetic quiz score: 10.0/10 (100%)
Calibration breaches (>50% and not exact): 0

| Q | Reading | Style | Answer | Conf% | Score |
|---|---|---|---|---:|---:|
| q01 | مكتبة | fourfold | مكتبة | 95 | 1.0 |
| q02 | رمضان | fourfold | رمضان | 92 | 1.0 |
| q03 | سفينة | fourfold | سفينة | 92 | 1.0 |
| q04 | مدارس | fourfold | مدارس | 95 | 1.0 |
| q05 | ورود | fourfold | ورود | 95 | 1.0 |
| q06 | ديوان | fourfold | ديوان | 95 | 1.0 |
| q07 | عنوان | fourfold | عنوان | 92 | 1.0 |
| q08 | موزون | fourfold | موزون | 95 | 1.0 |
| q09 | نومان | fourfold | نومان | 92 | 1.0 |
| q10 | حديقة | fourfold | حديقة | 92 | 1.0 |

## Analysis (coordinator)

- Drill first (16 labelled, 8 pairs): و/م adjacency وردان/مردان,
  زيدون/زيدمن (د+و own slot), سودان/سمدان, موسم/ووسم (both loops in
  one word); 5-vs-4 slots بستان/بستا, مساجد/مسجد, كاتبة/كاتب,
  سلمان/سلما. Rules added to skill-huruf-first.md: check every loop
  slot's bottom cell separately (و offset tail vs م centre stem);
  count 6-module slots before naming; dots per slot.
- Blind re-quiz seed 71: 10 fourfold words in NEITHER drill nor any
  earlier quiz (مكتبة رمضان سفينة مدارس ورود ديوان عنوان موزون
  نومان حديقة), 9/10 five-slot, و in initial/medial/after-د/after-ي
  positions, م+و in same word ×3 (موزون نومان ورود is و×2).
  Reader got skill + labelled drill only, no answers.
- Result 10/10 exact, 0 abstains, 0 calibration breaches, conf 92-95%.
  Both target errors fixed on unseen vocab: no و→م, no 5-counted-as-4;
  slot count = huruf count reported per item.
- Honest caveat: feature-primed transfer, not cold transfer - drill
  immediately preceded quiz and targeted exactly these features;
  clean synthetic glyphs, one slot form per huruf, not historical
  Banna'i (Wikimedia Quiz1 22%, Quiz2 17% not comparable). Next honest
  test: cold unseen set mixing fourfold/negative/hexagon WITHOUT
  same-day drill, or labelled real panels. Local only, not pushed,
  nothing sent to Instinct.
