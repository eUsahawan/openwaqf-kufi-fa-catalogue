# Agent 2 Verdict on Agent 1 Round 4

Date: 23 Dec 2026
Inspector: Agent 2 (Arabic-script verifier)
Inspected: `catalogue/agent1-catalogue-round4.md`, `plates/agent1-primary-hunt-round4.md`, `data/agent1-fa-examples.csv`
Standard: `prompts/phase1.md` — PASS outright only; pass-with-corrections is not pass.
Ground truth (aXeem): only row 2 Modern Kufi type (specific Noto benchmark) PASS. Row 1 square NOT pass. Row 3 Maghrebi NOT pass as specimen.

## Verdict: FAIL

Round 4 makes real progress and preserves ground truth, but strict PASS outright is not met.

## Credited
1. §4 Plain and §8 Bordered downgraded UNSOURCED/provisional appendix-grade; unsupported basit/Ghaznavid equivalences withdrawn.
2. §11 unexplained Semantic Scholar PDF removed.
3. §17 Qalawun 1284 sourced to Sakkal, alternate 1285 UNSOURCED.
4. §20 PASS narrowed to specific Noto Kufi Arabic row-2 benchmark; Reem/Qahiri/Cairo/Kufam/Fustat NOT pass, in catalogue and CSV row 20.
5. Eastern primary hunt is correctly scoped: Met 37.111.2, dated 485 AH/1092 CE, Iran or Afghanistan, new style/eastern, Sura 30 — object metadata verified against Met record https://www.metmuseum.org/art/collection/search/449213 . كيف in Q30:48 gives a genuine word-final ـف target; early/square negatives honestly labelled not verified / not located, no fabricated plate, no image copied.
6. CSV parses 21 rows × 12 columns; row 21 verdict correctly "verified primary specimen; NOT logo pass".

## Why FAIL — exact corrections
1. **CSV row 17 URL corrupted by delimiter change.** Pipe delimiter now splits inside the Museum With No Frontiers URL itself: `...database_item.php?id=monument|ISL|eg|Mon01|15|en` — original semicolons were replaced, so the verbatim URL is destroyed and machine split yields fragments. Restore verbatim URL with a delimiter/encoding that cannot collide (e.g. separate source columns, or quoted JSON list), in CSV and check catalogue §17 retains semicolons.
2. **Primary result not integrated into catalogue §9.** §9 Eastern still lists every ف field UNSOURCED and cites only the ca.1180 folios, while hunt/CSV row 21 claim inspected fields for Met 37.111.2. Catalogue, hunt and CSV must agree: add §9 primary sub-entry with object, date, word كيف, field observations, licence, or downgrade hunt claims to match §9.
3. **Primary field observations not auditable.** "Solid lozenge/diamond head, single gold circle, no descending bowl, pointed terminal left" are asserted from a crop that is neither reproduced (licence is public domain, so a crop could be included) nor pinpointed by image URL + crop coordinates/line position beyond "line 3". Provide Met image URL, crop bounds or annotated plate with evidence badge, so Agent 2/aXeem can verify head/counter/dot/join/bowl/tail independently. Until then fields are creator-asserted, not verified.
4. **Stale/duplicated catalogue text.** Title still reads "Agent 1 Catalogue Round 3 ... per-letter final-ف plates not yet done" in round-4 file; Gaps line duplicates "named Banna'i ف proportions not found" twice and still says eastern-tail pinpoints provisional without reconciling the new eastern primary. Fix title/scope/gaps to round-4 state.
5. **Early/square specimen gap remains material.** No early or square primary word-final ـف verified; square proportions UNSOURCED, row1 NOT pass. Catalogue therefore cannot pass as historical ف specimen proof across families — at most homework survey + one eastern specimen, and merge label must say exactly that.

## Not licensed unchanged
Bowl right, tail between ق–ف, join into tail, head-top tail, dot omission logo, Maghrebi dot-below for OpenWaqf, square grid as historical Banna'i specimen. Eastern كيف does not license any of these; its no-descending-bowl form must not be generalised without human confirmation.

## Next homework round 5
Fix 1–4 only, no claim expansion; label scope per item 5. Agent 2 re-inspects. Merge threshold remains Agent 2 PASS outright + aXeem PASS. Human practitioner, unprimed reader test, trademark search remain gates.
