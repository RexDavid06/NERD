# Verification Report

## Scope and method

Initial OCR: Tesseract 5.5.0 (eng), 2x upscaled autocontrast images, PSM 3 with targeted footer/page-number checks using OpenCV connected components.
Audit OCR: enhanced 3-4x upscaled CLAHE/unsharp/adaptive-threshold variants, PSM 3/4/6/7/10/11/12/13, tight crops, connected-component digit classification, and template matching.
Page 19 recovery pass: full-resolution 960 x 1280 inspection of `IMG-20261021-WA0072.jpg` with grayscale conversion, illumination flattening, denoising, CLAHE, unsharp masking, high-pass contrast stretching, Otsu/adaptive thresholding, rotation correction (-10° to +10°, plus 90°/180°/270°), a perspective-transform attempt, Fourier notch filtering, Richardson-Lucy deblurring, and Tesseract 5.5.0 PSM 3/4/6/7/11/12/13 with OEM 1 on multiple enhanced variants.
Reconstruction: python-docx. Diagrams: cropped from the original photographs; no generated or redrawn diagrams.
Signatures: declaration/approval/certification pages were reconstructed as editable text only; no handwritten signature images were inserted.

## Verification results

| Check | Result |
|---|---|
| Source photos | 61 JPGs found; 59 unique after removing 2 exact duplicates |
| Missing photos | None in the source set |
| WA0072 | Confirmed by user as printed page 19 source. Full-resolution enhancement/OCR pass recovered no verifiable text, calculation, figure or page-number glyph; original preserved in `output/page19_reference/` |
| Printed page 19 | Source-page sequence restored with a clearly flagged placeholder (footer `19`) between pages 18 and 20; no source content was invented |
| Narrative page order | Reconstructed from printed numbers and TOC; see page_inventory.md |
| Document sections | 59 sections: cover, preliminaries i-xiii, main text 1-45 including a flagged page-19 placeholder; each numbered source page is its own section with a literal footer label |
| Text editability | All body text is editable Word text |
| Page footers | Literal source-page labels; no automatic renumbering across the unassignable page 19 |
| Tables | 4 editable tables reconstructed: Table 3.1, Table 4.1, Table 4.2 main, Table 4.2 continuation |
| Diagrams | 12 cropped diagram images inserted from source photos; WA0076 crop corrected to exclude its caption, duplicate source caption removed; WA0072 content not inserted because it is unreadable |
| Render check | LibreOffice PDF render succeeded: 77 A4 pages; rendered source-label sequence is 17, 18, 19 (flagged placeholder), 20 |
| Signatures | No signature images inserted |
| Original files | Unmodified |

## Page 19 recovery investigation

**Source:** `final-year-project/IMG-20261021-WA0072.jpg` (960 x 1280 RGB, unchanged). Assigned to printed page 19 on user confirmation.

### Techniques applied

| Technique | Outcome |
|---|---|
| Grayscale conversion, autocontrast, global/local illumination flattening | No readable text; only smooth lighting gradients and compression texture |
| Bilateral/fast-NL Means denoising, CLAHE, unsharp masking | No readable text; OCR produced punctuation-only strings |
| High-pass contrast stretching and adaptive/Otsu thresholding | No glyph-like connected components attributable to text |
| Rotation correction: -10°, -5°, -2°, 0°, +2°, +5°, +10°, 90°, 180°, 270° | No improvement; dominant gradient orientations remain 0°/90° |
| Perspective correction attempt from longest near-horizontal/vertical edge intersections | No improvement; no stable document quadrilateral was detectable |
| Fourier notch filtering of strong periodic peaks (~25 cycles horizontal, ~28 cycles vertical) | Small Laplacian increase only; no OCR improvement |
| Richardson-Lucy deblurring (Gaussian PSF sigma 0.8, 1.2, 2.0; 20 iterations) | No OCR improvement |
| Tesseract 5.5.0 OEM 1, PSM 3/4/6/7/11/12/13, 1x-4x upscaling, per-channel and inverted variants | No output containing a verified English word, number, formula or `19` footer |

