# Firefly extraction log, 2026-12-13/14

Source downloads: ~/workspace/browser_downloads/sess-2704317659/ and sess-3311519680/, originals untouched. 21 bulk ZIPs found, plus 16 Kling per-image PNGs (seq 10-25) and 2 earlier Kling PNGs. Entries renamed NN-VARIANT.ext in numeric order into per-collection folders here. Labeled contact sheets in contact-sheets/, all 22 visually inspected: bar scenes in SB slots, neon in CNR slots, ink/manual in TTRPG slots on every sheet. No sheet looks mis-mapped by variant order.

**Total extracted: 479 of 570 placed images.**

## Missing

- Collections with no ZIP on disk: 05 Gemini Nano Banana 2.1, 06 GPT Image 2.6 Flare, 07 GPT Image 2.6 Sunburst, 16 FLUX.2 [pro]. These match the browser report's no-file-at-click list exactly (05, 06, 07, 16), which corroborates the mapping below.
- Kling (02): 18 of 21 present. Missing SBD, TTRPG-70, TTRPG-70F (download failures), plus SBH which was filtered at generation and never existed.
- Ultra Raw (21): 21 of 21 present, SB1 filtered at generation.

## RF1 degradation warning

In 14 bulk ZIPs, entry 1 (RF1) arrived as a small cropped/zoomed rendition instead of the full image: collections 10, 11, 12, 13, 14, 15, 17, 18, 19, 20, 21, 22, 23, 24. Dimensions listed per collection below. RF1 is full-size in 01, 03, 04, 08, 09, 25, 26 and in Kling (per-image). The cropped RF1s should be re-downloaded per-image before whitepaper use.

## Per collection

| Coll | Model | Source | Count | Format | Dimensions | Mapping evidence |
|---|---|---|---|---|---|---|
| 01 | Firefly Image 5 | sess-2704317659 seq41, 2026-12-13T23:04Z, 184.7MB | 22 | PNG | 2311x1796 | Known, verified earlier |
| 02 | Kling Image 4.0 | per-image PNGs, sess-3311519680 seq10-25 + 2 earlier | 18/21 | PNG | 2496x1664/1665 | Reported download order; sheet verified |
| 03 | Flux 3 Image | seq59, 23:56Z, 213.2MB | 22 | PNG | 2515x1668 | Known |
| 04 | Gemini Nano Banana 3 | seq60, 00:00Z, 26.8MB | 22 | JPG | 1250x834 | Known, 1K |
| 05 | Gemini Nano Banana 2.1 | none | 0 | | | No file; browser reported no file at click |
| 06 | GPT Image 2.6 Flare | none | 0 | | | No file; see ambiguity note |
| 07 | GPT Image 2.6 Sunburst | none | 0 | | | No file; see ambiguity note |
| 08 | GPT Image 2.5 Sunburst | seq61, 00:10Z, 74.5MB | 22 | PNG | 1538x1027 | Arrival order among GPT 1K; ambiguity note |
| 09 | GPT Image 2.5 Flare | seq62, 00:12Z, 79.6MB | 22 | PNG | 1538x1027 | Arrival order among GPT 1K; ambiguity note |
| 10 | HUMAIN Image 1 | seq63, 00:15Z, 169.2MB | 22 | PNG | 2307x1796, RF1 786x615 crop | Position before Runway anchor; PNG vs JPG Firefly set; sheet shows Saudi dress, consistent with HUMAIN |
| 11 | Runway Gen-4 Image | seq64, 00:18Z, 64.1MB | 22 | PNG | 1442x1082, RF1 474x356 crop | Only 4:3 ZIP; certain |
| 12 | Firefly Image 4 Ultra | seq65, 00:20Z, 68.1MB | 22 | JPG | 2307x1796, RF1 786x615 crop | Arrival order among 9:7 JPG set |
| 13 | Firefly Image 4 | seq66, 00:23Z, 65.8MB | 22 | JPG | 2307x1796, RF1 786x615 crop | Arrival order among 9:7 JPG set |
| 14 | Firefly Image 3 | seq67, 00:25Z, 96.8MB | 22 | JPG | 2307x1796 all full | Arrival order among 9:7 JPG set |
| 15 | Firefly Image 3 (Fast) | seq68, 00:29Z, 6.2MB | 22 | JPG | 577x449, RF1 197x154 crop | Small size fits Fast; certain in practice |
| 16 | FLUX.2 [pro] | none | 0 | | | No file; browser reported no file at click |
| 17 | FLUX.1 Kontext [max] | sess-3311519680 seq0, 00:35Z, 51.6MB | 22 | PNG | 1186x883, RF1 387x288 crop | 74:55 aspect; arrival order vs 18 |
| 18 | FLUX.1 Kontext [pro] | seq1, 00:38Z, 47.5MB | 22 | PNG | 1186x883, RF1 387x288 crop | 74:55 aspect; arrival order vs 17 |
| 19 | FLUX1.1 [pro] | seq2, 00:40Z, 25.7MB | 22 | JPG | 1442x1090, RF1 477x362 crop | 45:34 JPG, as predicted; certain in practice |
| 20 | FLUX1.1 [pro] Ultra | seq3, 00:43Z, 73.5MB | 22 | JPG | 2371x1795, RF1 787x597 crop | 37:28, 22 entries |
| 21 | FLUX1.1 [pro] Ultra Raw | seq4, 00:46Z, 70.7MB | 21 | JPG | 2371x1795, RF1 787x597 crop | 37:28, 21 entries; certain |
| 22 | Gemini 3.1 (w/ Nano Banana 2) | seq5, 00:49Z, 204.3MB | 22 | PNG | 2531x1699, RF1 744x504 crop | 3:2 2K; arrival order vs 23 |
| 23 | Gemini 3 (w/ Nano Banana Pro) | seq6, 00:52Z, 198.5MB | 22 | PNG | 2531x1699, RF1 744x504 crop | 3:2 2K; arrival order vs 22 |
| 24 | GPT Image 2 | seq7, 00:55Z, 75.4MB | 22 | PNG | 1538x1027, RF1 451x302 crop | Position after Gemini pair, before custom models |
| 25 | Retro Noir Pop (beta) | seq8, 00:58Z, 71.7MB | 22 | JPG | 2307x1796 all full | Arrival order vs 26; sheet is orange/red noir, plausible |
| 26 | Surreal Sci-Fi Exploration (beta) | seq9, 01:00Z, 74.4MB | 22 | JPG | 2307x1796 all full | Arrival order vs 25; sheet is teal surreal, plausible |

