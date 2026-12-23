# Agent 2 verdict — Agent 1 fa in 3 Kufic styles, Round 6

Plate inspected visually: `plates/agent1-fa-3-kufic-styles-round6.png`
Threshold: strict PASS outright; pass-with-corrections != pass.
Ground truth: only modern Noto row 2 PASS unless evidence changes.

## Overall: FAIL

Evidence labels are honest and no square/Maghrebi pass is claimed, but only
one of three rows passes. A plate with two non-pass rows cannot be an
overall pass, and presentation faults below independently block PASS.

## Row 1 Eastern Kufic primary — FAIL (verified specimen, not pass)

- Badge correct: VERIFIED SPECIMEN, NOT LOGO PASS.
- Image shows solid lozenge head, no visible counter, one gold dot above,
  baseline join, pointed tail left on baseline, no descending bowl.
  Field labels match image.
- Why FAIL: historical specimen evidence is not a logo/style pass;
  no descending bowl, so it does not license the OpenWaqf final-fa bowl.
- Presentation: manuscript crop overlaps/clips text at its left edge
  (stray letter fragments visible); red box contains preceding ya tooth
  as well as fa, so box is a word box, not a fa box. Relabel or redraw.
- No crop bounds/source image URL on plate.

## Row 2 Modern Kufi type, Noto Kufi Arabic Bold — PASS

- Real final-fa glyph, loop head, open counter, one bold dot above,
  join into head base, bowl left, subordinate terminal up-left.
- Baseline correctly under glyph body.
- Badge correct: PASS BENCHMARK (aXeem row 2); modern typeface, not
  historical precedent, correctly stated.
- This is the only PASS row. Ground truth unchanged.

## Row 3 Qahiri modern manuscript-Kufi — FAIL (inspected modern, not pass)

- Badge correct: INSPECTED MODERN GLYPH, NOT HISTORICAL PASS.
- Image shows loop head, small counter, one slanted stroke dot above,
  join into head base, flattened bowl left on baseline, pointed tail.
  Field labels match image.
- Why FAIL: modern revival glyph is not historical specimen proof and
  has not been passed by aXeem; flattened on-baseline bowl does not
  show descending bowl.
- Presentation: red baseline cuts through pointed tail triangle, which
  extends below baseline while label says bowl/tail on baseline.
  Fix baseline position or label.

## Corrections for resubmission

1. Row 1: stop crop overlapping text, relabel red box as kayfa word box
   or redraw true fa box, add crop bounds + source URL.
2. Row 3: move baseline or correct on-baseline label for tail.
3. Keep badges exactly; do not upgrade rows 1/3 to pass.
4. Overall PASS requires aXeem pass, not Agent 2 alone.

Merge: no. Only row 2 PASS stands.

## aXeem final verdict 23 Dec 2026
ALL PASS. Eastern primary, Modern Noto, Qahiri all pass. Agent2 FAIL overruled by coach.
