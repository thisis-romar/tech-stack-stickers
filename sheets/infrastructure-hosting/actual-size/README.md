# Infrastructure & Hosting at original size

**13 sticker backs on one US Letter pair.** The paired front uses the approved glyph cut contours and their original 2 mm white offset.

| Proof and source | File |
| --- | --- |
| Matched Letter front and back, in that order | [Duplex PDF](sheet-duplex-1-to-1.pdf) |
| Compare both faces | [PNG preview](preview.png) |
| Full-page original vector front | [Front SVG](../sheet.svg) |
| Full-page editable back with the mirrored cut guides | [Back SVG](sheet-back.svg) |
| Full-page front render at 300 DPI | [Front PNG](sheet-front.png) |
| Full-page grayscale back at 600 DPI | [Back PNG](sheet-back.png) |

Stay at **100% actual size** and flip on the long edge for a plain-paper proof. Each clipped charcoal panel follows its exact cut contour with a nominal 1.15 mm white rim. For adhesive sticker stock, the back print is on the release liner.

**11 of 13** backs meet all three digital print-size targets. The targets are a 7 pt name, 5.5 pt usage text, and a 0.85 mm smallest pie mark on its longest side. Use the dimension audit to select the first physical proof.

The front offset check sampled the actual source silhouette against the cut vector with a 0.15 mm numerical tolerance on the 2 mm halo. The mirrored page check verified every glyph cut path, the safe rim, and the rendered grayscale chart. Existing source bridges connect separate parts of certain logos into one sticker.

## Per-sticker audit

| Glyph | Cut W × H (mm) | Name (pt) | Usage (pt) | Pie Ø (mm) | Smallest mark (mm) | Below targets |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Docker | 57.90 × 42.70 | 14.0 | 9.5 | 19.20 | 2.888 | None |
| Kubernetes | 22.00 × 21.45 | 9.0 | 6.1 | 7.60 | 1.143 | None |
| Cloudflare | 29.65 × 15.60 | 8.4 | 5.7 | 7.60 | 1.143 | None |
| Google Cloud | 23.25 × 19.45 | 8.4 | 5.5 (count) | 7.60 | 1.143 | None |
| Helm | 19.55 × 22.00 | 10.0 | 6.6 (count) | 6.80 | 1.023 | None |
| Terraform | 19.85 × 22.00 | 6.4 | 5.5 (count) | 4.40 | 0.662 | name, pie |
| Pulumi | 21.00 × 22.00 | 10.0 | 6.8 | 7.60 | 1.143 | None |
| Ansible | 22.00 × 22.00 | 10.0 | 6.8 | 8.40 | 1.263 | None |
| Vercel | 21.95 × 19.55 | 7.0 | 5.5 (count) | 6.00 | 0.902 | None |
| Netlify | 22.00 × 19.75 | 6.4 | 5.5 (count) | 4.40 | 0.662 | name, pie |
| DigitalOcean | 22.00 × 22.00 | 8.4 | 5.7 | 7.60 | 1.143 | None |
| Heroku | 20.15 × 22.00 | 10.0 | 6.8 | 11.60 | 1.745 | None |
| Firebase | 18.40 × 22.00 | 7.0 | 5.5 (count) | 7.20 | 1.083 | None |

## Group chart key

The pie divides **10 repo–glyph matches** within the group. On the back, a full usage line measures repo presence out of 54. Tight shapes use a shorter count or the name and chart.

| Logo in slice | Repo matches | Pie share |
| --- | ---: | ---: |
| Docker | 7 | 70.00% |
| Kubernetes | 1 | 10.00% |
| Cloudflare | 1 | 10.00% |
| Google Cloud | 1 | 10.00% |

[Original glyph sources](../../../glyphs/infrastructure-hosting/index.json)

