# Build, Test & Release sticker sheet

**[Open the final 1:1 production assets](production/README.md)**

**[Open the 1:1 front-and-back proof and fit audit](actual-size/README.md)**


15 stickers on US Letter. Each logo has a nominal 2 mm white cut border.

| File | Use |
| --- | --- |
| [Letter SVG](sheet.svg) | Editable vector artwork on a 215.9 × 279.4 mm page |
| [Transparent Cricut PNG](sheet-cricut.png) | 300 DPI. Set the import width to **157.82 mm** with the aspect ratio locked |
| [PNG preview](sheet-preview.png) | View the white cut borders against a light gray background |

Transparent PNG footprint **157.82 × 209.13 mm**.

Artwork area follows the November 30, 2026 audit of 41 public repositories under `thisis-romar` and 13 under `EMBLEM-NLP`. The nine group sheets use 298.17 mm² of logo bounding-box area per matching repository, with an 18 mm minimum on the longest side.

10 glyphs had a verified match in public default-branch files. Zero-match glyphs print at the 18 mm minimum.

White backing bridges separated parts on ESLint so each stays one sticker.

| Glyph | thisis-romar | EMBLEM-NLP | Combined | Logo size (mm) |
| --- | ---: | ---: | ---: | ---: |
| GitHub Actions | 18/41 | 6/13 | 24/54 (44.44%) | 84.60 × 84.60 |
| ESLint | 9/41 | 2/13 | 11/54 (20.37%) | 61.10 × 53.70 |
| Playwright | 3/41 | 6/13 | 9/54 (16.67%) | 59.85 × 44.85 |
| pytest | 4/41 | 2/13 | 6/54 (11.11%) | 39.55 × 45.25 |
| Prettier | 4/41 | 1/13 | 5/54 (9.26%) | 35.75 × 41.70 |
| Vitest | 3/41 | 1/13 | 4/54 (7.41%) | 36.15 × 33.00 |
| Jest | 3/41 | 0/13 | 3/54 (5.56%) | 28.50 × 31.35 |
| Vite | 2/41 | 0/13 | 2/54 (3.70%) | 24.40 × 24.45 |
| Makefile | 2/41 | 0/13 | 2/54 (3.70%) | 25.30 × 23.55 |
| Webpack | 1/41 | 0/13 | 1/54 (1.85%) | 16.45 × 18.15 |
| Babel | 0/41 | 0/13 | 0/54 (0.00%) | 14.80 × 18.00 |
| Cypress | 0/41 | 0/13 | 0/54 (0.00%) | 18.00 × 17.95 |
| Storybook | 0/41 | 0/13 | 0/54 (0.00%) | 14.45 × 18.00 |
| Apache Maven | 0/41 | 0/13 | 0/54 (0.00%) | 13.45 × 18.00 |
| Gradle | 0/41 | 0/13 | 0/54 (0.00%) | 18.00 × 13.20 |

[Individual SVGs and source credits](../../glyphs/build-test-release/index.json)

