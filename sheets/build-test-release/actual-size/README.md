# Build, Test & Release at original size

**15 sticker backs on one US Letter pair.** The paired front uses the approved glyph cut contours and their original 2 mm white offset.

| Proof and source | File |
| --- | --- |
| Matched Letter front and back, in that order | [Duplex PDF](sheet-duplex-1-to-1.pdf) |
| Compare both faces | [PNG preview](preview.png) |
| Full-page original vector front | [Front SVG](../sheet.svg) |
| Full-page editable back with the mirrored cut guides | [Back SVG](sheet-back.svg) |
| Full-page front render at 300 DPI | [Front PNG](sheet-front.png) |
| Full-page grayscale back at 600 DPI | [Back PNG](sheet-back.png) |

Stay at **100% actual size** and flip on the long edge for a plain-paper proof. Each clipped charcoal panel follows its exact cut contour with a nominal 1.15 mm white rim. For adhesive sticker stock, the back print is on the release liner.

**1 of 15** backs meet all three digital print-size targets. The targets are a 7 pt name, 5.5 pt usage text, and a 0.85 mm smallest pie mark on its longest side. Use the dimension audit to select the first physical proof.

The front offset check sampled the actual source silhouette against the cut vector with a 0.15 mm numerical tolerance on the 2 mm halo. The mirrored page check verified every glyph cut path, the safe rim, and the rendered grayscale chart. Existing source bridges connect separate parts of certain logos into one sticker.

## Per-sticker audit

| Glyph | Cut W × H (mm) | Name (pt) | Usage (pt) | Pie Ø (mm) | Smallest mark (mm) | Below targets |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| GitHub Actions | 88.60 × 88.60 | 16.0 | 9.5 | 33.20 | 0.639 | pie |
| ESLint | 65.15 × 57.75 | 16.0 | 9.5 | 44.80 | 0.863 | None |
| Playwright | 63.85 × 48.85 | 16.0 | 9.5 | 26.80 | 0.516 | pie |
| pytest | 43.50 × 49.20 | 14.0 | 9.5 | 21.60 | 0.416 | pie |
| Prettier | 39.75 × 45.65 | 14.0 | 9.5 | 21.20 | 0.408 | pie |
| Vitest | 40.15 × 37.00 | 8.4 | 5.5 (count) | 5.20 | 0.100 | pie |
| Jest | 32.45 × 35.35 | 11.0 | 7.5 | 17.20 | 0.331 | pie |
| Vite | 28.35 × 28.45 | 12.0 | 8.2 | 9.20 | 0.177 | pie |
| Makefile | 29.30 × 27.55 | 10.0 | 6.8 | 9.60 | 0.185 | pie |
| Webpack | 20.45 × 22.15 | 8.4 | 5.7 | 8.40 | 0.162 | pie |
| Babel | 18.75 × 22.00 | 7.0 | 5.5 (count) | 7.20 | 0.139 | pie |
| Cypress | 22.00 × 21.95 | 10.0 | 6.8 | 7.60 | 0.146 | pie |
| Storybook | 18.45 × 22.00 | 10.0 | 6.8 | 9.20 | 0.177 | pie |
| Apache Maven | 17.45 × 22.00 | 4.5 | No line | 5.20 | 0.100 | name, usage, pie |
| Gradle | 22.00 × 17.20 | 7.0 | 5.5 (count) | 6.40 | 0.123 | pie |

## Group chart key

The pie divides **67 repo–glyph matches** within the group. On the back, a full usage line measures repo presence out of 54. Tight shapes use a shorter count or the name and chart.

| Logo in slice | Repo matches | Pie share |
| --- | ---: | ---: |
| GitHub Actions | 24 | 35.82% |
| ESLint | 11 | 16.42% |
| Playwright | 9 | 13.43% |
| pytest | 6 | 8.96% |
| Prettier | 5 | 7.46% |
| Vitest | 4 | 5.97% |
| Jest | 3 | 4.48% |
| Vite | 2 | 2.99% |
| Makefile | 2 | 2.99% |
| Webpack | 1 | 1.49% |

[Original glyph sources](../../../glyphs/build-test-release/index.json)

