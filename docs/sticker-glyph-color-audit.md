# Official SVG and color audit

The audit covers **84 production fronts across nine sheets** and **16 entries in the two earlier group catalogs**, for 100 grouped entries and 91 distinct glyph names. The separate SVG inventory covers the 131 files in the generic catalog and the 13 original example files. Repeated glyphs remain listed on each sheet where they appear.

**62 of 84 production glyphs match Simple Icons path geometry** at the checked snapshots. The matching test ignored fill, path whitespace, and SVG wrappers. A match supports catalog provenance even when its metadata links to the vendor. A mismatch can reflect a different Simple Icons version and does not establish publisher origin.

Publisher color includes a single signature hue with its original knockout or shading where that is the published logo. Publisher neutral records a supplied black, white, or neutral variant. For replacement candidates, the source is the primary reference for selecting artwork. The audit distinguishes a project SVG download from a press kit or brand guide that still needs an exact variant selected.

| Finding | Production fronts | All grouped entries |
| --- | ---: | ---: |
| Publisher color | 8 | 14 |
| Publisher neutral | 2 | 6 |
| Publisher replacement identified | 36 | 37 |
| Publisher SVG comparison pending | 31 | 32 |
| Community mark or proxy | 5 | 9 |
| Publisher vector unavailable in this audit | 2 | 2 |

[Download grouped glyph findings CSV](sticker-glyph-color-audit.csv) · [Download the repository SVG inventory CSV](repository-svg-inventory.csv) · [Production sheets](sticker-production-sheets.md)

