# Dataset schema — labelled panels & specimens

The catalogue so far is style-level evidence about final ـف. To teach
reading, each example must pair an image with a transcription and grid
labels. Minimum per example:

## Required fields

| Field | Meaning |
|---|---|
| `id` | Stable slug, e.g. `wikimedia-ali-door-01` |
| `image` | Panel image path/URL |
| `source_url` | Verbatim page where the image/reading came from |
| `licence` | Per-asset licence (PD, CC BY, OFL-1.1, …) — never assumed |
| `style` | e.g. square/Banna'i, eastern, modern type; `unknown` if unsure |
| `period_region` | Date/region if known, else `UNSOURCED` |
| `transcription` | Full reading in Arabic, or `UNREAD` |
| `transliteration` | Optional, helps non-readers |
| `module_px` | Grid module size in pixels (stroke = gap = 1 module) |
| `grid_rows`, `grid_cols` | Panel grid dimensions |
| `overlay_image` | Same panel with cell grid drawn, aligned |
| `letters` | Per-letter: huruf, form (initial/medial/final/isolated), cell coords `[[r,c],…]` |
| `dots` | Per dot: coords, shape (square/round), letter it belongs to, or `omitted` + convention |
| `words` | Per word: boundary cells, reading direction, start cell |
| `orientation` | Rotation needed to read (0/45/90/…), panel form (square/diamond/arch/hexagon/band) |
| `held_out` | `true` if reserved for blind testing — never train/drill on it |
| `reader_confidence` | 0–100, with dot inventory + traced path if >50 |
| `notes` | Traps: negative-space letters, colour paths, repeat units |

## Example (JSON)

See `data/panel-example.json`. A CSV header for bulk rows is in
`data/panels-template.csv` (one row per panel; `letters`/`dots`/`words`
as JSON strings, or split into sidecar JSON per panel for large panels).

## Rules

- No image without source + licence. No transcription without saying
  who read it and how sure they are.
- Held-out panels: answers/keys are **never** committed while a blind
  test is live. Commit the panel only after the test closes, or keep
  the key outside the repo.
- Synthetic panels must be labelled synthetic, with generator + seed.
  Synthetic scores do not compare directly with historical-panel scores.
- Scoring: exact word = 1, abstain counted separately (0), wrong answer
  above 50% confidence = calibration breach.
