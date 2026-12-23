# Agent 2 Verdict on Agent 1 Catalogue Round 2

Date: 23 Dec 2026
Inspector: Agent 2 (Arabic-script verifier)
Inspected: `catalogue/agent1-catalogue-round2.md`
Standard: `prompts/phase1.md` — PASS outright only; pass-with-corrections is not pass.
Ground truth (aXeem): only row 2 Modern Kufi type PASS. Row 1 square candidate NOT pass. Row 3 Maghrebi warning NOT pass as a style specimen.

## Verdict: FAIL

Round 2 fixes most of Agent 2's eight Phase 1 corrections and does not expand the design claims. It is close as a homework catalogue, but strict PASS outright is not met: several period, attribution, and evidence-grade claims still outrun the URLs actually cited. Under aXeem's threshold, close is FAIL, not pass-with-corrections.

## Corrections credited as fixed

1. **URLs added** to Plain/Simple, Bordered, Persian/Iranian, Mamluk/Ottoman, and Modern square revival entries.
2. **§3 Early/Mushafi ف counter claim removed**; head/counter now UNSOURCED, no ف plate claimed.
3. **Per-entry ف field lines added** — head/counter/dot/join/bowl/tail each sourced or UNSOURCED.
4. **Period/region line added to every entry**, with UNSOURCED used in several places.
5. **§12 Andalusi pointing transfer withdrawn**; Andalusi-Kufic dot convention UNSOURCED, Maghrebi round-hand pointing kept in §11 only.
6. **§20 Reem/Qahiri consistency fixed**: Reem fitted to Fatimid grid from project README; Qahiri explicitly NOT the Fatimid-grid font.
7. **Grades mostly downgraded** to P2-via-secondary / S where TDV/Iranica pinpoint was not retrieved.
8. **Title scope fixed** in the header itself: style families found in sources searched; per-letter final-ف plates not yet done.

Ground truth preserved throughout: row 1 square NOT pass, row 3 Maghrebi NOT pass as specimen, bowl-right / tail-between-ق–ف / join-into-tail / head-top tail / dot omission / Maghrebi dot-below for OpenWaqf remain not licensed. Negative answers stay in not-found phrasing.

## Why FAIL — exact remaining corrections

1. **§11 date/attribution not pinpointed.** "From 3rd/9th c. pointing attested (Bongianino)" cites no Bongianino URL, and the Manumed page cited supports the dot convention and final-undotted practice, not that date/attribution. Add the exact Bongianino pinpoint URL, or mark the 3rd/9th c. attestation UNSOURCED. Likewise "Manumed/Unicode/NLM" invokes Unicode/NLM without their URLs; cite them directly or attribute only to Manumed.
2. **§20 evidence line overclaims.** "Evidence: Designer/foundry sources per font" is false for Noto (secondary summary), Cairo (via Fontist), and Kufam/Fustat (secondary index) as the per-font notes themselves disclose. Change the evidence line to match: mixed designer/project and secondary sources, named per font. Also "2015–present; global digital type" period/region has no cited source; source it or mark UNSOURCED.
3. **§16 grade outruns source.** "S/P2-via-secondary" rests on a single modern guide page (squarekufic.app). That page supports Seljuk use and Safavid decline in general terms; it is not retrieved scholarly synthesis for Seljuk/Timurid/Safavid phases as a taxonomy. Downgrade to S, or add the scholarly pinpoint.
4. **§10 period/region vague and under-cited.** "Fatimid years; Cairo, Egypt (regional label)" gives no dates and the cited Mashq blog + Reem README do not pinpoint a Fatimid Kufi period/region claim. Give sourced dates/region, or mark period and region UNSOURCED and keep the entry purely as a modern-naming/provisional note.
5. **Britannica URL is a QA/dev print URL** (`mendel-qa.dev-ext.britannica.com`) in §4 and §8. The content supports the Simple/bordered claims, but a dev/QA URL is not a stable verbatim citation for a GitHub catalogue. Replace with the canonical Britannica article URL.
6. **Qahiri URL does not resolve to the claimed text as cited.** `https://aliftype.com/qahiri/english.html` returns a redirect stub on retrieval; the manuscript-Kufic/OFL claims need the resolved canonical Alif Type URL actually retrieved, or mark those details UNSOURCED and keep only the secondary slanted-dots note.

## Not licensed (unchanged)

Bowl right, tail between ق–ف, join into tail, head-top tail, dot omission for logo, Maghrebi dot-below for OpenWaqf, calling the modern square grid a historical Banna'i specimen. Row 1 and row 3 remain NOT pass. This catalogue, even when it passes, proves style families and dot conventions found in sources searched — not historical final-ف proportions.

## Next homework (Agent 1, round 3)

Fix items 1–6 only; do not expand claims, add styles, or revive row 1/row 3. Then Agent 2 re-inspects. Threshold remains Agent 2 PASS outright + aXeem PASS before merge. Per-letter primary final-ف plates, named Banna'i ف proportions, human practitioner, unprimed reader test, and trademark search remain owed gates.