### Quantitative comparison

| Metric | WA0072 | Readable comparison pages (WA0068, WA0071) |
|---|---:|---:|
| Laplacian variance (uint8) | 2.80 | 2582-4513 |
| Laplacian variance (float32) | 36.4 | ~2582-4513 |
| High-pass standard deviation (sigma 3) | 2.34 | 6.44-8.91 |
| Row-energy autocorrelation text-line peaks (5-80 px) | none | 32-33 px peaks |
| OCR useful words | 0 | hundreds |

### Comparison of OCR attempts

All enhanced variants returned only strings such as `— ee ee ees`, `oe + Oe ee`, `—_—— —* ——- 0 7 a ae`, and similar punctuation/noise. No variant produced a word from the document vocabulary, no repeated footer digits, and no calculation. Results were consistent across PSM modes, rotations, channels, thresholds and deblurring; the failure is due to missing recoverable detail in the source photograph, not a single OCR setting.

### Conclusion and required replacement

The supplied photograph is too defocused/low-contrast to recover page 19 content. No words, calculations, figures or page-number glyphs could be verified, so none were inserted. A clearly flagged placeholder with footer `19` was inserted between pages 18 and 20. Enhanced reference images are stored in `output/page19_reference/` outside the DOCX.

A replacement photograph must show: the entire page flat and square in frame; all four edges and the printed footer visible; even diffuse lighting with no glare or shadow; sharp focus and no motion blur; minimal JPEG compression; preferably at least 2000 x 2800 px; and the printed `19` footer legible.

## Confidently verified calculations

- Battery: `P = V × I = 12 V × 5 A = 60 W`.
- Shaft: `T = 60P/(2πN) = 60 × 120/(2π × 1400) = 0.819 Nm`.
- Shaft: `M = 245 N × 0.3048 / 2 = 37.34 Nm`; `σmax = 297/2 = 148.5 MPa`; `τmax = 148.5/2 = 74.25 MPa`.
- Chain velocity: `V = πDN/12 = 3.142 × 0.0762 × 150 / 12 = 2.99 m/s`.
- Effective tension: `F = 58.8 × (20.59 + 14.21) = 2046.24 N`.
- Motor torque: `T = 1.45 × 0.003 × 0.09 = 3.9 × 10⁻⁴ Nm`.
- Efficiency: `(4.925 / 6) × 100 = 82.08%`.

## Remaining uncertainties

1. **Image visibility limitation:** this agent cannot visually inspect images; all decisions are based on OCR and image analysis. A human should compare each DOCX page against its source photo.
2. **Printed page 19:** source is confirmed as WA0072 but unreadable; only a flagged placeholder is present. Do not invent replacement content.
3. **WA0072:** no verifiable content or page-number glyph was recovered; original and enhanced references are outside the DOCX. A clearer photograph is required.
4. **Battery charge/discharge section (photo 0037):** only `P = 12 V × 5 A = 60 W` is readable; later charge/discharge expressions remain OCR-garbled.
5. **Load on the chain (photo 0043):** source prints `L = 5.88 × 0.5 × 14.21 = 20.59 N`, but the arithmetic gives 41.78 N. The printed value was preserved and flagged, not silently changed.
6. **Bill of Materials total:** the printed total is NGN 80,700, but the OCR-readable itemised costs sum to about NGN 60,000 (NGN 69,900 including the continuation page). Item values are preserved as printed; the discrepancy is flagged.
7. **Table 1.2 (Electric Motor Specifications):** listed in the List of Tables but no corresponding table was found in any photograph.
8. **OCR accuracy:** the following pages still need close proofreading: 0037, 0047, 0049, 0051, 0053, 0056, 0071, 0072, 0073, 0074, 0075, 0077, 0079, 0081, 0082.
9. **Figure captions:** appendix figure captions are inferred from nearby OCR labels; List of Figures captions were preserved for Figures 3.1-3.4.

