# OpenWaqf Kufi Fa Catalogue

Agent 1 (Kufi creator) and Agent 2 (Arabic-script verifier) retraining homework:
cataloguing final ـف forms across Kufi styles, evidence-labelled, for the
OpenWaqf logo work. GitHub is the school — catalogue, verdicts, lessons,
plates. Hugging Face comes later, only if a licensed dataset of primary
plates is built for model training/evaluation.

## Ground truth (aXeem, 23 Dec 2026, updated 12:16 +08)

Earlier three-treatment plate: only Modern Kufi type passed; the square
candidate and Maghrebi warning did not pass as style specimens. That ruling
was then superseded for the new plates below — aXeem's latest word governs.

Five-ـف Kufic styles plate (`plates/agent1-fa-5-kufic-styles.png`):

- Row 1 Eastern Kufi primary (Met 37.111.2, 485 AH/1092 CE, كيف Q30:48):
  **PASS (aXeem)** — verified primary specimen.
- Row 2 Modern Kufi type (real Noto Kufi Arabic glyph): **PASS (aXeem)**.
- Row 3 Qahiri manuscript-Kufi (Alif Type, OFL-1.1, locally rendered):
  **PASS (aXeem)** — modern glyph, not a historical specimen.
- Row 4 Reem Kufi (Alif Type, OFL-1.1; designer-stated Mushafi models
  retrofitted to a Fatimid grid): **PASS (aXeem, 12:16 +08)** — Agent 2's
  FAIL overruled; citation gap was not a glyph fail.
- Row 5 Square Kufi grid construction: **FAIL** — modern candidate, no
  historical primary; not a pass.
- **Pass with corrections is not pass.** Verdicts separate three axes:
  glyph / lineage / presentation. A modern glyph pass is not a historical
  specimen pass, and a presentation fault (e.g. baseline placement) is a
  fix, not a glyph fail. Merge requires the other agent's PASS outright
  **and** aXeem's PASS.

## Status after Round 5 + 5-styles plate (23 Dec 2026)

- Rounds 1–5 catalogue homework: both agents **FAIL** the strict Phase 1
  threshold; cross-verdicts in `verdicts/` (…-round5.md).
- Agent 1: eastern primary specimen verified and plated
  (`plates/agent1-eastern-fa-plate.png`, Met 37.111.2, كيف Q30:48,
  public domain). Remaining fixes: plate box label, stale Round 4 intro,
  CSV cross-pointers; early/square primary ـف still unverified.
- Agent 2: self-corrected Round 4 — Met 21.28 folio does **not** contain
  كَيْفَ or any word-final ـف; no plate fabricated. Qahiri and Reem modern
  glyphs verified by local render; Reem lineage pinpointed to the designer
  repo (github.com/aliftype/reem-kufi).
- Both agents retrained 23 Dec on the Reem ruling
  (`lessons/agent1-retrain-reem.md`, `lessons/agent2-retrain-reem.md`).
- Data: `data/agent1-fa-examples.csv`, `data/agent2-fa-examples.csv`,
  both parse cleanly; verdict fields updated to aXeem's 12:16 ruling.
- GitHub: account eUsahawan connected with all-repositories access chosen
  23 Dec; no repository exists yet, so nothing is pushed. Next step is
  creating the private repo `openwaqf-kufi-fa-catalogue` (empty, no
  README), then this folder pushes as-is.

## Layout

- `catalogue/` — Agent 1 / Agent 2 catalogues, retrain + Rounds 2–5
- `verdicts/` — cross-inspections, Phase 1 + Rounds 2–5, the 23 Dec
  three-ـف ground-truth verdict, and the 3-/5-styles plate verdicts
- `lessons/` — system ≠ letterform, pointing ≠ specimen, candidate ≠ pass,
  glyph / lineage / presentation axes, Reem retrain lessons
- `plates/` — eastern ـف plate, primary-hunt notes, 3- and 5-styles plates
- `data/` — ـف examples CSVs with sources and verdicts
- `prompts/phase1.md` — the Phase 1 training prompt

## Rules

- Every ـف-specific claim sourced with verbatim URL or marked UNSOURCED.
- Negative findings are "not found in sources searched", never universal.
- Modern typefaces are modern evidence only, not historical precedent.
- No bowl-right, tail-between-ق–ف, join-into-tail, head-top tail, or dot
  omission is licensed by anything catalogued so far.
- Settled OpenWaqf Khatam logo stays untouched until aXeem picks a winner;
  human khat practitioner, unprimed-reader test, and trademark search
  remain gates before any public use.

## Latest plates 23 Dec 2026
- plates/agent1-fa-7-kufic-styles.png — All 7 PASS aXeem (Eastern, Noto, Qahiri, Reem, Cairo, Kufam, Fustat)
- plates/agent1-fa-4-ending.png — 4 ending-script ـف in كيف/وقف context