The generic catalog inventory found 114 exact Simple Icons path matches. The other 17 files carry their current color values and recorded provenance for further checks. The generic and historical inventory uses the [catalog snapshot](https://github.com/thisis-romar/tech-stack-stickers/tree/e7d06264c208fca5059ec1a36346cc68cc5bd4b5). Entries in that inventory can differ from newer production art, including Hugging Face.

### Highest-impact production changes

- Replace the flat marks for NumPy, OpenCV, Slack, Firebase, Google Cloud, Pulumi and Airflow with publisher artwork.
- Use sanctioned neutral art for OpenAI’s Blossom, GitHub and Vercel. Select the publisher’s Actions lockup with the appropriate treatment.
- Keep the Makefile, Dockerfile, Batchfile and generic Shell labels tied to the file type. A vendor or shell implementation mark would change what the sticker represents.

## Sticker and group catalog findings

### AI, ML & Data Science

| Glyph | Palette in use | Audit finding | Publisher reference |
| --- | --- | --- | --- |
| OpenAI | `#412991` | **Publisher replacement identified.** Purple Blossom on the sticker. The OpenAI guide shows the sanctioned neutral Blossom and says to avoid adding colors. | [Source](https://openai.com/brand/) |
| Hugging Face | `#32343D`, `#FF323D`, `#FF9D00`, `#FFAD03`, `#FFD21E`, `white` | **Publisher color.** Publisher asset verified by SHA-256. Yellow, orange, charcoal, red and white match the downloaded SVG. | [Source](https://huggingface.co/datasets/huggingface/brand-assets/blob/main/hf-logo.svg) |
| LangChain | `#1C3C3C` | **Publisher replacement identified.** Compare with the current LangChain open-source framework lockup in the publisher kit. The guide supplies light and dark artwork and distinguishes the community mark. | [Source](https://www.langchain.com/brand-assets) |
| PyTorch | `#EE4C2C` | **Publisher replacement identified.** Current orange catalog mark. Use the PyTorch Foundation symbol variant from the brand kit. Matched Simple Icons geometry. | [Source](https://pytorch.org/brand-guidelines/) |
| TensorFlow | `#FF6F00` | **Publisher replacement identified.** Current flat orange silhouette loses the official brand artwork's multiple orange tones. Select the publisher icon. Matched Simple Icons geometry. | [Source](https://tensorflow.google.cn/extras/tensorflow_brand_guidelines.pdf) |
| scikit-learn | `#F7931E` | **Publisher replacement identified.** Current orange catalog mark. Use the repository's blue and orange art. Matched Simple Icons geometry. | [Source](https://github.com/scikit-learn/scikit-learn/blob/c5ef2e985c13119001aa697e446ebb3dbcb326e5/doc/logos/scikit-learn-logo.svg) |
| pandas | `#150458` | **Publisher replacement identified.** Current dark purple bars flatten the official colored accents. Use the artwork linked by the project. Matched Simple Icons geometry. | [Source](https://pandas.pydata.org/about/citing.html) |
| NumPy | `#013243` | **Publisher replacement identified.** Current dark teal cube. The press kit links the project’s blue and teal artwork. Matched Simple Icons geometry. | [Source](https://numpy.org/press-kit/) |
| Jupyter | `#F37626` | **Publisher replacement identified.** Current orange-only ring and moons. Choose the approved standalone logomark from the project repository with contrasting moons. Matched Simple Icons geometry. | [Source](https://github.com/jupyter/design) |
| OpenCV | `#5C3EE8` | **Publisher replacement identified.** Current purple glyph. The publisher supplies a standalone mark with red, green and blue loops. Matched Simple Icons geometry. | [Source](https://opencv.org/media-kit/) |
| Weights & Biases | `#FFBE00` | **Publisher SVG comparison pending.** Current gold dot artwork. Compare its geometry and fill with the publisher's dot mark and retain the custom white join on any replacement. Matched Simple Icons geometry. | [Source](https://wandb.ai/site/brand-identity/) |
| Anaconda | `#44A833` | **Publisher SVG comparison pending.** Current green ring. A direct publisher vector was not confirmed during this pass. Matched Simple Icons geometry. | [Source](https://www.anaconda.com) |

### Build, Test & Release

| Glyph | Palette in use | Audit finding | Publisher reference |
| --- | --- | --- | --- |
| Vite | `#646CFF` | **Publisher replacement identified.** Current flat periwinkle catalog mark. Pull the SVG referenced by the current Vite site configuration and confirm the variant. | [Source](https://github.com/vitejs/vite/blob/main/docs/.vitepress/config.ts) |
| Webpack | `#8DD6F9` | **Publisher replacement identified.** Current pale blue line art. The webpack kit supplies shaded blue icon artwork. Matched Simple Icons geometry. | [Source](https://webpack.js.org/branding/) |
| Babel | `#F9DC3E` | **Publisher replacement identified.** Current yellow B-only glyph. The publisher repository supplies Babel artwork including a black wordmark. Confirm the exact lockup before cutting. Matched Simple Icons geometry. | [Source](https://github.com/babel/website/tree/main/website/static/img) |
| ESLint | `#4B32C3` | **Publisher replacement identified.** Current purple hexagons. Compare against the project's official purple variant, which carries the publisher's own geometric and color treatments. Matched Simple Icons geometry. | [Source](https://eslint.org/branding/) |
| Prettier | `#F7B93E` | **Publisher replacement identified.** Current amber-only monogram. The project maintains the original multicolor icon. Matched Simple Icons geometry. | [Source](https://github.com/prettier/prettier-logo) |
| Jest | `#C21325` | **Publisher SVG comparison pending.** Current burgundy line mark. Use the project-hosted artwork as the geometry reference. An exact SVG match was not confirmed. Matched Simple Icons geometry. | [Source](https://jestjs.io/) |
| Vitest | `#6E9F18` | **Publisher replacement identified.** Current green silhouette uses the older lightning/check design. Confirm the current repository artwork and its color layers before remaking the cut. | [Source](https://github.com/vitest-dev/vitest) |
| pytest | `#009fe3`, `#696969`, `#c7d302`, `#df2815`, `#f07e16` | **Publisher color.** Publisher's multicolor logomark. The pinned source bytes match the catalog SVG on the Tools sheet. | [Source](https://github.com/pytest-dev/design/blob/7d3f9708bf9ad727d67bcf303d70587f009a1e58/pytest_logo/pytest_logo_notext.svg) |
| Playwright | `#1D8D22`, `#2D4552`, `#2EAD33`, `#C04B41`, `#D65348`, `#E2574C` | **Publisher color.** Publisher's red and green masks. The pinned source bytes match the catalog SVG on the Tools sheet. | [Source](https://github.com/microsoft/playwright.dev/blob/7cda53d919735a9075cf5432442857a6e3400d85/static/img/playwright-logo.svg) |
| Cypress | `#69D3A7` | **Publisher replacement identified.** Current teal circle and lettering. Use the current Cypress press-kit logo variant. Matched Simple Icons geometry. | [Source](https://www.cypress.io/press-kit) |
| Storybook | `#FF4785` | **Publisher SVG comparison pending.** Current pink single-fill glyph. Compare bookmark and letter geometry against the publisher's own color icon. Matched Simple Icons geometry. | [Source](https://github.com/storybookjs/brand) |
| GitHub Actions | Default black | **Publisher replacement identified.** Current Simple Icons workflow mark. The publisher shows an Actions sub-brand lockup in neutral inks. The approved source geometry is the priority. Matched Simple Icons geometry. | [Source](https://brand.github.com/GitHub-BrandGuidelines-2025.pdf#page=6) |
| Makefile | `#e37933` | **Community mark or proxy.** The orange M is a Seti UI file icon. It represents the Makefile type rather than a verified publisher SVG for that type. | [Source](https://www.gnu.org/software/make/) |
| Apache Maven | `#C71A36` | **Publisher replacement identified.** Current red legacy feathers. Apache Maven hosts a newer oak-leaf SVG. Matched Simple Icons geometry. | [Source](https://maven.apache.org/images/logos/MavenLogoLeaf.svg) |
| Gradle | `#02303A` | **Publisher SVG comparison pending.** Current dark elephant. Verify a Gradle Build Tool mark before any swap because the company also brands Develocity separately. Matched Simple Icons geometry. | [Source](https://gradle.com/brand) |

### Data & Storage

| Glyph | Palette in use | Audit finding | Publisher reference |
| --- | --- | --- | --- |
| SQLite | `#003B57` | **Publisher vector unavailable in this audit.** The referenced publisher artwork is an EPS. Current plain blue derivative loses feather and tonal detail. A faithful SVG conversion needs provenance. Matched Simple Icons geometry. | [Source](https://github.com/sqlite/sqlite/blob/43e862723ec680542ca6f608f9963c0993dd7324/art/sqlite370.eps) |
| PostgreSQL | `#4169E1` | **Publisher replacement identified.** The official project wiki provides a three-color elephant and approved single-color variants. Current blue line silhouette needs publisher artwork. Matched Simple Icons geometry. | [Source](https://wiki.postgresql.org/wiki/Logo) |
| MySQL | `#4479A1` | **Publisher SVG comparison pending.** Current blue dolphin and wordmark. Select the publisher logo that applies to this use. Exact vector equivalence was not verified. Matched Simple Icons geometry. | [Source](https://www.mysql.com/about/legal/logos.html) |
| Redis | `#FF4438` | **Publisher SVG comparison pending.** Current red R silhouette. Compare against the current Redis media kit rather than assuming an older stacked-cube mark is current. Matched Simple Icons geometry. | [Source](https://redis.io/company/news/) |
| MongoDB | `#47A248` | **Publisher SVG comparison pending.** Current green leaf. The publisher kit is the reference for its leaf geometry and approved color variants. Matched Simple Icons geometry. | [Source](https://www.mongodb.com/company/newsroom/brand-resources) |
| Neo4j | `#4581C3` | **Publisher SVG comparison pending.** Current blue mark. Check the publisher's current artwork and select a matching standalone mark. Matched Simple Icons geometry. | [Source](https://neo4j.com/brand/#logo) |
| Elasticsearch | `#005571` | **Publisher replacement identified.** The current dark silhouette flattens color. Select the Elasticsearch product icon from the Elastic brand resources. Matched Simple Icons geometry. | [Source](https://www.elastic.co/brand) |
| Supabase | `#3FCF8E` | **Publisher replacement identified.** Current single mint fill. Use the Supabase publisher's green logomark where the sanctioned variant calls for multiple tones. Matched Simple Icons geometry. | [Source](https://supabase.com/brand) |

### Developer & Collaboration Platforms

| Glyph | Palette in use | Audit finding | Publisher reference |
| --- | --- | --- | --- |
| Git | `#f03c2e` | **Publisher color.** Publisher orange-red diamond variant. This is the intended brand palette with white knockout. | [Source](https://git-scm.com/images/logos/downloads/Git-Icon-1788C.svg) |
| GitHub | `#181717` | **Publisher replacement identified.** Current black catalog Invertocat. Use the official neutral asset if replacing. The issue is vector provenance, and its brand palette is neutral. Matched Simple Icons geometry. | [Source](https://brand.github.com/foundations/logo) |
| GitLab | `#FC6D26` | **Publisher replacement identified.** Current flat orange Tanuki. Select the official multitone Tanuki from the press kit. Matched Simple Icons geometry. | [Source](https://about.gitlab.com/press/press-kit/) |
| Bitbucket | `#0052CC` | **Publisher SVG comparison pending.** Current blue symbol. Compare against the current Atlassian Bitbucket product asset and palette. Matched Simple Icons geometry. | [Source](https://atlassian.design/resources/logo-library/) |
| Visual Studio Code | `#0065A9`, `#007ACC`, `#1F9CF0`, `white` | **Publisher color.** Publisher icon-pack vector with layered blue artwork. | [Source](https://code.visualstudio.com/assets/branding/visual-studio-code-icons.zip) |
| Jira | `#0052CC` | **Publisher SVG comparison pending.** Current blue symbol. Compare against the current Atlassian Jira product asset and palette. Matched Simple Icons geometry. | [Source](https://atlassian.design/resources/logo-library/) |
| Notion | `#000000` | **Publisher SVG comparison pending.** The black-and-white cube is intentional. Validate the publisher SVG geometry for a strict source pass. Matched Simple Icons geometry. | [Source](https://app.notion.com/logos-dc104b90f53540a1b952c564a592ff39) |
| Slack | `#4A154B` | **Publisher replacement identified.** Current plum-only mark. The official media kit supplies the full-color Slack icon. | [Source](https://slack.com/media-kit) |
| Discord | `#5865F2` | **Publisher SVG comparison pending.** Current Blurple glyph. Compare with the exact publisher Clyde SVG. The Blurple variant is intentionally single-hue. Matched Simple Icons geometry. | [Source](https://discord.com/branding) |

### Infrastructure & Hosting

| Glyph | Palette in use | Audit finding | Publisher reference |
| --- | --- | --- | --- |
| Docker | `#2496ED` | **Publisher SVG comparison pending.** Current blue whale. Use Docker's official blue whale for publisher provenance. A single brand hue is expected for this asset. | [Source](https://www.docker.com/company/newsroom/media-resources/) |
| Kubernetes | `#326CE5` | **Publisher replacement identified.** Publisher SVG exists with a blue field and white wheel. Pull that SVG rather than relying on a catalog path. Matched Simple Icons geometry. | [Source](https://github.com/kubernetes/kubernetes/blob/cac53883f4714452f3084a22e4be20d042a9df33/logo/logo.svg) |
| Helm | `#0F1689` | **Publisher SVG comparison pending.** Current navy artwork. Use the Helm project styleguide for the exact color SVG variant. Matched Simple Icons geometry. | [Source](https://helm.sh/community/art/) |
| Terraform | `#844FBA` | **Publisher SVG comparison pending.** Current flat purple derivative. Compare the current Terraform product mark, independent of the HashiCorp corporate mark. Matched Simple Icons geometry. | [Source](https://www.hashicorp.com/brand) |
| Pulumi | `#8A3391` | **Publisher replacement identified.** Pulumi explicitly supplies full-color SVG marks. Current purple-only path drops their palette. Matched Simple Icons geometry. | [Source](https://brand.pulumi.com/identity/logo/) |
| Ansible | `#EE0000` | **Publisher SVG comparison pending.** Current red catalog roundel. Verify the intended Ansible mark and its approved variant against publisher material. Matched Simple Icons geometry. | [Source](https://www.ansible.com/logos) |
| Cloudflare | `#F38020` | **Publisher replacement identified.** Current flat orange cloud. Select the actual publisher Cloudflare orange icon and check its color layers. Matched Simple Icons geometry. | [Source](https://www.cloudflare.com/logo/) |
| Vercel | `#000000` | **Publisher replacement identified.** Publisher has a direct black SVG symbol. The correct symbol is intentionally monochrome. Matched Simple Icons geometry. | [Source](https://vercel.com/geist/brands/assets/vercel-symbol-black.svg) |
| Netlify | `#00C7B7` | **Publisher SVG comparison pending.** Current teal starburst. Compare to the current approved standalone Netlify mark before sourcing. | [Source](https://spark-ui-docs.netlify.com/foundations/logos/) |
| Google Cloud | `#4285F4` | **Publisher replacement identified.** The front uses a single blue fill. Use the publisher's full-color Google Cloud mark. Confirm symbol-only artwork rather than cropping the wordmark. Matched Simple Icons geometry. | [Source](https://cloud.google.com) |
| DigitalOcean | `#0080FF` | **Publisher SVG comparison pending.** Current blue mark. Compare the SVG against the exact publisher asset. The current brand-blue mark can legitimately be single-hue. Matched Simple Icons geometry. | [Source](https://www.digitalocean.com/press/brand) |
| Heroku | `#430098` | **Publisher SVG comparison pending.** Current purple monogram. Compare with the sanctioned standalone SVG and preserve its approved purple variant. | [Source](https://devcenter.heroku.com/articles/heroku-brand-guidelines#logos) |
| Firebase | `#DD2C00` | **Publisher replacement identified.** Current red single-color flame. The Firebase guide supplies and prefers the current multicolor flame. Matched Simple Icons geometry. | [Source](https://firebase.google.com/brand-guidelines) |

### Observability & Reliability

| Glyph | Palette in use | Audit finding | Publisher reference |
| --- | --- | --- | --- |
| Grafana | `#F46800` | **Publisher replacement identified.** Current single orange swirl. Use the Grafana project mark with its publisher-supplied treatment. Matched Simple Icons geometry. | [Source](https://grafana.com/trademark-policy/trademark-list/) |
| Prometheus | `#E6522C` | **Publisher SVG comparison pending.** Current orange roundel. Confirm the exact project vector and white knockout against upstream. Matched Simple Icons geometry. | [Source](https://prometheus.io/) |
| Sentry | `#362D59` | **Publisher replacement identified.** Current dark purple catalog glyph. Publisher offers downloadable dark and light SVG glyphs. Use its original tones. Matched Simple Icons geometry. | [Source](https://sentry.io/branding/) |
| Datadog | `#632CA6` | **Publisher SVG comparison pending.** Current purple dog mark. Compare to Datadog's publisher-approved art and color variant. Matched Simple Icons geometry. | [Source](https://design.datadoghq.com/brand-design/projects/partner-marketing/) |
| New Relic | `#1CE783` | **Publisher SVG comparison pending.** Current bright green mark. Compare to the current New Relic media asset and its sanctioned colors. Matched Simple Icons geometry. | [Source](https://newrelic.com/about/media-assets) |

### Orchestration & Messaging

| Glyph | Palette in use | Audit finding | Publisher reference |
| --- | --- | --- | --- |
| Prefect | `#06000E` | **Publisher neutral.** Publisher SVG used by the sheet has a near-black mark. No separate full-color variant was verified. | [Source](https://www.prefect.io/brand/prefect-logo-2026.svg) |
| Apache Airflow | `#017CEE` | **Publisher replacement identified.** Current blue wireframe pinwheel. Apache Airflow publishes a full-color standalone SVG in its media kit. Matched Simple Icons geometry. | [Source](https://airflow.apache.org/community/resources/) |
| Apache Kafka | `#231F20` | **Publisher SVG comparison pending.** Current neutral catalog mark. Use the appropriate Kafka SVG from ASF resources. No separate full-color mark was verified. Matched Simple Icons geometry. | [Source](https://apache.org/logos/res/kafka/) |
| RabbitMQ | `#FF6600` | **Publisher SVG comparison pending.** Current orange mark. Verify exact publisher geometry and palette. Orange-only artwork may be the intended mark. Matched Simple Icons geometry. | [Source](https://www.rabbitmq.com/trademark-guidelines) |
| Airbyte | `#615EFF` | **Publisher SVG comparison pending.** Current purple mark. Check the publisher's current brand SVG and its approved color treatment. Matched Simple Icons geometry. | [Source](https://airbyte.com/brand) |

### Protocols, Standards & File Formats

| Glyph | Palette in use | Audit finding | Publisher reference |
| --- | --- | --- | --- |
| Model Context Protocol | `black`, `white` | **Publisher neutral.** Exact pinned upstream SVG. Its light/dark styling is neutral. | [Source](https://github.com/modelcontextprotocol/docs/blob/573dc60c2e7aab2605b29d0bf27194aa7b02e4fb/favicon.svg) |
| HTML5 | `#E34F26`, `#EBEBEB`, `#EF652A`, `#FFF` | **Publisher color.** W3C orange HTML5 shield with white details. The production art uses the publisher palette. | [Source](https://www.w3.org/html/logo/downloads/HTML5_Logo.svg) |
| CSS | `#639`, `#fff` | **Publisher color.** Project-published community CSS mark in Rebecca Purple and white. This is the CSS-Next project mark. | [Source](https://github.com/CSS-Next/logo.css) |
| Dockerfile | `#519ABA` | **Community mark or proxy.** Current Seti UI whale is a file icon. The Docker brand whale denotes the vendor, while the Dockerfile type has no verified standalone publisher mark in this audit. | [Source](https://www.docker.com/company/newsroom/media-resources/) |
| Makefile | `#e37933` | **Community mark or proxy.** The orange M is a Seti UI file icon. It represents the Makefile type rather than a verified publisher SVG for that type. | [Source](https://www.gnu.org/software/make/) |
| Batchfile | `#00adef` | **Community mark or proxy.** Current Seti Windows-like mark is a file icon. A publisher SVG for the batch file type was not verified. | [Source](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands) |
| Bicep | `#0078D4`, `#156AB3`, `#185A97`, `#1D4A79`, `#45CAF2`, `#FFFFFF` | **Publisher color.** Microsoft's blue release artwork with shaded facets, white elements and original gradients. The sticker copy was prepared from the publisher art. | [Source](https://github.com/Azure/bicep/blob/3f4e02f265cf2d02dd4984413c8fa2a47ec9172e/docs/images/BicepLogoImage.svg) |
| WebAssembly | `#654FF0` | **Publisher SVG comparison pending.** Current flat purple mark. Compare present vector against the community group's published symbol on the project site. Matched Simple Icons geometry. | [Source](https://webassembly.org/) |

### Runtimes & Platforms

| Glyph | Palette in use | Audit finding | Publisher reference |
| --- | --- | --- | --- |
| Node.js | `#5FA04E` | **Publisher replacement identified.** Node.js supplies its own green JS icon SVG. Use the official standalone file in place of the catalog geometry. Matched Simple Icons geometry. | [Source](https://nodejs.org/static/logos/jsIconGreen.svg) |
| .NET | `#512BD4` | **Publisher replacement identified.** Current purple text-only path. The .NET brand repository supplies the approved logo asset. Matched Simple Icons geometry. | [Source](https://github.com/dotnet/brand/blob/main/logo/dotnet-logo.svg) |
| OpenJDK | `#000000` | **Publisher replacement identified.** Current black catalog mascot. Publisher guidance identifies Duke as the OpenJDK/Java mascot. Locate the actual colored Duke vector and keep the project and product identities distinct. Matched Simple Icons geometry. | [Source](https://www.oracle.com/a/ocom/docs/java-licensing-logo-guidelines-1908204.pdf) |
| WebAssembly | `#654FF0` | **Publisher SVG comparison pending.** Current flat purple mark. Compare present vector against the community group's published symbol on the project site. Matched Simple Icons geometry. | [Source](https://webassembly.org/) |
| Linux | `#FCC624` | **Publisher vector unavailable in this audit.** Current yellow outline is a Tux interpretation. Larry Ewing's published mascot is raster artwork. A first-party full-color SVG was not verified. Matched Simple Icons geometry. | [Source](https://kernel.googlesource.com/pub/scm/linux/kernel/git/robh/linux/+/refs/heads/ethos-v5/Documentation/images/COPYING-logo) |
| Ubuntu | `#E95420` | **Publisher SVG comparison pending.** Current orange mark. Confirm the publisher Circle of Friends artwork and the correct standalone lockup. Matched Simple Icons geometry. | [Source](https://design.ubuntu.com/brand) |
| Android | `#3DDC84` | **Publisher SVG comparison pending.** Current green Android head. Verify the exact vendor glyph and sanctioned green variant before replacing. Matched Simple Icons geometry. | [Source](https://partnermarketinghub.withgoogle.com/brands/android/visual-identity/visual-identity/logo-lock-ups) |
| iOS | `#000000` | **Community mark or proxy.** Current wordmark traces to Wikipedia. A standalone Apple-issued full-color iOS SVG was not verified. Matched Simple Icons geometry. | [Source](https://developer.apple.com/design/resources/) |
| Apple | `#000000` | **Publisher SVG comparison pending.** Current black corporate symbol is from the catalog. No current authorized full-color standalone replacement was verified. Matched Simple Icons geometry. | [Source](https://developer.apple.com/licensing-trademarks/) |

### Authored Languages

| Glyph | Palette in use | Audit finding | Publisher reference |
| --- | --- | --- | --- |
| Python | `#306998`, `#5a9fd4`, `#7f7f7f`, `#b8b8b8`, `#ffd43b`, `#ffe873` | **Publisher color.** Python Software Foundation logo artwork with blue and yellow gradients. Catalog sheet uses the separate example SVG. | [Source](https://www.python.org/community/logos/) |
| JavaScript | `#f7df1e` | **Community mark or proxy.** Yellow JS tile is the designer's community mark. The language specification site is TC39. | [Source](https://github.com/voodootikigod/logo.js/blob/1544bdeed6d618a6cfe4f0650d04ab8d9cfa76d9/js.svg) |
| TypeScript | `#3178c6`, `#fff` | **Publisher color.** Microsoft's blue and white community logo variant on the Authored Languages catalog. | [Source](https://www.typescriptlang.org/branding/) |
| PowerShell | `#2C5591`, `#3E6DBF`, `#5391FE`, `#FFFFFF` | **Publisher color.** Blue gradient and white terminal artwork sourced from Microsoft's project. | [Source](https://github.com/PowerShell/PowerShell/tree/master/assets) |
| HTML5 | `#E34F26`, `#EBEBEB`, `#EF652A`, `#FFF` | **Publisher color.** W3C orange HTML5 shield with white details. The production art uses the publisher palette. | [Source](https://www.w3.org/html/logo/downloads/HTML5_Logo.svg) |
| Shell | `#8dc149`, `#9bba4c` | **Community mark or proxy.** Current Seti shell-language icon is a file-language proxy. Generic GitHub Shell covers multiple implementations and is not a dedicated Bash logo. | [Source](https://www.gnu.org/software/bash/) |
| Makefile | `#e37933` | **Community mark or proxy.** The orange M is a Seti UI file icon. It represents the Makefile type rather than a verified publisher SVG for that type. | [Source](https://www.gnu.org/software/make/) |
| Dockerfile | `#519ABA` | **Community mark or proxy.** Current Seti UI whale is a file icon. The Docker brand whale denotes the vendor, while the Dockerfile type has no verified standalone publisher mark in this audit. | [Source](https://www.docker.com/company/newsroom/media-resources/) |

### Tools, Libraries & Frameworks

| Glyph | Palette in use | Audit finding | Publisher reference |
| --- | --- | --- | --- |
| Model Context Protocol | `black`, `white` | **Publisher neutral.** Exact pinned upstream SVG. Its light/dark styling is neutral. | [Source](https://github.com/modelcontextprotocol/docs/blob/573dc60c2e7aab2605b29d0bf27194aa7b02e4fb/favicon.svg) |
| Express | `#000` | **Publisher neutral.** Publisher SVG from the Express project. Local colors can use the publisher's neutral palette rather than inventing a colorway. | [Source](https://expressjs.com/en/resources/community/#glyph) |
| Playwright | `#1D8D22`, `#2D4552`, `#2EAD33`, `#C04B41`, `#D65348`, `#E2574C` | **Publisher color.** Publisher's red and green masks. The pinned source bytes match the catalog SVG on the Tools sheet. | [Source](https://github.com/microsoft/playwright.dev/blob/7cda53d919735a9075cf5432442857a6e3400d85/static/img/playwright-logo.svg) |
| Zod | Default black | **Publisher replacement identified.** Current Simple Icons mark is neutral. Check the color mascot/logo shipped by the Zod site for the exact SVG. Matched Simple Icons geometry. | [Source](https://zod.dev/) |
| pytest | `#009fe3`, `#696969`, `#c7d302`, `#df2815`, `#f07e16` | **Publisher color.** Publisher's multicolor logomark. The pinned source bytes match the catalog SVG on the Tools sheet. | [Source](https://github.com/pytest-dev/design/blob/7d3f9708bf9ad727d67bcf303d70587f009a1e58/pytest_logo/pytest_logo_notext.svg) |
| Three.js | Default black | **Publisher SVG comparison pending.** The current Simple Icons graphic is a catalog asset. No separately verified publisher full-color SVG was found. Matched Simple Icons geometry. | [Source](https://github.com/mrdoob/three.js/issues/13793) |
| Motion | `#0B0B0C`, `#FFFFFF` | **Publisher neutral.** Project source on the Tools catalog is black and white. A separate approved full-color standalone glyph was not verified. | [Source](https://motion.dev/) |
| Prefect | `#06000E` | **Publisher neutral.** Publisher SVG used by the sheet has a near-black mark. No separate full-color variant was verified. | [Source](https://www.prefect.io/brand/prefect-logo-2026.svg) |

## Original example sheet

The separate repository inventory lists all 13 example SVGs. Two glyphs from that sheet fall outside the 11 current group catalogs.

| Glyph | Audit finding | Publisher reference |
| --- | --- | --- |
| C# | The original sticker's illustrated C# badge has no matched publisher SVG in this audit. The language and .NET platform identities are separate. | [Source](https://learn.microsoft.com/en-us/dotnet/csharp/) |
| OpenSCAD | The original sticker depicts the OpenSCAD symbol. Compare the example SVG with original artwork from the OpenSCAD project. Catalog citation alone does not verify the SVG. | [Source](https://github.com/openscad/openscad) |