## Page-by-page status

| Document page | Photo | OCR characters | Status |
|---|---|---:|---|
| cover | IMG-20261021-WA0024.jpg | 185 | reconstructed; proofread recommended |
| i | IMG-20261021-WA0028.jpg | 390 | reconstructed; proofread recommended |
| ii | IMG-20261021-WA0034.jpg | 461 | reconstructed; proofread recommended |
| iii | IMG-20261021-WA0025.jpg | 362 | reconstructed; proofread recommended |
| iv | IMG-20261021-WA0027.jpg | 174 | reconstructed; proofread recommended |
| v | IMG-20261021-WA0040.jpg | 806 | reconstructed; proofread recommended |
| vi | IMG-20261021-WA0026.jpg | 1175 | reconstructed; proofread recommended |
| vii | IMG-20261021-WA0032.jpg | 706 | reconstructed; proofread recommended |
| viii | IMG-20261021-WA0029.jpg | 652 | reconstructed; proofread recommended |
| ix | IMG-20261021-WA0078.jpg | 91 | reconstructed; proofread recommended |
| x | IMG-20261021-WA0044.jpg | 330 | reconstructed; proofread recommended |
| xi | IMG-20261021-WA0031.jpg | 190 | reconstructed; proofread recommended |
| xii | IMG-20261021-WA0062.jpg | 605 | reconstructed; proofread recommended |
| xiii | IMG-20261021-WA0070.jpg | 261 | reconstructed; proofread recommended |
| 1 | IMG-20261021-WA0036.jpg | 1621 | reconstructed; proofread recommended |
| 2 | IMG-20261021-WA0030.jpg | 2085 | reconstructed; proofread recommended |
| 3 | IMG-20261021-WA0048.jpg | 1833 | reconstructed; proofread recommended |
| 4 | IMG-20261021-WA0054.jpg | 476 | reconstructed; proofread recommended |
| 5 | IMG-20261021-WA0058.jpg | 1758 | reconstructed; proofread recommended |
| 6 | IMG-20261021-WA0033.jpg | 2030 | reconstructed; proofread recommended |
| 7 | IMG-20261021-WA0066.jpg | 1900 | reconstructed; proofread recommended |
| 8 | IMG-20261021-WA0074.jpg | 529 | manual review required |
| 9 | IMG-20261021-WA0082.jpg | 1983 | manual review required |
| 10 | IMG-20261021-WA0038.jpg | 1710 | reconstructed; proofread recommended |
| 11 | IMG-20261021-WA0042.jpg | 1266 | reconstructed; proofread recommended |
| 12 | IMG-20261021-WA0046.jpg | 1184 | reconstructed; proofread recommended |
| 13 | IMG-20261021-WA0050.jpg | 2045 | reconstructed; proofread recommended |
| 14 | IMG-20261021-WA0052.jpg | 2055 | reconstructed; proofread recommended |
| 15 | IMG-20261021-WA0056.jpg | 147 | manual review required |
| 16 | IMG-20261021-WA0060.jpg | 1368 | reconstructed; proofread recommended |
| 17 | IMG-20261021-WA0064.jpg | 1322 | reconstructed; proofread recommended |
| 18 | IMG-20261021-WA0068.jpg | 572 | reconstructed; proofread recommended |
| 19 | IMG-20261021-WA0072.jpg | 0 | unreadable source; flagged placeholder with footer 19, no invented content |
| 20 | IMG-20261021-WA0076.jpg | 761 | reconstructed; proofread recommended |
| 21 | IMG-20261021-WA0080.jpg | 779 | reconstructed; proofread recommended |
| 22 | IMG-20261021-WA0035.jpg | 947 | reconstructed; proofread recommended |
| 23 | IMG-20261021-WA0037.jpg | 270 | manual review required |
| 24 | IMG-20261021-WA0039.jpg | 419 | reconstructed; proofread recommended |
| 25 | IMG-20261021-WA0041.jpg | 569 | reconstructed; proofread recommended |
| 26 | IMG-20261021-WA0043.jpg | 526 | reconstructed; proofread recommended |
| 27 | IMG-20261021-WA0045.jpg | 141 | reconstructed; proofread recommended |
| 28 | IMG-20261021-WA0047.jpg | 99 | manual review required |
| 29 | IMG-20261021-WA0049.jpg | 135 | manual review required |
| 30 | IMG-20261021-WA0051.jpg | 69 | manual review required |
| 31 | IMG-20261021-WA0053.jpg | 42 | manual review required |
| 32 | IMG-20261021-WA0057.jpg | 627 | reconstructed; proofread recommended |
| 33 | IMG-20261021-WA0055.jpg | 832 | reconstructed; proofread recommended |
| 34 | IMG-20261021-WA0059.jpg | 964 | reconstructed; proofread recommended |
| 35 | IMG-20261021-WA0061.jpg | 1348 | reconstructed; proofread recommended |
| 36 | IMG-20261021-WA0063.jpg | 357 | reconstructed; proofread recommended |
| 37 | IMG-20261021-WA0065.jpg | 1954 | reconstructed; proofread recommended |
| 38 | IMG-20261021-WA0067.jpg | 2456 | reconstructed; proofread recommended |
| 39 | IMG-20261021-WA0069.jpg | 441 | reconstructed; proofread recommended |
| 40 | IMG-20261021-WA0071.jpg | 74 | manual review required |
| 41 | IMG-20261021-WA0073.jpg | 0 | manual review required |
| 42 | IMG-20261021-WA0075.jpg | 17 | manual review required |
| 43 | IMG-20261021-WA0077.jpg | 20 | manual review required |
| 44 | IMG-20261021-WA0079.jpg | 0 | manual review required |
| 45 | IMG-20261021-WA0081.jpg | 40 | manual review required |

