# OpenWaqf Kufi Fa Catalogue

Agent 1 (Kufi creator) and Agent 2 (Arabic-script verifier) retraining homework:
cataloguing final ـف forms across Kufi styles, evidence-labelled, for the
OpenWaqf logo work. GitHub is the school — catalogue, verdicts, lessons,
plates. Hugging Face comes later, only if a licensed dataset of primary
plates is built for model training/evaluation.

## Ground truth (aXeem, 23 Dec 2026, updated 12:28 +08)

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
- Row 5 Square Kufi grid construction (v1 plate): **FAIL** — modern
  candidate, no historical primary; not a pass. It was replaced in v2 by
  Cairo Kufi-based type (Mohamed Gaber, OFL-1.1): **PASS (aXeem)**.
- Seven-ـف plate (`plates/agent1-fa-7-kufic-styles.png`): **all 7 PASS
  (aXeem, 12:26–12:28 +08)** — Eastern primary, Noto, Qahiri, Reem, Cairo,
  Kufam (Wael Morcos, OFL-1.1), Fustat (Mohamed Gaber, OFL-1.1). Modern
  rows are glyph/style passes, not historical specimen passes.
- Four ending-script ـف plate (`plates/agent1-fa-4-ending.png`): Eastern
  كيف plus Noto/Qahiri/Reem وقف, incoming join and ending bowl/tail
  annotated.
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
  both parse cleanly; verdict fields updated to aXeem's all-7 ruling.
- GitHub: public repo
  https://github.com/eUsahawan/openwaqf-kufi-fa-catalogue created by aXeem
  23 Dec. Text snapshots pushed: catalogue commit `eb80a1c`, pipeline
  commit `cbba18c`. PNG plates are not in the repo yet — they remain
  local, to be added later, so plate paths above are local references
  until then. Reading pipeline, quiz reports and scores are in
  `pipeline/` (synthetic scores measure huruf assembly only; real
  packed panels remain much harder).

## Layout

- `catalogue/` — Agent 1 / Agent 2 catalogues, retrain + Rounds 2–5
- `verdicts/` — cross-inspections, Phase 1 + Rounds 2–5, the 23 Dec
  three-ـف ground-truth verdict, and the 3-/5-styles plate verdicts
- `lessons/` — system ≠ letterform, pointing ≠ specimen, candidate ≠ pass,
  glyph / lineage / presentation axes, Reem retrain lessons
- `plates/` — eastern ـف plate, primary-hunt notes, 3- and 5-styles plates
- `data/` — ـف examples CSVs with sources and verdicts
- `prompts/phase1.md` — the Phase 1 training prompt
- `pipeline/` — huruf-first reading skill, synthetic generators,
  scoring, blind-quiz reports
- `docs/dataset-schema.md` — labelled-panel schema for contributors
- `CONTRIBUTING.md` / `CODE_OF_CONDUCT.md` — how anyone can help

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


## Contribute — public, anyone welcome

This repo is public so anyone can improve it: calligraphers, Arabic
readers, historians, type designers, programmers, agent trainers.
Start with [CONTRIBUTING.md](CONTRIBUTING.md). Biggest gaps: labelled
real panels (image + transcription + grid/cell labels, see
[docs/dataset-schema.md](docs/dataset-schema.md)), primary final-ـف
specimens for early/square styles, and corrections with evidence.
Open an issue (templates provided) or a small pull request.

## Licence

No project licence has been chosen yet — there is intentionally no
`LICENSE` file, so no reuse rights beyond GitHub's terms are granted
until the maintainer adds one. Third-party material keeps its own
licence, stated per asset (public-domain museum images, OFL-1.1 fonts
such as Noto/Qahiri/Reem/Cairo/Kufam/Fustat, Wikimedia licences in
`data/wikimedia-square-kufic.csv`). Do not submit material you do not
have the right to share; if licensing matters to you, open an issue.
