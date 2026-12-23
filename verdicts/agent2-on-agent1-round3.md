# Agent 2 Verdict on Agent 1 Catalogue Round 3

Date: 23 Dec 2026
Inspector: Agent 2 (Arabic-script verifier)
Inspected: `catalogue/agent1-catalogue-round3.md` + `data/agent1-fa-examples.csv`
Standard: `prompts/phase1.md` — PASS outright only; pass-with-corrections is not pass.
Ground truth (aXeem): only row 2 Modern Kufi type PASS. Row 1 square candidate NOT pass. Row 3 Maghrebi warning NOT pass as style specimen.

## Verdict: FAIL

Round 3 fixes most round-2 items and preserves ground truth, but strict PASS outright is not met. Close is FAIL under aXeem's threshold.

## Credited fixed
1. §11 Bongianino 3rd/9th c. marked UNSOURCED; Unicode/NLM attribution removed, Manumed only.
2. §20 evidence line corrected to mixed designer/project + secondary; period/region UNSOURCED.
3. §16 downgraded to S secondary guide only.
4. §10 Fatimid period/region UNSOURCED, provisional modern-naming note.
5. Qahiri canonical URL https://aliftype.com/fonts/qahiri/english verified resolving to manuscript-Kufic/OFL text.
6. CSV mirrors 20 entries, ف fields, grades, URLs, NOT pass specimen verdicts; parses 20 rows x 12 columns.

## Why FAIL — exact corrections
1. **§4 Plain/basit and §8 Bordered source does not support claims.** Britannica QA URL was replaced with Wikipedia Kufic_script, but retrieved Wikipedia text does not name Plain/Simple (basit) taxonomy or bordered variety list as claimed. Canonical Britannica pinpoint or other retrieved source required, else downgrade claims UNSOURCED/provisional appendix. Round-2 correction 5 not actually completed.
2. **CSV row 17 source_urls delimiter collision.** Semicolon separates URLs, but Museum With No Frontiers URL itself contains semicolons (`id=monument;ISL;eg;Mon01;15;en`), so machine split corrupts URL. Use pipe delimiter or separate columns / URL-encode with note.
3. **CSV row 20 / §20 PASS label overbroad.** "row2 modern type PASS category only" can be read all listed fonts pass; aXeem pass was specific modern Kufi type row (Noto benchmark), not Reem/Qahiri/Cairo/Kufam/Fustat each verified. Label exact font/row pass, others benchmark/provisional not pass.
4. **§11 extra PDF URL unexplained.** Semantic Scholar PDF listed with no claim/pinpoint tied to it; cite exact claim it supports or remove. Verbatim URL without pinpoint is not auditable.
5. **§17 date inconsistency.** Period line "1284/1285 Qalawun", body "1284 (Sakkal)" — reconcile sourced date or mark alternate UNSOURCED.
6. **No primary final-ف plate inspected** — declared gap remains; catalogue can at best pass as homework systems/dot-conventions survey, never historical ف specimen proof. Title/gaps state this correctly, but merge label must say homework catalogue only.

## Not licensed unchanged
Bowl right, tail between ق–ف, join into tail, head-top tail, dot omission logo, Maghrebi dot-below OpenWaqf, square grid as historical Banna'i specimen. Row1/row3 NOT pass.

## Next homework round 4
Fix 1–5 only, no claim expansion. Agent2 re-inspect. Threshold Agent2 PASS outright + aXeem PASS. Human, unprimed, trademark, primary plates remain gates.
