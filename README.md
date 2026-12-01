# Tech Stack Stickers

**[Print the QR-backed language stickers](sheets/authored-languages/production/README.md)**

**[Browse repository language QR codes](https://github.com/thisis-romar/tech-stack-stickers/blob/feature/github-language-sticker-sheets/docs/repository-language-qr/README.md)**

## Glyph group branches

Each branch carries its ready-to-use SVGs and a provenance index in `glyphs/<group>/`.
The shared configuration is in [glyph-groups.json](data/glyph-groups.json).
[glyph-sources.json](data/glyph-sources.json) links to publisher artwork and records
the sources for the new bundled SVGs and file-type icons. Other group glyphs reuse
the checked-in SVGs and provenance from [the existing catalog](data/catalog.json).

| Group | SVGs |
| --- | ---: |
| [Authored Languages](https://github.com/thisis-romar/tech-stack-stickers/tree/glyphs/authored-languages/glyphs/authored-languages) | 8 |
| [Tools, Libraries & Frameworks](https://github.com/thisis-romar/tech-stack-stickers/tree/glyphs/tools-libraries-frameworks/glyphs/tools-libraries-frameworks) | 8 |
| [Build, Test & Release](https://github.com/thisis-romar/tech-stack-stickers/tree/glyphs/build-test-release/glyphs/build-test-release) | 15 |
| [Infrastructure & Hosting](https://github.com/thisis-romar/tech-stack-stickers/tree/glyphs/infrastructure-hosting/glyphs/infrastructure-hosting) | 13 |
| [Data & Storage](https://github.com/thisis-romar/tech-stack-stickers/tree/glyphs/data-storage/glyphs/data-storage) | 8 |
| [Runtimes & Platforms](https://github.com/thisis-romar/tech-stack-stickers/tree/glyphs/runtimes-platforms/glyphs/runtimes-platforms) | 9 |
| [AI, ML & Data Science](https://github.com/thisis-romar/tech-stack-stickers/tree/glyphs/ai-ml-data-science/glyphs/ai-ml-data-science) | 12 |
| [Orchestration & Messaging](https://github.com/thisis-romar/tech-stack-stickers/tree/glyphs/orchestration-messaging/glyphs/orchestration-messaging) | 5 |
| [Observability & Reliability](https://github.com/thisis-romar/tech-stack-stickers/tree/glyphs/observability-reliability/glyphs/observability-reliability) | 5 |
| [Protocols, Standards & File Formats](https://github.com/thisis-romar/tech-stack-stickers/tree/glyphs/protocols-standards-file-formats/glyphs/protocols-standards-file-formats) | 8 |
| [Developer & Collaboration Platforms](https://github.com/thisis-romar/tech-stack-stickers/tree/glyphs/developer-collaboration-platforms/glyphs/developer-collaboration-platforms) | 9 |

Run `npm run glyphs` from a glyph group branch to regenerate its SVGs and index from
checked-in sources. From the shared feature branch, pass a group with
`npm run glyphs -- --group build-test-release`. Use `--check` to verify generated
files. This SVG command uses Node only. The existing `npm run generate` command
still builds the main catalog and PNG exports.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 📂 Organization Strategy

**This branch uses: Flat Structure**

All icons in a single directory without categorization

### Directory Structure
```
assets/svg/*.svg
```

### Categories
- All icons in root directory

### Benefits
- Simple browsing - all icons in one place
- No categorization overhead
- Best for small collections or alphabetical browsing

### Ideal Use Case
Quick access when you know exactly which icon you need

---

Pipeline to compile a curated list of tech stack logos and export high-resolution **FULL-COLOR** SVG and PNG sticker assets in three sizes (Small, Medium, Large).

## ✅ Project Status
- **131 tech stack icons** successfully generated
- Simple Icons artwork uses its listed colors. Additional icon sources retain their original SVG colors.
- 3 PNG sizes per icon (Small/Medium/Large)
- Total assets: 131 SVGs + 393 PNGs

## 🗂️ Asset Organization Proposals

This repository includes **4 different categorization schemes** for organizing the tech stack icons, each on a separate branch. The proposal branches organize the original 123 icon set into different category folders.

### Available Proposals

| Branch | Categories | Philosophy |
|--------|-----------|------------|
| **[proposal-1-role-based](../../tree/proposal-1-role-based)** | 9 categories | Organize by technical role (Frontend, Backend, DevOps, etc.) |
| **[proposal-2-layer-based](../../tree/proposal-2-layer-based)** | 7 categories | Organize by application architecture layers (UI, Data, Platform, etc.) |
| **[proposal-3-ecosystem-based](../../tree/proposal-3-ecosystem-based)** | 11 categories | Organize by technology ecosystems (React, Python, JVM, etc.) |
| **[proposal-4-usecase-based](../../tree/proposal-4-usecase-based)** | 8 categories | Organize by developer use cases (Web Dev, Data Science, Cloud, etc.) |

### Switching Between Proposals

```bash
# Switch to a proposal branch
git checkout proposal-1-role-based

# View categories in that proposal
ls assets/svg

# Generate assets for the current proposal
npm run generate

# Verify the organization
pwsh scripts/verify-all-branches.ps1
```

### Category Mappings

Each proposal's category definitions are stored in `data/category-mappings.json`. The generator automatically detects the current branch and organizes assets accordingly.

📊 **See [PROPOSALS_COMPARISON.md](PROPOSALS_COMPARISON.md) for detailed comparison** of all 4 schemes with category breakdowns and recommendations.

## Goals
- Use Simple Icons and bundled, credited SVGs for additional languages and file types.
- Export: SVG originals with injected brand colors and PNGs at three sizes suitable for sticker printing.
- Sizing: ensure 5x Large stickers fit on a 15" laptop lid without overlapping when arranged reasonably.

## Sizing assumptions
- Typical 15" laptop lid printable area: about 330mm x 220mm minus margins.
- Large sticker target max width: 65mm (2.56") so 5 across ~= 325mm total allowing small gaps.
- Medium: 45mm; Small: 32mm. Export at 300 DPI equivalent in pixels.

| Size  | mm   | px (rounded) |
|------ |----- |--------------|
| Small | 32mm | 375 px       |
| Medium| 45mm | 525 px       |
| Large | 65mm | 750 px       |

Note: PNG export sizes are the longest dimension, preserving aspect ratio.

## Color Implementation
The generator keeps the chosen color treatment for each source:
- **Simple Icons SVGs**: `fill="#HEX"` applied from upstream metadata
- **Bundled SVGs**: source paths, fills, and gradients preserved
- **PNG**: Rendered from colorized SVG using Sharp library
- Representative colors recorded in `data/catalog.json`

Sample colors:
- JavaScript: #F7DF1E (bright yellow)
- TypeScript: #3178C6 (blue)
- React: #61DAFB (cyan)
- Python: #3776AB (blue/yellow gradient in original)
- Docker: #2496ED (blue)

## Usage
1. Install Node 18+.
2. Install deps: `npm i`
3. Generate assets: `npm run generate`
4. Output folders:
   - SVG: `assets/svg` (one per slug, colorized)
   - PNG: `assets/png/{small,medium,large}` (3 sizes per icon)
   - Catalog: `data/catalog.json` (metadata with hex colors, sources, licenses)

## Tech Stack Coverage
Includes the following groups:
- **Languages**: JavaScript, TypeScript, Python, Go, Rust, Java (OpenJDK), C, C++, Scala, Kotlin, Swift, Dart, PHP, Ruby, Elixir, Erlang, Crystal, C#, PowerShell, Bicep, Shell, and OpenSCAD
- **Build and script formats**: Dockerfile, Batchfile, Makefile
- **Frameworks**: React, Next.js, Vue, Nuxt, Svelte, Angular, Solid, Qwik, Astro, Django, Flask, FastAPI, Laravel, Symfony, Rails, Phoenix, Spring, Flutter
- **Tools**: Docker, Kubernetes, Terraform, Ansible, Webpack, Vite, Babel, ESLint, Prettier, Jest, Cypress, Storybook
- **Databases**: PostgreSQL, MySQL, MongoDB, Redis, SQLite, Neo4j, Elasticsearch
- **Cloud**: Google Cloud, Firebase, Vercel, Netlify, Cloudflare, Heroku, Supabase, DigitalOcean
- **DevOps**: GitHub, GitLab, Bitbucket, Grafana, Prometheus, Sentry, Datadog, Airflow, Airbyte
- **UI**: Tailwind CSS, Bootstrap, Material Design, Sass, HTML5, CSS

## Legal
- Brand marks are trademarks of their respective owners. Review brand guidelines before commercial printing.
- Simple Icons provides brand marks as SVG; check `data/catalog.json` for each icon's license metadata and source URL.
- Bundled artwork has pinned source and license links in [`data/additional-icons.json`](data/additional-icons.json). See [additional artwork notices](assets/source/THIRD_PARTY_NOTICES.md) for credits and license terms.

## Files Generated
```
assets/
├── svg/              # 131 sticker SVG files
└── png/
    ├── small/        # 131 × 375px PNGs
    ├── medium/       # 131 × 525px PNGs
    └── large/        # 131 × 750px PNGs
data/
└── catalog.json      # Icon metadata (title, hex, source, license)
```

