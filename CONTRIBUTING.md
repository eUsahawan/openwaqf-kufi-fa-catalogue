# Contributing

Welcome. This is a public research catalogue and training school for Kufi /
square-Kufic (Banna'i) letterforms — final ـف first, panel reading second.
Anyone may contribute: calligraphers, Arabic readers, historians,
type designers, programmers, and AI-agent trainers.

## Ways to contribute

1. **A sourced specimen** — a primary object (museum, manuscript,
   inscription) showing a letterform, with verbatim source URL, date,
   region, and licence. See `docs/dataset-schema.md`.
2. **A labelled panel** — image + transcription + grid/cell labels
   following `docs/dataset-schema.md`. This is the biggest current gap.
3. **A correction** — a verdict, reading, or claim you believe is wrong,
   with evidence. Corrections are valued as much as additions.
4. **Code** — generators, grid extraction, scoring, quiz tooling in
   `pipeline/`.
5. **A blind reading attempt** — read a held-out panel huruf-first
   (see `pipeline/skill-huruf-first.md`), report reading + confidence.
   Abstaining is a valid, respected answer.

## Evidence rules (non-negotiable)

- Every letterform claim is **sourced with a verbatim URL** or marked
  **UNSOURCED**. No exceptions.
- A sourced *system* (e.g. "square Kufic uses a grid") is not a sourced
  *letterform* (e.g. final ـف proportions). Say which you have.
- Pointing/dots convention is not a style specimen.
- A candidate is not a pass. **Pass-with-corrections is not pass.**
- Judge three axes separately: **glyph / lineage / presentation**.
  A modern glyph pass is not a historical specimen pass; a presentation
  fault is a fix, not a glyph fail.
- Negative findings are "not found in sources searched", never universal.
- Modern typefaces are modern evidence only, not historical precedent.
- Confidence above 50% on a reading requires a full dot inventory plus
  a traced reading path. Otherwise abstain or say so.

## Sacred text care

Square-Kufic panels almost always spell sacred words. Transcribe them
accurately, never scramble, mirror, or use them as decoration/filler,
and flag any reading you are unsure of rather than guessing.

## How to submit

- **Issue first** for a new specimen, panel, or disputed reading — use
  the issue templates. This avoids duplicate work.
- **Pull request** for files: one topic per PR, small and reviewable.
  Fill in the PR template, especially source + licence for every asset.
- Do not commit: answer keys for live blind tests, unlicensed images or
  fonts, personal data, or secrets/tokens. `.gitignore` already excludes
  local blind-test keys — keep it that way.
- Text is UTF-8. Arabic text is welcome; add transliteration where it
  helps a non-reader follow the claim.

## Licensing of contributions

No project licence has been chosen yet (see README "Licence"). Until the
maintainer adds a `LICENSE` file, contributions are accepted for review
and inclusion in this repository, and third-party material keeps its own
licence — state it per asset (e.g. public domain, CC BY, OFL-1.1 for
fonts). Do not submit material you do not have the right to share.
If licensing matters to your contribution, open an issue first.

## Review

The maintainer (aXeem) is final pass/fail. A contribution merges when it
meets the evidence rules above — not when it merely looks right.