## Ambiguity, stated plainly

Arrival order is the only evidence distinguishing same-aspect, same-size-class pairs: 08 vs 09 (GPT 2.5 Sunburst/Flare), 12 vs 13 vs 14 (Firefly 4 Ultra/4/3), 17 vs 18 (Kontext max/pro), 22 vs 23 (Gemini 3.1/3), 25 vs 26 (custom models, though sheet content supports the assignment). One further possibility cannot be excluded from disk evidence alone: the two GPT 1K ZIPs assigned to 08/09 could instead be late arrivals of 06/07 with 08/09 missing. The browser report that 05, 06, 07 showed no file at click, plus the Runway 4:3 anchor immediately after, makes 08/09 present and 06/07 missing the consistent reading, but it is not proof.

## JPG collections

04, 12, 13, 14, 15, 19, 20, 21, 25, 26 arrived as JPG. All others PNG.

## Re-pull verification, 2026-12-13 evening

Re-pull downloads mapped by timestamp, sequence, and size; all matched the reported order.

Part A bulk ZIPs, each 22 entries, extracted and renamed NN-VARIANT.ext, labeled sheets visually verified (bars in SB slots, neon in CNR slots, ink/manual in TTRPG slots):
- 05 Gemini Nano Banana 2.1: sess-3311519680 seq26, 220.8MB, PNG 2531x1699 all 22, RF1 full-size.
- 06 GPT Image 2.6 Flare: seq27, 84.3MB, PNG 1538x1026 all 22, RF1 full-size.
- 07 GPT Image 2.6 Sunburst: seq28, 80.8MB, PNG 1538x1026 all 22, RF1 full-size.
- 16 FLUX.2 [pro]: seq29, 38.6MB, JPG 1442x1090 all 22, RF1 full-size. Note RF1 and RF2 are near-identical (shared default seed, logged at generation).

Part B Kling per-image: SBD (seq30, 2496x1665), TTRPG-70 (seq31), TTRPG-70F (seq32) copied into 02-kling/ as 10-SBD.png, 20-TTRPG-70.png, 21-TTRPG-70F.png. Kling now 21/21 placed; SBH remains filtered at generation.

Part B RF1 per-image re-pull, verdict: STILL CROPPED in 13 of 14 collections. The re-downloaded RF1s are the same zoomed crop at essentially the same pixel dimensions as the bulk renditions (10: 783x609, 11: 472x354, 12: 783x609, 13: 783x609, 15: 196x153, 17: 385x286, 18: 385x286, 19: 476x360, 20: 783x593, 21: 783x593, 22: 741x497, 23: 741x497, 24: 448x299), visually confirmed on rf1-repull-check.jpg: zoomed details, engineer and full scene absent. The board cell itself holds the crop, so per-image download cannot recover the full frame. Exception: 14 Firefly Image 3 re-pull is full-frame 2304x1792, and its bulk RF1 was already full-size, so 14 was never actually degraded; the earlier log listing 14 among cropped collections was wrong. Re-pull files filed in each collection folder as 01-RF1-repull-cropped.ext (01-RF1-repull-full.jpg for 14); bulk RF1s left in place. Full-frame RF1 exists only in collections 01, 02, 03, 04, 05, 06, 07, 08, 09, 14, 16, 25, 26. RF1 remains a cropped rendition in 10, 11, 12, 13, 15, 17, 18, 19, 20, 21, 22, 23, 24.

## Final state

**570 of 570 placed Firefly images extracted and organized.** Every collection complete: 22/22 except Kling 21/21 and Ultra Raw 21/21 (SBH and SB1 filtered at generation, marked FILTERED on sheets). Plus Muse 22/22 and Midjourney v9 22/22 (2x2 grids). JPG collections: 04, 12, 13, 14, 15, 16, 19, 20, 21, 25, 26. All others PNG; Muse and Midjourney WebP.

Final labeled contact sheets: contact-sheets-final/, one per set for all 28 sets (5 per row, variant order, model and variant labels), plus 00-master-index-28x22.jpg (4700x4260, 28 rows by 22 variant columns). All 29 sheets visually inspected; variant order correct throughout. Remaining faults: RF1 cropped in the 13 collections listed above; same-aspect mapping ambiguity for 08/09, 12/13/14, 17/18, 22/23, 25/26 as noted earlier (06/07 now confirmed present, which resolves the 06/07 vs 08/09 alternative in favor of the current mapping).
