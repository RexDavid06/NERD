# Final Content Accuracy Audit

**Target:** `output/Reconstructed_Project.docx`
**Basis:** `output/verification_report.md`, `output/page_inventory.md`, `output/extracted_text/`, and the 61 original JPG photographs in `final-year-project/`.
**Status:** **NOT fully verified.** Unresolved OCR/visual items remain (see below).

## Scope and limitation

This audit re-examined every item flagged in `verification_report.md` plus every numerical statement in the reconstruction. Source evidence was gathered by re-OCR of the original photographs with 2x/3x/6-10x upscaling, CLAHE/unsharp/adaptive/Otsu variants, PSM 3/6/7/8/11/12/13, deskewing, digit-whitelist passes, and tight token-level crops. Engineering arithmetic was recomputed independently in Python.

**Important limitation:** this agent cannot visually inspect image content (no image input capability). All "comparison against the original image" statements below are OCR/image-analysis comparisons, not human visual confirmation. Items where OCR variants disagree are reported as unresolved rather than guessed.

## Counts

| Metric | Count |
|---|---:|
| Total discrepancies investigated | 39 |
| - engineering calculations / numeric substitutions | 12 |
| - additional OCR, unit and notation items in calculation text | 10 |
| - flagged narrative/diagram pages from verification report (excluding photo 0037) | 14 |
| - structural / source-coverage items | 3 |
| Confirmed OCR/reconstruction errors | 8 |
| Corrections applied to DOCX | 7 |
| Original mathematical errors flagged (not corrected) | 5 |
| Items requiring human review | 22 |

## 1. Engineering calculations — independent verification

All arithmetic below was recomputed with Python. Document page numbers are printed source-page labels, not rendered PDF page numbers.

