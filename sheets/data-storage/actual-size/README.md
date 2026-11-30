# Data & Storage at original size

**8 sticker backs on one US Letter pair.** The paired front uses the approved glyph cut contours and their original 2 mm white offset.

| Proof and source | File |
| --- | --- |
| Matched Letter front and back, in that order | [Duplex PDF](sheet-duplex-1-to-1.pdf) |
| Compare both faces | [PNG preview](preview.png) |
| Full-page original vector front | [Front SVG](../sheet.svg) |
| Full-page editable back with the mirrored cut guides | [Back SVG](sheet-back.svg) |
| Full-page front render at 300 DPI | [Front PNG](sheet-front.png) |
| Full-page grayscale back at 600 DPI | [Back PNG](sheet-back.png) |

Stay at **100% actual size** and flip on the long edge for a plain-paper proof. Each clipped charcoal panel follows its exact cut contour with a nominal 1.15 mm white rim. For adhesive sticker stock, the back print is on the release liner.

**4 of 8** backs meet all three digital print-size targets. The targets are a 7 pt name, 5.5 pt usage text, and a 0.85 mm smallest pie mark on its longest side. Use the dimension audit to select the first physical proof.

The front offset check sampled the actual source silhouette against the cut vector with a 0.15 mm numerical tolerance on the 2 mm halo. The mirrored page check verified every glyph cut path, the safe rim, and the rendered grayscale chart. Existing source bridges connect separate parts of certain logos into one sticker.

## Per-sticker audit

| Glyph | Cut W × H (mm) | Name (pt) | Usage (pt) | Pie Ø (mm) | Smallest mark (mm) | Below targets |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| SQLite | 44.00 × 48.65 | 14.0 | 9.5 | 26.80 | 4.796 | None |
| PostgreSQL | 21.35 × 22.00 | 7.7 | 5.5 | 8.00 | 1.432 | None |
| MySQL | 24.95 × 18.25 | 7.0 | 5.5 (count) | 4.40 | 0.787 | pie |
| Redis | 21.95 × 20.60 | 9.0 | 6.1 | 8.00 | 1.432 | None |
| MongoDB | 12.10 × 21.95 | 4.9 | 5.5 (count) | 4.80 | 0.859 | name |
| Neo4j | 22.00 × 20.90 | 5.4 | No line | 4.40 | 0.787 | name, usage, pie |
| Elasticsearch | 19.90 × 22.00 | 7.0 | 5.5 | 5.60 | 1.002 | None |
| Supabase | 21.55 × 22.00 | 5.9 | 5.5 (count) | 5.20 | 0.931 | name |

## Group chart key

The pie divides **8 repo–glyph matches** within the group. On the back, a full usage line measures repo presence out of 54. Tight shapes use a shorter count or the name and chart.

| Logo in slice | Repo matches | Pie share |
| --- | ---: | ---: |
| SQLite | 6 | 75.00% |
| PostgreSQL | 1 | 12.50% |
| MySQL | 1 | 12.50% |

[Original glyph sources](../../../glyphs/data-storage/index.json)

