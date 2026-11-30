# Sticker cut and color audit

All 84 production stickers across nine sheets have one closed cut contour and one connected front silhouette. The front PNG check found one transparent-backed component per sticker, with no joined neighbors.

The neck check rasterized the white-backed silhouettes at 20 samples per millimetre and inset them 1.45 mm. After the revisions, each inset retained one connected region at least 2 mm² in area. This flags weak joins digitally. A physical cut proof is still needed to assess how the backing behaves on the chosen stock.

| Sticker | Revision | Back pie diameter |
| --- | --- | ---: |
| Hugging Face | Official full-color logo replaces the single-fill silhouette. The cut was rebuilt around the painted art with a nominal 2 mm white offset. | 9.2 mm |
| Weights & Biases | Rounded white fill connects the three dot columns through the middle. | 3.5 → 9.2 mm |
| Vitest | Added a rounded join between the lightning bolt and check mark backing. | 5.2 → 14.0 mm |
| Model Context Protocol | Joined adjacent parts of the backing while preserving the glyph outline. | 5.2 → 28.4 mm |

The [Hugging Face publisher SVG](https://huggingface.co/datasets/huggingface/brand-assets/blob/main/hf-logo.svg) uses yellow `#FFD21E`, orange `#FF9D00` and `#FFAD03`, dark charcoal `#32343D`, red `#FF323D`, and a white keyline. The orange outlines are filled vector paths. The pie symbol uses the same silhouette in grayscale.

The three revised sheets have exact long-edge mirrored reverse cuts. Their repo counts and pie shares use the same November 30 scan.

[Production index](sticker-production-sheets.md) · [Per-sticker contour checks (CSV)](sticker-cut-audit.csv)