## Non-fabrication statement

No missing text was invented. The inserted page 19 contains only an editorial flag describing the unreadable source and the need for a clearer photograph; no source words, calculations, figures or footer glyph were guessed. Uncertain or unreadable content elsewhere remains as OCR output and is listed above for manual correction.

## Final interim deliverable checks

Final file: `output/Final_Project_Ecopy.docx` (3,138,119 bytes). `output/Reconstructed_Project.docx` is retained unchanged.

| Check | Result |
|---|---|
| DOCX package integrity | ZIP CRC test passed; 144 parts; opened successfully with python-docx |
| LibreOffice compatibility | Converted headlessly to PDF without errors |
| Microsoft Word compatibility | OOXML package is structurally valid; Microsoft Word was not available in this environment for a direct launch |
| Page count | 77 rendered A4 pages |
| Sections / source-page labels | 59 sections; complete sequence: cover, i-xiii, 1-45 including flagged `19` |
| Page 19 | Placeholder rendered on page 44 with footer `19`; no invented content |
| TOC / chapter sequence | TOC and chapters 1-5 retained; some headings/TOC entries remain OCR-garbled as in the source and are documented above |
| Diagrams | 12 inline cropped diagram images retained, each adjacent to its caption; no whole-page photograph inserted |
| Tables | 4 editable `Table Grid` tables retained (3.1, 4.1, 4.2 main and continuation) |
| Signatures | No handwritten signature images inserted |
| Original photographs | 61 JPGs retained; all SHA-256 prefixes match `page_inventory.md`; two byte-identical duplicates intentionally omitted from the DOCX |
| Calculations | Verified corrections retained; original arithmetic discrepancies preserved and flagged, not silently changed |

Outstanding issues remain as listed above: unreadable page 19, OCR-garbled TOC/appendix/flag pages, the flagged shaft-equation ambiguity, battery charge/discharge expressions, channel dimension, currency glyph, missing Table 1.2, and original calculation/total discrepancies.