| # | Doc page | Photo | Extracted calculation | Python result | Assessment |
|---:|---|---|---|---|---|
| E1 | 23 | IMG-20261021-WA0037.jpg | `P = V × I = 12 V × 5 A = 60 W` | 60 W | Correct. Source crop reads `12?5 = 60W`; multiplication sign inferred from context and consistent with report. |
| E2 | 24 | IMG-20261021-WA0039.jpg | `T = 60P/(2πN) = 60 × 120/(2π × 1400) = 0.819 Nm` | 0.818511 → 0.819 Nm | Arithmetic correct. Substitution `120` and `1400` confirmed in source OCR. Origin of P = 120 W is not derived on this page (author's input, preserved). |
| E3 | 24 | IMG-20261021-WA0039.jpg | `M = 245 N × 0.3048 / 2 = 37.34 Nm` | 37.338 → 37.34 Nm | Correct. Units N·m consistent (0.3048 m = 1 ft). |
| E4 | 24 | IMG-20261021-WA0039.jpg | `σmax = 297/2 = 148.5 MPa` | 148.5 MPa | Correct; 297 MPa matches Table 3.1 yield strength, factor 2 = safety factor. |
| E5 | 24 | IMG-20261021-WA0039.jpg | `τmax = 148.5/2 = 74.25 MPa` | 74.25 MPa | Correct. |
| E6 | 25 | IMG-20261021-WA0041.jpg | `V = πDN/12 = 3.142 × 0.0762 × 150 / 12 = 2.99 m/s` | 2.992755 → 2.99 | Arithmetic correct, **unit/conversion error in original**: D = 0.0762 m and N = 150 rpm give πDN/60 = 0.598 m/s; dividing by 12 is not the m/s conversion. Author's result preserved; flagged as original error M1. |
| E7 | 26 | IMG-20261021-WA0043.jpg | `L = 5.88 × 0.5 × 14.21 = 20.59 N` | 41.7774 N (with 14.21); 41.5128 N (with source's 14.12) | **Confirmed OCR error** in substituted value (`14.21` → `14.12`) corrected. Result 20.59 N is still wrong: original arithmetic error M2, preserved and flagged. |
| E8 | 26 | IMG-20261021-WA0043.jpg | `F = 58.8 × (20.59 + 14.21) = 2046.24 N` | 2046.24 N | Arithmetic correct, but **dimensionally inconsistent** (N × N = N²). Author's methodology/result preserved; flagged as original error M4. |
| E9 | 27 | IMG-20261021-WA0045.jpg | `T = 1.45 × 0.003 × 0.09 = 3.9 × 10⁻⁴ Nm` | 0.0003915 → 3.915×10⁻⁴ ≈ 3.9×10⁻⁴ Nm | Correct; units kg·m/s²·m = N·m. Acceleration 0.003 m/s² is the author's assumption, not an arithmetic error. |
| E10 | 32/33 | IMG-20261021-WA0057.jpg, IMG-20261021-WA0055.jpg | `(4.925 / 6) × 100 = 82.08%` | 82.0833% | Printed arithmetic correct; numerator is truncated from exact 17/20+24/30+29/35+33/40+37/45+40/50 = 4.925794 (→ 82.10%). Flag M5 (author rounding). Table 4.1 values were re-OCR-confirmed. |
| E11 | 33/34 | IMG-20261021-WA0055.jpg, IMG-20261021-WA0059.jpg | `Total Material Cost = 80,700` | 69,900 | **Original arithmetic error** (short by 10,800). All 14 itemised rows re-OCR-confirmed; no missing row exists in either photograph. Author's total preserved; flagged M3. |
| E12 | 34 | IMG-20261021-WA0059.jpg | market comparison `178,844 (for a Vevor Drain Cleaning Machine)` | — | Tight digit-crop OCR consistently reads `178,844` (variant `78,844` was a crop-edge truncation). Number correct; currency symbol unresolved (O10). |

## 2. Additional OCR / notation discrepancies in calculation text

| # | Doc page | Photo | Extracted text | Source evidence | Classification | Action |
|---:|---|---|---|---|---|---|
| O1 | 25 | WA0041.jpg | `m= 3.142` | Glyph OCR varies (`m`, `w`, `t`, `n`), but it defines the constant in `πDN/12`; value 3.142 is unambiguously π. | Confirmed OCR error | Corrected to `π = 3.142`. |
| O2 | 25 | WA0041.jpg | `S = Velocity of the Chain Conveyor [ms~*].` | Token crops read superscript `-1`. | Confirmed OCR error | Corrected to `[ms⁻¹]`. |
| O3 | 26 | WA0043.jpg | `G= Load per square meter = 5.88m-*` | Token crops read superscript `-2`; label says "per square meter". | Confirmed OCR error | Corrected to `5.88 m⁻²`. |
| O4 | 26 | WA0043.jpg | `[_= Maximum Load on the Chain [N}.` | Source token reads `L=` with `[N].`. | Confirmed OCR error | Corrected to `L = Maximum Load on the Chain [N].` |
| O5 | 26 | WA0043.jpg | `F= ... = 58.8N [= Maximum Load ... =20.59N` | Source token reads `L=`. | Confirmed OCR error | Corrected to `58.8N; L = ...`. |
| O6 | 33 | WA0055.jpg | stray DOCX paragraph `1 1200 1200` after Table 4.2 | Source has one `¾ Flat Bar 1 1200 1200` row only; no separate line. | Reconstruction duplicate | Paragraph removed. |
| O7 | 24 | WA0039.jpg | `(4.3)` and `(4.4)` both label the same σmax formula | Source has three numbered equations: (4.3) ≈ `16T/(πd³)`, (4.4) = `[M+√(M²+T²)]` form, (4.5) = √(M²+T²) form without `M+`. | Confirmed numbering/content discrepancy, but exact formulas not confident | **Not changed**; human review required. |
| O8 | 23 | WA0037.jpg | battery charge/discharge expressions absent/garbled in DOCX | 2x/3x crops give conflicting `10A/16A/19A`, `0.5hrs/0.76hrs`, `30mins`, etc. | Uncertain printing/OCR | **Not changed**; unresolved. |
| O9 | 32 | WA0057.jpg | `channel of H09.omum X s:o 2mm` | First dimension reads `609.6mm`; second token varies `392mm / 192mm / 992mm / 99.2mm`. | Uncertain printing/OCR | **Not changed**; unresolved. |
| O10 | 34 | WA0059.jpg | `The total material cost is $80,700 ... cost of & 178,844` | Naira glyph OCR varies (`¥`, `&`, `»`, `§`); abstract reads `NGN80700`. | Probable OCR error, glyph not confidently readable | **Not changed**; unresolved. |

## 3. Verification-report flagged pages (14 photos, excluding WA0037)

| Doc page | Photo | OCR finding | Assessment |
|---:|---|---|---|
| 8 | WA0074.jpg | Fragmentary narrative on waste history/disposal | Garbled in source OCR; no confident correction possible. Unresolved. |
| 9 | WA0082.jpg | Fragmentary landfill/incineration narrative | Garbled in source OCR; no confident correction possible. Unresolved. |
| 15 | WA0056.jpg | Almost no readable text ("Summary of Literature") | Unresolved. |
| 28 / 29 / 30 / 31 / 41 / 44 / 45 | WA0047, WA0049, WA0051, WA0053, WA0071, WA0077, WA0081 | Diagram/photograph pages; OCR returns zero or caption fragments only | Captions preserved; image content requires human comparison. Unresolved. |
| 40 | WA0073.jpg | Zero OCR; diagram retained | Unresolved. |
| 42 | WA0075.jpg | Zero OCR; diagram retained | Unresolved. |
| 43 | WA0072.jpg | Confirmed printed page 19 source; full-resolution enhancements/OCR recovered no verifiable content | Unresolved; flagged page-19 placeholder inserted with footer 19, no content invented. |

No confident OCR correction could be made on these 14 pages because variant OCR outputs disagree or return nothing; no text was invented.

## 4. Structural / source-coverage items

| # | Item | Assessment |
|---:|---|---|
| S1 | Printed page 19 source identified as WA0072 by user, but photograph is unreadable | No verifiable content recovered. Sequence restored with flagged placeholder footer 19; human replacement photograph required. |
| S2 | Table 1.2 "Electric Motor Specifications" listed in List of Tables but absent from photos | No source table to reconstruct. Unresolved. |
| S3 | Appendix figure captions inferred from nearby OCR labels | Captions preserved as reconstructed; require visual confirmation. Unresolved. |

## 5. Original mathematical errors (flagged, not altered)

1. **M1 — chain velocity units (page 25, WA0041):** `πDN/12` with D = 0.0762 m, N = 150 rpm is not m/s. Correct dimensional result would be `πDN/60 = 0.598 m/s`. Author's `2.99` preserved.
2. **M2 — load on chain (page 26, WA0043):** source prints `5.88 × 0.5 × 14.12 = 20.59 N`; actual product is `41.5128 N`. Author's printed result preserved.
3. **M3 — bill of materials total (pages 33-34, WA0055/WA0059):** itemised sum `69,900`, printed total `80,700` (difference `10,800`). Printed total preserved.
4. **M4 — effective tension (page 26, WA0043):** `F(L+w)` with F, L, w all in newtons yields N², not N. Printed `2046.24 N` preserved.
5. **M5 — efficiency numerator (pages 32-33, WA0057/WA0055):** `4.925` is a truncation of `4.925794`; exact average is `82.10%`, printed `82.08%`. Minor author rounding; printed value preserved.

## 6. Corrections applied to `Reconstructed_Project.docx`

1. Page 26: `14.21` → `14.12` in the load substitution, and the editorial note updated to state the independent result (41.51 N) and flag the original arithmetic error.
2. Page 25: `m= 3.142` → `π = 3.142`.
3. Page 25: `[ms~*]` → `[ms⁻¹]`.
4. Page 26: `5.88m-*` → `5.88 m⁻²`.
5. Page 26: `[_= Maximum Load on the Chain [N}.` → `L = Maximum Load on the Chain [N].`
6. Page 26: `[= Maximum Load ...` → `; L = Maximum Load ...`.
7. Page 33: removed duplicated paragraph `1 1200 1200` after Table 4.2.

Section count is now 59 (flagged page-19 placeholder added between sections 18 and 20), table count remains 4, and all original photographs are unchanged. No formulas, conclusions or printed totals were silently altered.

## 7. Unresolved items requiring human review

- Battery charge/discharge expressions on photo 0037 (page 23).
- Exact text/numbering of shaft equations (4.3)-(4.5) on photo 0039 (page 24).
- Value following "overall efficiency of" on photo 0055 (page 33).
- Second channel dimension on photo 0057 (page 32).
- Currency symbol on photo 0059 (page 34).
- All 14 flagged narrative/diagram pages listed in section 3.
- Clearer replacement photograph for printed page 19 (WA0072); missing Table 1.2.
- Appendix figure captions.
- Overall visual comparison of every DOCX page against its source photograph (this agent cannot view images).

**Conclusion:** The reconstruction is *not fully verified*. The confirmed OCR items above were corrected, the arithmetic was independently recomputed, and original author errors were flagged rather than changed, but the unresolved items require human inspection before the project can be called verified.
