# Repositories behind the sticker percentages

The nine production sheets use the **November 30, 2026** snapshot of **54 public repos**. The scan covered 41 repos from `thisis-romar` and 13 from `EMBLEM-NLP`, including empty repos and public forks.

- **Repo presence** divides the repos matching a sticker by 54.
- **Pie share** divides those same repos by all repo–glyph matches on that sheet. A repo counts once per sticker and can contribute to several stickers on a sheet.
- **Evidence links** open a representative file at the scanned commit. Matches come from committed files, direct dependencies, imports, workflow jobs, tool configuration, or integrations. Generated and vendored directories, lockfile-only dependencies, and Markdown mentions were excluded.

[Production sheets](sticker-production-sheets.md) · [CSV with repo matches and zero-match stickers](sticker-repository-evidence.csv)

| Production sheet | Stickers | Repo–glyph matches (pie denominator) |
| --- | ---: | ---: |
| [Build, Test & Release](#group-build-test-release) | 15 | 67 |
| [Infrastructure & Hosting](#group-infrastructure-hosting) | 13 | 10 |
| [Data & Storage](#group-data-storage) | 8 | 8 |
| [Runtimes & Platforms](#group-runtimes-platforms) | 9 | 70 |
| [AI, ML & Data Science](#group-ai-ml-data-science) | 12 | 19 |
| [Orchestration & Messaging](#group-orchestration-messaging) | 5 | 1 |
| [Observability & Reliability](#group-observability-reliability) | 5 | 0 |
| [Protocols, Standards & File Formats](#group-protocols-standards-file-formats) | 8 | 46 |
| [Developer & Collaboration Platforms](#group-developer-collaboration-platforms) | 9 | 46 |

<a name="group-build-test-release"></a>

## Build, Test & Release

| # | Sticker | Repo presence | Pie share |
| ---: | --- | ---: | ---: |
| 1 | [GitHub Actions](#evidence-build-test-release-githubactions) | 24/54 (44.4%) | 35.82% |
| 2 | [ESLint](#evidence-build-test-release-eslint) | 11/54 (20.4%) | 16.42% |
| 3 | [Playwright](#evidence-build-test-release-playwright) | 9/54 (16.7%) | 13.43% |
| 4 | [pytest](#evidence-build-test-release-pytest) | 6/54 (11.1%) | 8.96% |
| 5 | [Prettier](#evidence-build-test-release-prettier) | 5/54 (9.3%) | 7.46% |
| 6 | [Vitest](#evidence-build-test-release-vitest) | 4/54 (7.4%) | 5.97% |
| 7 | [Jest](#evidence-build-test-release-jest) | 3/54 (5.6%) | 4.48% |
| 8 | [Vite](#evidence-build-test-release-vite) | 2/54 (3.7%) | 2.99% |
| 9 | [Makefile](#evidence-build-test-release-makefile) | 2/54 (3.7%) | 2.99% |
| 10 | [Webpack](#evidence-build-test-release-webpack) | 1/54 (1.9%) | 1.49% |
| 11 | Babel | 0/54 (0.0%) | 0.00% |
| 12 | Cypress | 0/54 (0.0%) | 0.00% |
| 13 | Storybook | 0/54 (0.0%) | 0.00% |
| 14 | Apache Maven | 0/54 (0.0%) | 0.00% |
| 15 | Gradle | 0/54 (0.0%) | 0.00% |

Stickers with 0/54 had no verified repo matches and contribute no slice.

<a name="evidence-build-test-release-githubactions"></a>

### 1. GitHub Actions · 24 repos

1. [thisis-romar/ai-attribution-tools](https://github.com/thisis-romar/ai-attribution-tools/blob/b277413ac98d2091c44e0d76018645076da75d1f/.github/workflows/publish-powershell-gallery.yml)
2. [thisis-romar/bottle-tracker](https://github.com/thisis-romar/bottle-tracker/blob/ec6eecb54553f502193424f25fe90718a795ec50/.github/workflows/ci.yml)
3. [thisis-romar/computer-use-agent-harness](https://github.com/thisis-romar/computer-use-agent-harness/blob/dfade055bb8a5a065edf6b44807894e98afe1f97/.github/workflows/ci.yml)
4. [thisis-romar/emblem.io-whatsapp-receipts](https://github.com/thisis-romar/emblem.io-whatsapp-receipts/blob/078763b8fe8cce0c26483cccb53a8379a6b447ab/.github/workflows/ai-attribution.yml)
5. [thisis-romar/grandMA2-archive-agent](https://github.com/thisis-romar/grandMA2-archive-agent/blob/c16bc210a84748bbcd780500ae3345a93de4f313/.github/workflows/dryrun.yml)
6. [thisis-romar/grandma2-manual-vault](https://github.com/thisis-romar/grandma2-manual-vault/blob/0b9e78fa0a18edfe819344cf9dd58dfdd51eeb6e/.github/workflows/ci.yml)
7. [thisis-romar/grandMA2-user.manual-agent.brain](https://github.com/thisis-romar/grandMA2-user.manual-agent.brain/blob/c5ee9840337000ae541ec61b697c900ee85126bd/.github/workflows/ci.yml)
8. [thisis-romar/linkedin-learning-vault](https://github.com/thisis-romar/linkedin-learning-vault/blob/6d0dccf82e85f070b49af4ea7d9581122fb222d0/.github/workflows/quartz.yml)
9. [thisis-romar/ma2-forums-miner](https://github.com/thisis-romar/ma2-forums-miner/blob/406e723f0cfc832126ed2f3a82ffd75a3b479873/.github/workflows/ci.yml)
10. [thisis-romar/ma2-onPC-MCP](https://github.com/thisis-romar/ma2-onPC-MCP/blob/105c1dd1a4e771eeb821577ffad1da5d7f2676e1/.github/workflows/test.yml)
11. [thisis-romar/milanote-project-creator](https://github.com/thisis-romar/milanote-project-creator/blob/b2c190ea4cec3eed97dda8455b740b27bed02ae5/.github/workflows/ci.yml)
12. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/.github/workflows/event.yml)
13. [thisis-romar/nomad-toronto-av](https://github.com/thisis-romar/nomad-toronto-av/blob/e4a93295d601ba0ccc8086e51413d06017929e2e/.github/workflows/project-sync.yml)
14. [thisis-romar/opendeck-factory](https://github.com/thisis-romar/opendeck-factory/blob/309e59e96a724e451573832f40a7cbb8821fe3cf/.github/workflows/project-sync.yml)
15. [thisis-romar/servers](https://github.com/thisis-romar/servers/blob/1d47d6bfb710947400095ac15da7413f0b967404/.github/workflows/claude.yml)
16. [thisis-romar/unlazy-skill](https://github.com/thisis-romar/unlazy-skill/blob/16671491f6679ad9378f52604d3bc2415b4120c7/.github/workflows/test.yml)
17. [thisis-romar/vscode-marketplace-evidence-kit](https://github.com/thisis-romar/vscode-marketplace-evidence-kit/blob/24b6389aad48fbcb9c19022ced5c275188ad1b53/.github/workflows/ci.yml)
18. [thisis-romar/youtube-transcript-toolkit](https://github.com/thisis-romar/youtube-transcript-toolkit/blob/716c8726910bb4d3ab8c56e2a7e66055b9f2ccea/.github/workflows/fetch-transcript.yml)
19. [EMBLEM-NLP/chatgpt-conversation-reader](https://github.com/EMBLEM-NLP/chatgpt-conversation-reader/blob/e1462fdd1ab2ae602438c7be49466b263cc24a18/.github/workflows/gcr-ci.yml)
20. [EMBLEM-NLP/emblem.io-watch-stack](https://github.com/EMBLEM-NLP/emblem.io-watch-stack/blob/03603b3507392b223b122d892a8d0f8d77f336ae/.github/workflows/ci.yml)
21. [EMBLEM-NLP/gh-projects-mcp](https://github.com/EMBLEM-NLP/gh-projects-mcp/blob/17424cc5b307673995e977f426fbc992ae458018/.github/workflows/ci.yml)
22. [EMBLEM-NLP/karaoke-claude-narration](https://github.com/EMBLEM-NLP/karaoke-claude-narration/blob/27fb7c8a55377583ce1ded340778776c10c9c953/.github/workflows/narration-runtime-smoke.yml)
23. [EMBLEM-NLP/obc-interactive](https://github.com/EMBLEM-NLP/obc-interactive/blob/83923d8a48847e25b837907c2f44fea0e994c882/.github/workflows/gates.yml)
24. [EMBLEM-NLP/speechkit-voice-tts-offline-pipeline](https://github.com/EMBLEM-NLP/speechkit-voice-tts-offline-pipeline/blob/22fd8b99e4e3e5d787e9cdfe31b680684a98d9b2/.github/workflows/ci.yml)

<a name="evidence-build-test-release-eslint"></a>

### 2. ESLint · 11 repos

1. [thisis-romar/computer-use-agent-harness](https://github.com/thisis-romar/computer-use-agent-harness/blob/dfade055bb8a5a065edf6b44807894e98afe1f97/package.json)
2. [thisis-romar/emblem.io-whatsapp-receipts](https://github.com/thisis-romar/emblem.io-whatsapp-receipts/blob/078763b8fe8cce0c26483cccb53a8379a6b447ab/package.json)
3. [thisis-romar/grandma2-manual-vault](https://github.com/thisis-romar/grandma2-manual-vault/blob/0b9e78fa0a18edfe819344cf9dd58dfdd51eeb6e/package.json)
4. [thisis-romar/grandMA2-user.manual-agent.brain](https://github.com/thisis-romar/grandMA2-user.manual-agent.brain/blob/c5ee9840337000ae541ec61b697c900ee85126bd/package.json)
5. [thisis-romar/mcp-youtube-transcript-pro](https://github.com/thisis-romar/mcp-youtube-transcript-pro/blob/a38c565c9f12f52b100b7a12290d96bd571bcdf7/package.json)
6. [thisis-romar/milanote-project-creator](https://github.com/thisis-romar/milanote-project-creator/blob/b2c190ea4cec3eed97dda8455b740b27bed02ae5/package.json)
7. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/servers/Azure.Mcp.Server/vscode/package.json)
8. [thisis-romar/pixelwerx-video-walls](https://github.com/thisis-romar/pixelwerx-video-walls/blob/d2fe4756d4ea0cf350ad6df4a9664a35186572a0/SalesWebsite/package.json)
9. [thisis-romar/vscode-ai-model-detector](https://github.com/thisis-romar/vscode-ai-model-detector/blob/b854740c6dcffd74033542e6f6c38986b8bc6e90/package.json)
10. [EMBLEM-NLP/claude-conversation-reader-public](https://github.com/EMBLEM-NLP/claude-conversation-reader-public/blob/f66e24e06b15e75060a65b2bf9b646395ddac0d1/package.json)
11. [EMBLEM-NLP/gh-projects-mcp](https://github.com/EMBLEM-NLP/gh-projects-mcp/blob/17424cc5b307673995e977f426fbc992ae458018/package.json)

<a name="evidence-build-test-release-playwright"></a>

### 3. Playwright · 9 repos

1. [thisis-romar/emblem.io-whatsapp-receipts](https://github.com/thisis-romar/emblem.io-whatsapp-receipts/blob/078763b8fe8cce0c26483cccb53a8379a6b447ab/package.json)
2. [thisis-romar/milanote-project-creator](https://github.com/thisis-romar/milanote-project-creator/blob/b2c190ea4cec3eed97dda8455b740b27bed02ae5/package.json)
3. [thisis-romar/opendeck-factory](https://github.com/thisis-romar/opendeck-factory/blob/309e59e96a724e451573832f40a7cbb8821fe3cf/package.json)
4. [EMBLEM-NLP/chatgpt-conversation-reader](https://github.com/EMBLEM-NLP/chatgpt-conversation-reader/blob/e1462fdd1ab2ae602438c7be49466b263cc24a18/emblem-reader-pkg/emblem-reader/package.json)
5. [EMBLEM-NLP/claude-conversation-reader-public](https://github.com/EMBLEM-NLP/claude-conversation-reader-public/blob/f66e24e06b15e75060a65b2bf9b646395ddac0d1/package.json)
6. [EMBLEM-NLP/gh-projects-mcp](https://github.com/EMBLEM-NLP/gh-projects-mcp/blob/17424cc5b307673995e977f426fbc992ae458018/package.json)
7. [EMBLEM-NLP/karaoke-claude-narration](https://github.com/EMBLEM-NLP/karaoke-claude-narration/blob/27fb7c8a55377583ce1ded340778776c10c9c953/plugins/karaoke-narration/interop/check_reader_live.py)
8. [EMBLEM-NLP/speechkit-voice-tts-offline-pipeline](https://github.com/EMBLEM-NLP/speechkit-voice-tts-offline-pipeline/blob/22fd8b99e4e3e5d787e9cdfe31b680684a98d9b2/tests/narration/test_audit_report.py)
9. [EMBLEM-NLP/twireless-site](https://github.com/EMBLEM-NLP/twireless-site/blob/54d1b7fa3babf25cff49c5ca2df3f174b0692c7a/rsi/imagery.py)

<a name="evidence-build-test-release-pytest"></a>

### 4. pytest · 6 repos

1. [thisis-romar/cohere-scholars-2026-research-portfolio](https://github.com/thisis-romar/cohere-scholars-2026-research-portfolio/blob/2b24d7bd1d6a1fd62edad2c87d936c2f4da0eeb4/new_project/pyproject.toml)
2. [thisis-romar/ma2-onPC-MCP](https://github.com/thisis-romar/ma2-onPC-MCP/blob/105c1dd1a4e771eeb821577ffad1da5d7f2676e1/pyproject.toml)
3. [thisis-romar/servers](https://github.com/thisis-romar/servers/blob/1d47d6bfb710947400095ac15da7413f0b967404/src/git/pyproject.toml)
4. [thisis-romar/vscode-marketplace-evidence-kit](https://github.com/thisis-romar/vscode-marketplace-evidence-kit/blob/24b6389aad48fbcb9c19022ced5c275188ad1b53/requirements.txt)
5. [EMBLEM-NLP/emblem.io-watch-stack](https://github.com/EMBLEM-NLP/emblem.io-watch-stack/blob/03603b3507392b223b122d892a8d0f8d77f336ae/tests/test_ingest.py)
6. [EMBLEM-NLP/yt-diagram-extract](https://github.com/EMBLEM-NLP/yt-diagram-extract/blob/7234fdb54f96053147ddb47dc8ad73c98b319e55/requirements.txt)

<a name="evidence-build-test-release-prettier"></a>

### 5. Prettier · 5 repos

1. [thisis-romar/emblem.io-whatsapp-receipts](https://github.com/thisis-romar/emblem.io-whatsapp-receipts/blob/078763b8fe8cce0c26483cccb53a8379a6b447ab/package.json)
2. [thisis-romar/grandma2-manual-vault](https://github.com/thisis-romar/grandma2-manual-vault/blob/0b9e78fa0a18edfe819344cf9dd58dfdd51eeb6e/package.json)
3. [thisis-romar/grandMA2-user.manual-agent.brain](https://github.com/thisis-romar/grandMA2-user.manual-agent.brain/blob/c5ee9840337000ae541ec61b697c900ee85126bd/package.json)
4. [thisis-romar/milanote-project-creator](https://github.com/thisis-romar/milanote-project-creator/blob/b2c190ea4cec3eed97dda8455b740b27bed02ae5/package.json)
5. [EMBLEM-NLP/claude-conversation-reader-public](https://github.com/EMBLEM-NLP/claude-conversation-reader-public/blob/f66e24e06b15e75060a65b2bf9b646395ddac0d1/package.json)

<a name="evidence-build-test-release-vitest"></a>

### 6. Vitest · 4 repos

1. [thisis-romar/bottle-tracker](https://github.com/thisis-romar/bottle-tracker/blob/ec6eecb54553f502193424f25fe90718a795ec50/package.json)
2. [thisis-romar/computer-use-agent-harness](https://github.com/thisis-romar/computer-use-agent-harness/blob/dfade055bb8a5a065edf6b44807894e98afe1f97/package.json)
3. [thisis-romar/milanote-project-creator](https://github.com/thisis-romar/milanote-project-creator/blob/b2c190ea4cec3eed97dda8455b740b27bed02ae5/package.json)
4. [EMBLEM-NLP/claude-conversation-reader-public](https://github.com/EMBLEM-NLP/claude-conversation-reader-public/blob/f66e24e06b15e75060a65b2bf9b646395ddac0d1/package.json)

<a name="evidence-build-test-release-jest"></a>

### 7. Jest · 3 repos

1. [thisis-romar/emblem.io-whatsapp-receipts](https://github.com/thisis-romar/emblem.io-whatsapp-receipts/blob/078763b8fe8cce0c26483cccb53a8379a6b447ab/package.json)
2. [thisis-romar/mcp-youtube-transcript-pro](https://github.com/thisis-romar/mcp-youtube-transcript-pro/blob/a38c565c9f12f52b100b7a12290d96bd571bcdf7/package.json)
3. [thisis-romar/servers](https://github.com/thisis-romar/servers/blob/1d47d6bfb710947400095ac15da7413f0b967404/src/filesystem/package.json)

<a name="evidence-build-test-release-vite"></a>

### 8. Vite · 2 repos

1. [thisis-romar/bottle-tracker](https://github.com/thisis-romar/bottle-tracker/blob/ec6eecb54553f502193424f25fe90718a795ec50/package.json)
2. [thisis-romar/pixelwerx-video-walls](https://github.com/thisis-romar/pixelwerx-video-walls/blob/d2fe4756d4ea0cf350ad6df4a9664a35186572a0/SalesWebsite/package.json)

<a name="evidence-build-test-release-makefile"></a>

### 9. Makefile · 2 repos

1. [thisis-romar/ma2-onPC-MCP](https://github.com/thisis-romar/ma2-onPC-MCP/blob/105c1dd1a4e771eeb821577ffad1da5d7f2676e1/Makefile)
2. [thisis-romar/opendeck-factory](https://github.com/thisis-romar/opendeck-factory/blob/309e59e96a724e451573832f40a7cbb8821fe3cf/Makefile)

<a name="evidence-build-test-release-webpack"></a>

### 10. Webpack · 1 repos

1. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/servers/Azure.Mcp.Server/vscode/package.json)

<a name="group-infrastructure-hosting"></a>

## Infrastructure & Hosting

| # | Sticker | Repo presence | Pie share |
| ---: | --- | ---: | ---: |
| 1 | [Docker](#evidence-infrastructure-hosting-docker) | 7/54 (13.0%) | 70.00% |
| 2 | [Kubernetes](#evidence-infrastructure-hosting-kubernetes) | 1/54 (1.9%) | 10.00% |
| 3 | [Cloudflare](#evidence-infrastructure-hosting-cloudflare) | 1/54 (1.9%) | 10.00% |
| 4 | [Google Cloud](#evidence-infrastructure-hosting-googlecloud) | 1/54 (1.9%) | 10.00% |
| 5 | Helm | 0/54 (0.0%) | 0.00% |
| 6 | Terraform | 0/54 (0.0%) | 0.00% |
| 7 | Pulumi | 0/54 (0.0%) | 0.00% |
| 8 | Ansible | 0/54 (0.0%) | 0.00% |
| 9 | Vercel | 0/54 (0.0%) | 0.00% |
| 10 | Netlify | 0/54 (0.0%) | 0.00% |
| 11 | DigitalOcean | 0/54 (0.0%) | 0.00% |
| 12 | Heroku | 0/54 (0.0%) | 0.00% |
| 13 | Firebase | 0/54 (0.0%) | 0.00% |

Stickers with 0/54 had no verified repo matches and contribute no slice.

<a name="evidence-infrastructure-hosting-docker"></a>

### 1. Docker · 7 repos

1. [thisis-romar/emblem.io-whatsapp-receipts](https://github.com/thisis-romar/emblem.io-whatsapp-receipts/blob/078763b8fe8cce0c26483cccb53a8379a6b447ab/Dockerfile)
2. [thisis-romar/mcp-youtube-transcript-pro](https://github.com/thisis-romar/mcp-youtube-transcript-pro/blob/a38c565c9f12f52b100b7a12290d96bd571bcdf7/Dockerfile)
3. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/.devcontainer/devcontainer.json)
4. [thisis-romar/servers](https://github.com/thisis-romar/servers/blob/1d47d6bfb710947400095ac15da7413f0b967404/src/git/Dockerfile)
5. [EMBLEM-NLP/chatgpt-conversation-reader](https://github.com/EMBLEM-NLP/chatgpt-conversation-reader/blob/e1462fdd1ab2ae602438c7be49466b263cc24a18/.devcontainer/devcontainer.json)
6. [EMBLEM-NLP/gh-projects-mcp](https://github.com/EMBLEM-NLP/gh-projects-mcp/blob/17424cc5b307673995e977f426fbc992ae458018/Dockerfile)
7. [EMBLEM-NLP/obc-interactive](https://github.com/EMBLEM-NLP/obc-interactive/blob/83923d8a48847e25b837907c2f44fea0e994c882/.devcontainer/Dockerfile)

<a name="evidence-infrastructure-hosting-kubernetes"></a>

### 2. Kubernetes · 1 repos

1. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/eng/common/scripts/stress-testing/stress-test-deployment-lib.ps1)

<a name="evidence-infrastructure-hosting-cloudflare"></a>

### 3. Cloudflare · 1 repos

1. [thisis-romar/bottle-tracker](https://github.com/thisis-romar/bottle-tracker/blob/ec6eecb54553f502193424f25fe90718a795ec50/worker/wrangler.toml)

<a name="evidence-infrastructure-hosting-googlecloud"></a>

### 4. Google Cloud · 1 repos

1. [thisis-romar/emblem.io-whatsapp-receipts](https://github.com/thisis-romar/emblem.io-whatsapp-receipts/blob/078763b8fe8cce0c26483cccb53a8379a6b447ab/package.json)

<a name="group-data-storage"></a>

## Data & Storage

| # | Sticker | Repo presence | Pie share |
| ---: | --- | ---: | ---: |
| 1 | [SQLite](#evidence-data-storage-sqlite) | 6/54 (11.1%) | 75.00% |
| 2 | [PostgreSQL](#evidence-data-storage-postgresql) | 1/54 (1.9%) | 12.50% |
| 3 | [MySQL](#evidence-data-storage-mysql) | 1/54 (1.9%) | 12.50% |
| 4 | Redis | 0/54 (0.0%) | 0.00% |
| 5 | MongoDB | 0/54 (0.0%) | 0.00% |
| 6 | Neo4j | 0/54 (0.0%) | 0.00% |
| 7 | Elasticsearch | 0/54 (0.0%) | 0.00% |
| 8 | Supabase | 0/54 (0.0%) | 0.00% |

Stickers with 0/54 had no verified repo matches and contribute no slice.

<a name="evidence-data-storage-sqlite"></a>

### 1. SQLite · 6 repos

1. [thisis-romar/grandMA2-user.manual-agent.brain](https://github.com/thisis-romar/grandMA2-user.manual-agent.brain/blob/c5ee9840337000ae541ec61b697c900ee85126bd/package.json)
2. [thisis-romar/ma2-onPC-MCP](https://github.com/thisis-romar/ma2-onPC-MCP/blob/105c1dd1a4e771eeb821577ffad1da5d7f2676e1/src/skill.py)
3. [thisis-romar/vscode-ai-model-detector](https://github.com/thisis-romar/vscode-ai-model-detector/blob/b854740c6dcffd74033542e6f6c38986b8bc6e90/mcp-server/package.json)
4. [EMBLEM-NLP/chatgpt-conversation-reader](https://github.com/EMBLEM-NLP/chatgpt-conversation-reader/blob/e1462fdd1ab2ae602438c7be49466b263cc24a18/src/db/open.ts)
5. [EMBLEM-NLP/claude-conversation-reader-public](https://github.com/EMBLEM-NLP/claude-conversation-reader-public/blob/f66e24e06b15e75060a65b2bf9b646395ddac0d1/package.json)
6. [EMBLEM-NLP/obc-interactive](https://github.com/EMBLEM-NLP/obc-interactive/blob/83923d8a48847e25b837907c2f44fea0e994c882/harden/gen_readme.py)

<a name="evidence-data-storage-postgresql"></a>

### 2. PostgreSQL · 1 repos

1. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/tools/Azure.Mcp.Tools.Postgres/src/Azure.Mcp.Tools.Postgres.csproj)

<a name="evidence-data-storage-mysql"></a>

### 3. MySQL · 1 repos

1. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/tools/Azure.Mcp.Tools.MySql/src/Azure.Mcp.Tools.MySql.csproj)

<a name="group-runtimes-platforms"></a>

## Runtimes & Platforms

| # | Sticker | Repo presence | Pie share |
| ---: | --- | ---: | ---: |
| 1 | [Node.js](#evidence-runtimes-platforms-nodedotjs) | 25/54 (46.3%) | 35.71% |
| 2 | [Linux](#evidence-runtimes-platforms-linux) | 22/54 (40.7%) | 31.43% |
| 3 | [Ubuntu](#evidence-runtimes-platforms-ubuntu) | 22/54 (40.7%) | 31.43% |
| 4 | [.NET](#evidence-runtimes-platforms-dotnet) | 1/54 (1.9%) | 1.43% |
| 5 | OpenJDK | 0/54 (0.0%) | 0.00% |
| 6 | WebAssembly | 0/54 (0.0%) | 0.00% |
| 7 | Android | 0/54 (0.0%) | 0.00% |
| 8 | iOS | 0/54 (0.0%) | 0.00% |
| 9 | Apple | 0/54 (0.0%) | 0.00% |

Stickers with 0/54 had no verified repo matches and contribute no slice.

<a name="evidence-runtimes-platforms-nodedotjs"></a>

### 1. Node.js · 25 repos

1. [thisis-romar/backliner-lx](https://github.com/thisis-romar/backliner-lx/blob/4472a4b45c8b8e3b01e1892fe74f6983fc0eca71/package.json)
2. [thisis-romar/bottle-tracker](https://github.com/thisis-romar/bottle-tracker/blob/ec6eecb54553f502193424f25fe90718a795ec50/package.json)
3. [thisis-romar/cohere-scholars-2026-research-portfolio](https://github.com/thisis-romar/cohere-scholars-2026-research-portfolio/blob/2b24d7bd1d6a1fd62edad2c87d936c2f4da0eeb4/cohere-events-monitor/package.json)
4. [thisis-romar/computer-use-agent-harness](https://github.com/thisis-romar/computer-use-agent-harness/blob/dfade055bb8a5a065edf6b44807894e98afe1f97/package.json)
5. [thisis-romar/diamond-heart-studios-website-v1](https://github.com/thisis-romar/diamond-heart-studios-website-v1/blob/3b6924bd299b8610216e39c3a0a1370902986427/package.json)
6. [thisis-romar/emblem.io-whatsapp-receipts](https://github.com/thisis-romar/emblem.io-whatsapp-receipts/blob/078763b8fe8cce0c26483cccb53a8379a6b447ab/package.json)
7. [thisis-romar/grandma2-manual-vault](https://github.com/thisis-romar/grandma2-manual-vault/blob/0b9e78fa0a18edfe819344cf9dd58dfdd51eeb6e/package.json)
8. [thisis-romar/grandMA2-user.manual-agent.brain](https://github.com/thisis-romar/grandMA2-user.manual-agent.brain/blob/c5ee9840337000ae541ec61b697c900ee85126bd/package.json)
9. [thisis-romar/linkedin-learning-vault](https://github.com/thisis-romar/linkedin-learning-vault/blob/6d0dccf82e85f070b49af4ea7d9581122fb222d0/.github/workflows/quartz.yml)
10. [thisis-romar/ma2-onPC-MCP](https://github.com/thisis-romar/ma2-onPC-MCP/blob/105c1dd1a4e771eeb821577ffad1da5d7f2676e1/vscode-mcp-provider/package.json)
11. [thisis-romar/ma2-telnet](https://github.com/thisis-romar/ma2-telnet/blob/54060cef104841bce671e5767c0c5c58cac8b84e/ma2-telnet-mcp-server-v3/package.json)
12. [thisis-romar/mcp-youtube-transcript-pro](https://github.com/thisis-romar/mcp-youtube-transcript-pro/blob/a38c565c9f12f52b100b7a12290d96bd571bcdf7/package.json)
13. [thisis-romar/milanote-project-creator](https://github.com/thisis-romar/milanote-project-creator/blob/b2c190ea4cec3eed97dda8455b740b27bed02ae5/package.json)
14. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/eng/common/spelling/package.json)
15. [thisis-romar/nomad-toronto-av](https://github.com/thisis-romar/nomad-toronto-av/blob/e4a93295d601ba0ccc8086e51413d06017929e2e/package.json)
16. [thisis-romar/opendeck-factory](https://github.com/thisis-romar/opendeck-factory/blob/309e59e96a724e451573832f40a7cbb8821fe3cf/package.json)
17. [thisis-romar/pixelwerx-video-walls](https://github.com/thisis-romar/pixelwerx-video-walls/blob/d2fe4756d4ea0cf350ad6df4a9664a35186572a0/SalesWebsite/package.json)
18. [thisis-romar/servers](https://github.com/thisis-romar/servers/blob/1d47d6bfb710947400095ac15da7413f0b967404/package.json)
19. [thisis-romar/tech-stack-stickers](https://github.com/thisis-romar/tech-stack-stickers/blob/554f9b69ad15bfd287889112f294009094eb8342/package.json)
20. [thisis-romar/unlazy-skill](https://github.com/thisis-romar/unlazy-skill/blob/16671491f6679ad9378f52604d3bc2415b4120c7/package.json)
21. [thisis-romar/vscode-ai-model-detector](https://github.com/thisis-romar/vscode-ai-model-detector/blob/b854740c6dcffd74033542e6f6c38986b8bc6e90/package.json)
22. [EMBLEM-NLP/chatgpt-conversation-reader](https://github.com/EMBLEM-NLP/chatgpt-conversation-reader/blob/e1462fdd1ab2ae602438c7be49466b263cc24a18/package.json)
23. [EMBLEM-NLP/claude-conversation-reader-public](https://github.com/EMBLEM-NLP/claude-conversation-reader-public/blob/f66e24e06b15e75060a65b2bf9b646395ddac0d1/package.json)
24. [EMBLEM-NLP/gh-projects-mcp](https://github.com/EMBLEM-NLP/gh-projects-mcp/blob/17424cc5b307673995e977f426fbc992ae458018/package.json)
25. [EMBLEM-NLP/venue-signal-atlas](https://github.com/EMBLEM-NLP/venue-signal-atlas/blob/04faae58c0f023732654fddc5c705fcb1381a611/package.json)

<a name="evidence-runtimes-platforms-linux"></a>

### 2. Linux · 22 repos

1. [thisis-romar/bottle-tracker](https://github.com/thisis-romar/bottle-tracker/blob/ec6eecb54553f502193424f25fe90718a795ec50/.github/workflows/ci.yml)
2. [thisis-romar/computer-use-agent-harness](https://github.com/thisis-romar/computer-use-agent-harness/blob/dfade055bb8a5a065edf6b44807894e98afe1f97/.github/workflows/ci.yml)
3. [thisis-romar/emblem.io-whatsapp-receipts](https://github.com/thisis-romar/emblem.io-whatsapp-receipts/blob/078763b8fe8cce0c26483cccb53a8379a6b447ab/.github/workflows/publish-powershell-gallery.yml)
4. [thisis-romar/grandMA2-archive-agent](https://github.com/thisis-romar/grandMA2-archive-agent/blob/c16bc210a84748bbcd780500ae3345a93de4f313/.github/workflows/dryrun.yml)
5. [thisis-romar/grandma2-manual-vault](https://github.com/thisis-romar/grandma2-manual-vault/blob/0b9e78fa0a18edfe819344cf9dd58dfdd51eeb6e/.github/workflows/ci.yml)
6. [thisis-romar/grandMA2-user.manual-agent.brain](https://github.com/thisis-romar/grandMA2-user.manual-agent.brain/blob/c5ee9840337000ae541ec61b697c900ee85126bd/.github/workflows/ci.yml)
7. [thisis-romar/linkedin-learning-vault](https://github.com/thisis-romar/linkedin-learning-vault/blob/6d0dccf82e85f070b49af4ea7d9581122fb222d0/.github/workflows/quartz.yml)
8. [thisis-romar/ma2-forums-miner](https://github.com/thisis-romar/ma2-forums-miner/blob/406e723f0cfc832126ed2f3a82ffd75a3b479873/.github/workflows/ci.yml)
9. [thisis-romar/ma2-onPC-MCP](https://github.com/thisis-romar/ma2-onPC-MCP/blob/105c1dd1a4e771eeb821577ffad1da5d7f2676e1/.github/workflows/test.yml)
10. [thisis-romar/milanote-project-creator](https://github.com/thisis-romar/milanote-project-creator/blob/b2c190ea4cec3eed97dda8455b740b27bed02ae5/.github/workflows/ci.yml)
11. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/.github/workflows/event.yml)
12. [thisis-romar/nomad-toronto-av](https://github.com/thisis-romar/nomad-toronto-av/blob/e4a93295d601ba0ccc8086e51413d06017929e2e/.github/workflows/project-sync.yml)
13. [thisis-romar/opendeck-factory](https://github.com/thisis-romar/opendeck-factory/blob/309e59e96a724e451573832f40a7cbb8821fe3cf/.github/workflows/project-sync.yml)
14. [thisis-romar/servers](https://github.com/thisis-romar/servers/blob/1d47d6bfb710947400095ac15da7413f0b967404/.github/workflows/claude.yml)
15. [thisis-romar/vscode-marketplace-evidence-kit](https://github.com/thisis-romar/vscode-marketplace-evidence-kit/blob/24b6389aad48fbcb9c19022ced5c275188ad1b53/.github/workflows/ci.yml)
16. [thisis-romar/youtube-transcript-toolkit](https://github.com/thisis-romar/youtube-transcript-toolkit/blob/716c8726910bb4d3ab8c56e2a7e66055b9f2ccea/.github/workflows/fetch-transcript.yml)
17. [EMBLEM-NLP/chatgpt-conversation-reader](https://github.com/EMBLEM-NLP/chatgpt-conversation-reader/blob/e1462fdd1ab2ae602438c7be49466b263cc24a18/.github/workflows/gcr-ci.yml)
18. [EMBLEM-NLP/emblem.io-watch-stack](https://github.com/EMBLEM-NLP/emblem.io-watch-stack/blob/03603b3507392b223b122d892a8d0f8d77f336ae/.github/workflows/ci.yml)
19. [EMBLEM-NLP/gh-projects-mcp](https://github.com/EMBLEM-NLP/gh-projects-mcp/blob/17424cc5b307673995e977f426fbc992ae458018/.github/workflows/ci.yml)
20. [EMBLEM-NLP/karaoke-claude-narration](https://github.com/EMBLEM-NLP/karaoke-claude-narration/blob/27fb7c8a55377583ce1ded340778776c10c9c953/.github/workflows/narration-runtime-smoke.yml)
21. [EMBLEM-NLP/obc-interactive](https://github.com/EMBLEM-NLP/obc-interactive/blob/83923d8a48847e25b837907c2f44fea0e994c882/.github/workflows/gates.yml)
22. [EMBLEM-NLP/speechkit-voice-tts-offline-pipeline](https://github.com/EMBLEM-NLP/speechkit-voice-tts-offline-pipeline/blob/22fd8b99e4e3e5d787e9cdfe31b680684a98d9b2/.github/workflows/ci.yml)

<a name="evidence-runtimes-platforms-ubuntu"></a>

### 3. Ubuntu · 22 repos

1. [thisis-romar/bottle-tracker](https://github.com/thisis-romar/bottle-tracker/blob/ec6eecb54553f502193424f25fe90718a795ec50/.github/workflows/ci.yml)
2. [thisis-romar/computer-use-agent-harness](https://github.com/thisis-romar/computer-use-agent-harness/blob/dfade055bb8a5a065edf6b44807894e98afe1f97/.github/workflows/ci.yml)
3. [thisis-romar/emblem.io-whatsapp-receipts](https://github.com/thisis-romar/emblem.io-whatsapp-receipts/blob/078763b8fe8cce0c26483cccb53a8379a6b447ab/.github/workflows/publish-powershell-gallery.yml)
4. [thisis-romar/grandMA2-archive-agent](https://github.com/thisis-romar/grandMA2-archive-agent/blob/c16bc210a84748bbcd780500ae3345a93de4f313/.github/workflows/dryrun.yml)
5. [thisis-romar/grandma2-manual-vault](https://github.com/thisis-romar/grandma2-manual-vault/blob/0b9e78fa0a18edfe819344cf9dd58dfdd51eeb6e/.github/workflows/ci.yml)
6. [thisis-romar/grandMA2-user.manual-agent.brain](https://github.com/thisis-romar/grandMA2-user.manual-agent.brain/blob/c5ee9840337000ae541ec61b697c900ee85126bd/.github/workflows/ci.yml)
7. [thisis-romar/linkedin-learning-vault](https://github.com/thisis-romar/linkedin-learning-vault/blob/6d0dccf82e85f070b49af4ea7d9581122fb222d0/.github/workflows/quartz.yml)
8. [thisis-romar/ma2-forums-miner](https://github.com/thisis-romar/ma2-forums-miner/blob/406e723f0cfc832126ed2f3a82ffd75a3b479873/.github/workflows/ci.yml)
9. [thisis-romar/ma2-onPC-MCP](https://github.com/thisis-romar/ma2-onPC-MCP/blob/105c1dd1a4e771eeb821577ffad1da5d7f2676e1/.github/workflows/test.yml)
10. [thisis-romar/milanote-project-creator](https://github.com/thisis-romar/milanote-project-creator/blob/b2c190ea4cec3eed97dda8455b740b27bed02ae5/.github/workflows/ci.yml)
11. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/.github/workflows/event.yml)
12. [thisis-romar/nomad-toronto-av](https://github.com/thisis-romar/nomad-toronto-av/blob/e4a93295d601ba0ccc8086e51413d06017929e2e/.github/workflows/project-sync.yml)
13. [thisis-romar/opendeck-factory](https://github.com/thisis-romar/opendeck-factory/blob/309e59e96a724e451573832f40a7cbb8821fe3cf/.github/workflows/project-sync.yml)
14. [thisis-romar/servers](https://github.com/thisis-romar/servers/blob/1d47d6bfb710947400095ac15da7413f0b967404/.github/workflows/claude.yml)
15. [thisis-romar/vscode-marketplace-evidence-kit](https://github.com/thisis-romar/vscode-marketplace-evidence-kit/blob/24b6389aad48fbcb9c19022ced5c275188ad1b53/.github/workflows/ci.yml)
16. [thisis-romar/youtube-transcript-toolkit](https://github.com/thisis-romar/youtube-transcript-toolkit/blob/716c8726910bb4d3ab8c56e2a7e66055b9f2ccea/.github/workflows/fetch-transcript.yml)
17. [EMBLEM-NLP/chatgpt-conversation-reader](https://github.com/EMBLEM-NLP/chatgpt-conversation-reader/blob/e1462fdd1ab2ae602438c7be49466b263cc24a18/.github/workflows/gcr-ci.yml)
18. [EMBLEM-NLP/emblem.io-watch-stack](https://github.com/EMBLEM-NLP/emblem.io-watch-stack/blob/03603b3507392b223b122d892a8d0f8d77f336ae/.github/workflows/ci.yml)
19. [EMBLEM-NLP/gh-projects-mcp](https://github.com/EMBLEM-NLP/gh-projects-mcp/blob/17424cc5b307673995e977f426fbc992ae458018/.github/workflows/ci.yml)
20. [EMBLEM-NLP/karaoke-claude-narration](https://github.com/EMBLEM-NLP/karaoke-claude-narration/blob/27fb7c8a55377583ce1ded340778776c10c9c953/.github/workflows/narration-runtime-smoke.yml)
21. [EMBLEM-NLP/obc-interactive](https://github.com/EMBLEM-NLP/obc-interactive/blob/83923d8a48847e25b837907c2f44fea0e994c882/.github/workflows/gates.yml)
22. [EMBLEM-NLP/speechkit-voice-tts-offline-pipeline](https://github.com/EMBLEM-NLP/speechkit-voice-tts-offline-pipeline/blob/22fd8b99e4e3e5d787e9cdfe31b680684a98d9b2/.github/workflows/ci.yml)

<a name="evidence-runtimes-platforms-dotnet"></a>

### 4. .NET · 1 repos

1. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/Dockerfile)

<a name="group-ai-ml-data-science"></a>

## AI, ML & Data Science

| # | Sticker | Repo presence | Pie share |
| ---: | --- | ---: | ---: |
| 1 | [NumPy](#evidence-ai-ml-data-science-numpy) | 9/54 (16.7%) | 47.37% |
| 2 | [OpenAI](#evidence-ai-ml-data-science-openai) | 4/54 (7.4%) | 21.05% |
| 3 | [Hugging Face](#evidence-ai-ml-data-science-huggingface) | 2/54 (3.7%) | 10.53% |
| 4 | [OpenCV](#evidence-ai-ml-data-science-opencv) | 2/54 (3.7%) | 10.53% |
| 5 | [scikit-learn](#evidence-ai-ml-data-science-scikitlearn) | 1/54 (1.9%) | 5.26% |
| 6 | [Jupyter](#evidence-ai-ml-data-science-jupyter) | 1/54 (1.9%) | 5.26% |
| 7 | LangChain | 0/54 (0.0%) | 0.00% |
| 8 | PyTorch | 0/54 (0.0%) | 0.00% |
| 9 | TensorFlow | 0/54 (0.0%) | 0.00% |
| 10 | pandas | 0/54 (0.0%) | 0.00% |
| 11 | Weights & Biases | 0/54 (0.0%) | 0.00% |
| 12 | Anaconda | 0/54 (0.0%) | 0.00% |

Stickers with 0/54 had no verified repo matches and contribute no slice.

<a name="evidence-ai-ml-data-science-numpy"></a>

### 1. NumPy · 9 repos

1. [thisis-romar/backliner-lx](https://github.com/thisis-romar/backliner-lx/blob/4472a4b45c8b8e3b01e1892fe74f6983fc0eca71/scripts/split-the-views/scripts/stv/ocr.py)
2. [thisis-romar/drawing-corpus](https://github.com/thisis-romar/drawing-corpus/blob/81f10d211bd24e01ba8852a2b8fbff453eff2c7d/tools/fw_tess.py)
3. [thisis-romar/ma2-forums-miner](https://github.com/thisis-romar/ma2-forums-miner/blob/406e723f0cfc832126ed2f3a82ffd75a3b479873/requirements.txt)
4. [thisis-romar/ma2-onPC-MCP](https://github.com/thisis-romar/ma2-onPC-MCP/blob/105c1dd1a4e771eeb821577ffad1da5d7f2676e1/pyproject.toml)
5. [EMBLEM-NLP/karaoke-claude-narration](https://github.com/EMBLEM-NLP/karaoke-claude-narration/blob/27fb7c8a55377583ce1ded340778776c10c9c953/plugins/karaoke-narration/requirements.txt)
6. [EMBLEM-NLP/obc-interactive](https://github.com/EMBLEM-NLP/obc-interactive/blob/83923d8a48847e25b837907c2f44fea0e994c882/retrieval/lib/hybrid.py)
7. [EMBLEM-NLP/speechkit-voice-tts-offline-pipeline](https://github.com/EMBLEM-NLP/speechkit-voice-tts-offline-pipeline/blob/22fd8b99e4e3e5d787e9cdfe31b680684a98d9b2/pyproject.toml)
8. [EMBLEM-NLP/twireless-site](https://github.com/EMBLEM-NLP/twireless-site/blob/54d1b7fa3babf25cff49c5ca2df3f174b0692c7a/rsi/imagery.py)
9. [EMBLEM-NLP/yt-diagram-extract](https://github.com/EMBLEM-NLP/yt-diagram-extract/blob/7234fdb54f96053147ddb47dc8ad73c98b319e55/tests/test_dedup.py)

<a name="evidence-ai-ml-data-science-openai"></a>

### 2. OpenAI · 4 repos

1. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/tools/Azure.Mcp.Tools.Foundry/src/Azure.Mcp.Tools.Foundry.csproj)
2. [thisis-romar/nomad-toronto-av](https://github.com/thisis-romar/nomad-toronto-av/blob/e4a93295d601ba0ccc8086e51413d06017929e2e/scripts/codex-imagegen.py)
3. [thisis-romar/PageIndex-Start](https://github.com/thisis-romar/PageIndex-Start/blob/a061d53fa54db2987920f39a31173be50d14dff3/requirements.txt)
4. [EMBLEM-NLP/emblem.io-watch-stack](https://github.com/EMBLEM-NLP/emblem.io-watch-stack/blob/03603b3507392b223b122d892a8d0f8d77f336ae/requirements.txt)

<a name="evidence-ai-ml-data-science-huggingface"></a>

### 3. Hugging Face · 2 repos

1. [thisis-romar/ma2-forums-miner](https://github.com/thisis-romar/ma2-forums-miner/blob/406e723f0cfc832126ed2f3a82ffd75a3b479873/requirements.txt)
2. [EMBLEM-NLP/obc-interactive](https://github.com/EMBLEM-NLP/obc-interactive/blob/83923d8a48847e25b837907c2f44fea0e994c882/requirements.txt)

<a name="evidence-ai-ml-data-science-opencv"></a>

### 4. OpenCV · 2 repos

1. [EMBLEM-NLP/twireless-site](https://github.com/EMBLEM-NLP/twireless-site/blob/54d1b7fa3babf25cff49c5ca2df3f174b0692c7a/rsi/imagery.py)
2. [EMBLEM-NLP/yt-diagram-extract](https://github.com/EMBLEM-NLP/yt-diagram-extract/blob/7234fdb54f96053147ddb47dc8ad73c98b319e55/requirements.txt)

<a name="evidence-ai-ml-data-science-scikitlearn"></a>

### 5. scikit-learn · 1 repos

1. [thisis-romar/ma2-forums-miner](https://github.com/thisis-romar/ma2-forums-miner/blob/406e723f0cfc832126ed2f3a82ffd75a3b479873/requirements.txt)

<a name="evidence-ai-ml-data-science-jupyter"></a>

### 6. Jupyter · 1 repos

1. [thisis-romar/PageIndex-Start](https://github.com/thisis-romar/PageIndex-Start/blob/a061d53fa54db2987920f39a31173be50d14dff3/cookbook/agentic_retrieval.ipynb)

<a name="group-orchestration-messaging"></a>

## Orchestration & Messaging

| # | Sticker | Repo presence | Pie share |
| ---: | --- | ---: | ---: |
| 1 | [Prefect](#evidence-orchestration-messaging-prefect) | 1/54 (1.9%) | 100.00% |
| 2 | Apache Airflow | 0/54 (0.0%) | 0.00% |
| 3 | Apache Kafka | 0/54 (0.0%) | 0.00% |
| 4 | RabbitMQ | 0/54 (0.0%) | 0.00% |
| 5 | Airbyte | 0/54 (0.0%) | 0.00% |

Stickers with 0/54 had no verified repo matches and contribute no slice.

<a name="evidence-orchestration-messaging-prefect"></a>

### 1. Prefect · 1 repos

1. [thisis-romar/vscode-marketplace-evidence-kit](https://github.com/thisis-romar/vscode-marketplace-evidence-kit/blob/24b6389aad48fbcb9c19022ced5c275188ad1b53/requirements.txt)

<a name="group-observability-reliability"></a>

## Observability & Reliability

| # | Sticker | Repo presence | Pie share |
| ---: | --- | ---: | ---: |
| 1 | Grafana | 0/54 (0.0%) | — |
| 2 | Prometheus | 0/54 (0.0%) | — |
| 3 | Sentry | 0/54 (0.0%) | — |
| 4 | Datadog | 0/54 (0.0%) | — |
| 5 | New Relic | 0/54 (0.0%) | — |

This group had zero verified repo matches. The five displayed logos form a reference chart. A group pie percentage is undefined when the denominator is zero.

<a name="group-protocols-standards-file-formats"></a>

## Protocols, Standards & File Formats

| # | Sticker | Repo presence | Pie share |
| ---: | --- | ---: | ---: |
| 1 | [Model Context Protocol](#evidence-protocols-standards-file-formats-mcp) | 15/54 (27.8%) | 32.61% |
| 2 | [HTML5](#evidence-protocols-standards-file-formats-html5) | 13/54 (24.1%) | 28.26% |
| 3 | [CSS](#evidence-protocols-standards-file-formats-css) | 8/54 (14.8%) | 17.39% |
| 4 | [Dockerfile](#evidence-protocols-standards-file-formats-dockerfile) | 6/54 (11.1%) | 13.04% |
| 5 | [Makefile](#evidence-protocols-standards-file-formats-makefile) | 2/54 (3.7%) | 4.35% |
| 6 | [Batchfile](#evidence-protocols-standards-file-formats-batchfile) | 1/54 (1.9%) | 2.17% |
| 7 | [Bicep](#evidence-protocols-standards-file-formats-bicep) | 1/54 (1.9%) | 2.17% |
| 8 | WebAssembly | 0/54 (0.0%) | 0.00% |

Stickers with 0/54 had no verified repo matches and contribute no slice.

<a name="evidence-protocols-standards-file-formats-mcp"></a>

### 1. Model Context Protocol · 15 repos

1. [thisis-romar/computer-use-agent-harness](https://github.com/thisis-romar/computer-use-agent-harness/blob/dfade055bb8a5a065edf6b44807894e98afe1f97/package.json)
2. [thisis-romar/grandMA2-user.manual-agent.brain](https://github.com/thisis-romar/grandMA2-user.manual-agent.brain/blob/c5ee9840337000ae541ec61b697c900ee85126bd/package.json)
3. [thisis-romar/ma2-onPC-MCP](https://github.com/thisis-romar/ma2-onPC-MCP/blob/105c1dd1a4e771eeb821577ffad1da5d7f2676e1/pyproject.toml)
4. [thisis-romar/ma2-telnet](https://github.com/thisis-romar/ma2-telnet/blob/54060cef104841bce671e5767c0c5c58cac8b84e/ma2-telnet-mcp-server-v3/package.json)
5. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/core/Azure.Mcp.Core/src/Azure.Mcp.Core.csproj)
6. [thisis-romar/opendeck-factory](https://github.com/thisis-romar/opendeck-factory/blob/309e59e96a724e451573832f40a7cbb8821fe3cf/package.json)
7. [thisis-romar/servers](https://github.com/thisis-romar/servers/blob/1d47d6bfb710947400095ac15da7413f0b967404/package.json)
8. [thisis-romar/vscode-ai-model-detector](https://github.com/thisis-romar/vscode-ai-model-detector/blob/b854740c6dcffd74033542e6f6c38986b8bc6e90/mcp-server/package.json)
9. [thisis-romar/youtube-transcript-toolkit](https://github.com/thisis-romar/youtube-transcript-toolkit/blob/716c8726910bb4d3ab8c56e2a7e66055b9f2ccea/mcp-server/requirements.txt)
10. [EMBLEM-NLP/chatgpt-conversation-reader](https://github.com/EMBLEM-NLP/chatgpt-conversation-reader/blob/e1462fdd1ab2ae602438c7be49466b263cc24a18/package.json)
11. [EMBLEM-NLP/claude-conversation-reader-public](https://github.com/EMBLEM-NLP/claude-conversation-reader-public/blob/f66e24e06b15e75060a65b2bf9b646395ddac0d1/package.json)
12. [EMBLEM-NLP/gh-projects-mcp](https://github.com/EMBLEM-NLP/gh-projects-mcp/blob/17424cc5b307673995e977f426fbc992ae458018/package.json)
13. [EMBLEM-NLP/karaoke-claude-narration](https://github.com/EMBLEM-NLP/karaoke-claude-narration/blob/27fb7c8a55377583ce1ded340778776c10c9c953/plugins/karaoke-narration/mcp/openai_server.py)
14. [EMBLEM-NLP/obc-interactive](https://github.com/EMBLEM-NLP/obc-interactive/blob/83923d8a48847e25b837907c2f44fea0e994c882/requirements.txt)
15. [EMBLEM-NLP/speechkit-voice-tts-offline-pipeline](https://github.com/EMBLEM-NLP/speechkit-voice-tts-offline-pipeline/blob/22fd8b99e4e3e5d787e9cdfe31b680684a98d9b2/pyproject.toml)

<a name="evidence-protocols-standards-file-formats-html5"></a>

### 2. HTML5 · 13 repos

1. [thisis-romar/bottle-tracker](https://github.com/thisis-romar/bottle-tracker/blob/ec6eecb54553f502193424f25fe90718a795ec50/index.html)
2. [thisis-romar/diamond-heart-studios-website-v1](https://github.com/thisis-romar/diamond-heart-studios-website-v1/blob/3b6924bd299b8610216e39c3a0a1370902986427/index.html)
3. [thisis-romar/emblem-io-platform](https://github.com/thisis-romar/emblem-io-platform/blob/c53bfff08ad3a89e0e0a023b927c20a912792ef9/index.html)
4. [thisis-romar/emblem.io-whatsapp-receipts](https://github.com/thisis-romar/emblem.io-whatsapp-receipts/blob/078763b8fe8cce0c26483cccb53a8379a6b447ab/enhanced-pitch-deck.html)
5. [thisis-romar/four-winds-roots-web](https://github.com/thisis-romar/four-winds-roots-web/blob/25aec6e4fbf7180fbfaac5325ac03ef0c7a01828/design/wireframes/contact.html)
6. [thisis-romar/milanote-project-creator](https://github.com/thisis-romar/milanote-project-creator/blob/b2c190ea4cec3eed97dda8455b740b27bed02ae5/graphify-out/graph.html)
7. [thisis-romar/nomad-toronto-av](https://github.com/thisis-romar/nomad-toronto-av/blob/e4a93295d601ba0ccc8086e51413d06017929e2e/graphify-out/graph.html)
8. [thisis-romar/pixelwerx-invoice-system](https://github.com/thisis-romar/pixelwerx-invoice-system/blob/02477c95a8319a5fe672141dc405cbb878686cc2/index.html)
9. [thisis-romar/pixelwerx-video-walls](https://github.com/thisis-romar/pixelwerx-video-walls/blob/d2fe4756d4ea0cf350ad6df4a9664a35186572a0/index.html)
10. [thisis-romar/svg-tour-badge](https://github.com/thisis-romar/svg-tour-badge/blob/fd8af849396d348e726a61dd805b23167db3417a/index.html)
11. [EMBLEM-NLP/karaoke-claude-narration](https://github.com/EMBLEM-NLP/karaoke-claude-narration/blob/27fb7c8a55377583ce1ded340778776c10c9c953/plugins/karaoke-narration/skills/karaoke-narration/scripts/player.html)
12. [EMBLEM-NLP/speechkit-voice-tts-offline-pipeline](https://github.com/EMBLEM-NLP/speechkit-voice-tts-offline-pipeline/blob/22fd8b99e4e3e5d787e9cdfe31b680684a98d9b2/speechkit_narrate/audit/template/report.html)
13. [EMBLEM-NLP/twireless-site](https://github.com/EMBLEM-NLP/twireless-site/blob/54d1b7fa3babf25cff49c5ca2df3f174b0692c7a/docs/404.html)

<a name="evidence-protocols-standards-file-formats-css"></a>

### 3. CSS · 8 repos

1. [thisis-romar/bottle-tracker](https://github.com/thisis-romar/bottle-tracker/blob/ec6eecb54553f502193424f25fe90718a795ec50/src/index.css)
2. [thisis-romar/diamond-heart-studios-website-v1](https://github.com/thisis-romar/diamond-heart-studios-website-v1/blob/3b6924bd299b8610216e39c3a0a1370902986427/css/style.css)
3. [thisis-romar/grandma2-manual-vault](https://github.com/thisis-romar/grandma2-manual-vault/blob/0b9e78fa0a18edfe819344cf9dd58dfdd51eeb6e/.obsidian/snippets/note-types.css)
4. [thisis-romar/linkedin-learning-vault](https://github.com/thisis-romar/linkedin-learning-vault/blob/6d0dccf82e85f070b49af4ea7d9581122fb222d0/.obsidian/snippets/graph-view.css)
5. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/eng/common/docgeneration/templates/matthews/styles/main.css)
6. [thisis-romar/opendeck-factory](https://github.com/thisis-romar/opendeck-factory/blob/309e59e96a724e451573832f40a7cbb8821fe3cf/docs/obsidian-vault/.obsidian/snippets/timestamps.css)
7. [thisis-romar/pixelwerx-video-walls](https://github.com/thisis-romar/pixelwerx-video-walls/blob/d2fe4756d4ea0cf350ad6df4a9664a35186572a0/styles.css)
8. [EMBLEM-NLP/twireless-site](https://github.com/EMBLEM-NLP/twireless-site/blob/54d1b7fa3babf25cff49c5ca2df3f174b0692c7a/src/assets/css/demo.css)

<a name="evidence-protocols-standards-file-formats-dockerfile"></a>

### 4. Dockerfile · 6 repos

1. [thisis-romar/emblem.io-whatsapp-receipts](https://github.com/thisis-romar/emblem.io-whatsapp-receipts/blob/078763b8fe8cce0c26483cccb53a8379a6b447ab/Dockerfile)
2. [thisis-romar/mcp-youtube-transcript-pro](https://github.com/thisis-romar/mcp-youtube-transcript-pro/blob/a38c565c9f12f52b100b7a12290d96bd571bcdf7/Dockerfile)
3. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/Dockerfile)
4. [thisis-romar/servers](https://github.com/thisis-romar/servers/blob/1d47d6bfb710947400095ac15da7413f0b967404/src/git/Dockerfile)
5. [EMBLEM-NLP/gh-projects-mcp](https://github.com/EMBLEM-NLP/gh-projects-mcp/blob/17424cc5b307673995e977f426fbc992ae458018/Dockerfile)
6. [EMBLEM-NLP/obc-interactive](https://github.com/EMBLEM-NLP/obc-interactive/blob/83923d8a48847e25b837907c2f44fea0e994c882/.devcontainer/Dockerfile)

<a name="evidence-protocols-standards-file-formats-makefile"></a>

### 5. Makefile · 2 repos

1. [thisis-romar/ma2-onPC-MCP](https://github.com/thisis-romar/ma2-onPC-MCP/blob/105c1dd1a4e771eeb821577ffad1da5d7f2676e1/Makefile)
2. [thisis-romar/opendeck-factory](https://github.com/thisis-romar/opendeck-factory/blob/309e59e96a724e451573832f40a7cbb8821fe3cf/Makefile)

<a name="evidence-protocols-standards-file-formats-batchfile"></a>

### 6. Batchfile · 1 repos

1. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/eng/common/TestResources/New-TestResources.cmd)

<a name="evidence-protocols-standards-file-formats-bicep"></a>

### 7. Bicep · 1 repos

1. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/core/Azure.Mcp.Core/tests/test-resources.bicep)

<a name="group-developer-collaboration-platforms"></a>

## Developer & Collaboration Platforms

| # | Sticker | Repo presence | Pie share |
| ---: | --- | ---: | ---: |
| 1 | [GitHub](#evidence-developer-collaboration-platforms-github) | 24/54 (44.4%) | 52.17% |
| 2 | [Git](#evidence-developer-collaboration-platforms-git) | 11/54 (20.4%) | 23.91% |
| 3 | [Visual Studio Code](#evidence-developer-collaboration-platforms-visualstudiocode) | 11/54 (20.4%) | 23.91% |
| 4 | GitLab | 0/54 (0.0%) | 0.00% |
| 5 | Bitbucket | 0/54 (0.0%) | 0.00% |
| 6 | Jira | 0/54 (0.0%) | 0.00% |
| 7 | Notion | 0/54 (0.0%) | 0.00% |
| 8 | Slack | 0/54 (0.0%) | 0.00% |
| 9 | Discord | 0/54 (0.0%) | 0.00% |

Stickers with 0/54 had no verified repo matches and contribute no slice.

<a name="evidence-developer-collaboration-platforms-github"></a>

### 1. GitHub · 24 repos

1. [thisis-romar/ai-attribution-tools](https://github.com/thisis-romar/ai-attribution-tools/blob/b277413ac98d2091c44e0d76018645076da75d1f/.github/workflows/publish-powershell-gallery.yml)
2. [thisis-romar/bottle-tracker](https://github.com/thisis-romar/bottle-tracker/blob/ec6eecb54553f502193424f25fe90718a795ec50/.github/workflows/ci.yml)
3. [thisis-romar/computer-use-agent-harness](https://github.com/thisis-romar/computer-use-agent-harness/blob/dfade055bb8a5a065edf6b44807894e98afe1f97/.github/workflows/ci.yml)
4. [thisis-romar/emblem.io-whatsapp-receipts](https://github.com/thisis-romar/emblem.io-whatsapp-receipts/blob/078763b8fe8cce0c26483cccb53a8379a6b447ab/.github/workflows/ai-attribution.yml)
5. [thisis-romar/grandMA2-archive-agent](https://github.com/thisis-romar/grandMA2-archive-agent/blob/c16bc210a84748bbcd780500ae3345a93de4f313/.github/workflows/dryrun.yml)
6. [thisis-romar/grandma2-manual-vault](https://github.com/thisis-romar/grandma2-manual-vault/blob/0b9e78fa0a18edfe819344cf9dd58dfdd51eeb6e/.github/workflows/ci.yml)
7. [thisis-romar/grandMA2-user.manual-agent.brain](https://github.com/thisis-romar/grandMA2-user.manual-agent.brain/blob/c5ee9840337000ae541ec61b697c900ee85126bd/.github/workflows/ci.yml)
8. [thisis-romar/linkedin-learning-vault](https://github.com/thisis-romar/linkedin-learning-vault/blob/6d0dccf82e85f070b49af4ea7d9581122fb222d0/.github/workflows/quartz.yml)
9. [thisis-romar/ma2-forums-miner](https://github.com/thisis-romar/ma2-forums-miner/blob/406e723f0cfc832126ed2f3a82ffd75a3b479873/.github/workflows/ci.yml)
10. [thisis-romar/ma2-onPC-MCP](https://github.com/thisis-romar/ma2-onPC-MCP/blob/105c1dd1a4e771eeb821577ffad1da5d7f2676e1/.github/workflows/test.yml)
11. [thisis-romar/milanote-project-creator](https://github.com/thisis-romar/milanote-project-creator/blob/b2c190ea4cec3eed97dda8455b740b27bed02ae5/.github/workflows/ci.yml)
12. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/.github/workflows/event.yml)
13. [thisis-romar/nomad-toronto-av](https://github.com/thisis-romar/nomad-toronto-av/blob/e4a93295d601ba0ccc8086e51413d06017929e2e/.github/workflows/project-sync.yml)
14. [thisis-romar/opendeck-factory](https://github.com/thisis-romar/opendeck-factory/blob/309e59e96a724e451573832f40a7cbb8821fe3cf/.github/workflows/project-sync.yml)
15. [thisis-romar/servers](https://github.com/thisis-romar/servers/blob/1d47d6bfb710947400095ac15da7413f0b967404/.github/workflows/claude.yml)
16. [thisis-romar/unlazy-skill](https://github.com/thisis-romar/unlazy-skill/blob/16671491f6679ad9378f52604d3bc2415b4120c7/.github/workflows/test.yml)
17. [thisis-romar/vscode-marketplace-evidence-kit](https://github.com/thisis-romar/vscode-marketplace-evidence-kit/blob/24b6389aad48fbcb9c19022ced5c275188ad1b53/.github/workflows/ci.yml)
18. [thisis-romar/youtube-transcript-toolkit](https://github.com/thisis-romar/youtube-transcript-toolkit/blob/716c8726910bb4d3ab8c56e2a7e66055b9f2ccea/.github/workflows/fetch-transcript.yml)
19. [EMBLEM-NLP/chatgpt-conversation-reader](https://github.com/EMBLEM-NLP/chatgpt-conversation-reader/blob/e1462fdd1ab2ae602438c7be49466b263cc24a18/.github/workflows/gcr-ci.yml)
20. [EMBLEM-NLP/emblem.io-watch-stack](https://github.com/EMBLEM-NLP/emblem.io-watch-stack/blob/03603b3507392b223b122d892a8d0f8d77f336ae/.github/workflows/ci.yml)
21. [EMBLEM-NLP/gh-projects-mcp](https://github.com/EMBLEM-NLP/gh-projects-mcp/blob/17424cc5b307673995e977f426fbc992ae458018/.github/workflows/ci.yml)
22. [EMBLEM-NLP/karaoke-claude-narration](https://github.com/EMBLEM-NLP/karaoke-claude-narration/blob/27fb7c8a55377583ce1ded340778776c10c9c953/.github/workflows/narration-runtime-smoke.yml)
23. [EMBLEM-NLP/obc-interactive](https://github.com/EMBLEM-NLP/obc-interactive/blob/83923d8a48847e25b837907c2f44fea0e994c882/.github/workflows/gates.yml)
24. [EMBLEM-NLP/speechkit-voice-tts-offline-pipeline](https://github.com/EMBLEM-NLP/speechkit-voice-tts-offline-pipeline/blob/22fd8b99e4e3e5d787e9cdfe31b680684a98d9b2/.github/workflows/ci.yml)

<a name="evidence-developer-collaboration-platforms-git"></a>

### 2. Git · 11 repos

1. [thisis-romar/ai-attribution-tools](https://github.com/thisis-romar/ai-attribution-tools/blob/b277413ac98d2091c44e0d76018645076da75d1f/legacy-tools/CommitAttributionCorrector.ps1)
2. [thisis-romar/developer-environment-tools](https://github.com/thisis-romar/developer-environment-tools/blob/de993810f16c7a1045aad7f56dce24a0f0514e0a/Private/Setup-AutomationEngine.ps1)
3. [thisis-romar/diamond-heart-studios-website-v1](https://github.com/thisis-romar/diamond-heart-studios-website-v1/blob/3b6924bd299b8610216e39c3a0a1370902986427/Set-GitAuthorFromModel.ps1)
4. [thisis-romar/emblem.io-whatsapp-receipts](https://github.com/thisis-romar/emblem.io-whatsapp-receipts/blob/078763b8fe8cce0c26483cccb53a8379a6b447ab/setup-automation.ps1)
5. [thisis-romar/grandMA2-user.manual-agent.brain](https://github.com/thisis-romar/grandMA2-user.manual-agent.brain/blob/c5ee9840337000ae541ec61b697c900ee85126bd/scripts/set-ai-model.sh)
6. [thisis-romar/ma2-onPC-MCP](https://github.com/thisis-romar/ma2-onPC-MCP/blob/105c1dd1a4e771eeb821577ffad1da5d7f2676e1/scripts/finalize_submodule.sh)
7. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/eng/common/scripts/git-branch-push.ps1)
8. [thisis-romar/servers](https://github.com/thisis-romar/servers/blob/1d47d6bfb710947400095ac15da7413f0b967404/src/git/pyproject.toml)
9. [thisis-romar/tech-stack-stickers](https://github.com/thisis-romar/tech-stack-stickers/blob/554f9b69ad15bfd287889112f294009094eb8342/scripts/update-branch-readmes.ps1)
10. [thisis-romar/vscode-ai-model-detector](https://github.com/thisis-romar/vscode-ai-model-detector/blob/b854740c6dcffd74033542e6f6c38986b8bc6e90/fix-author.sh)
11. [EMBLEM-NLP/claude-conversation-reader-public](https://github.com/EMBLEM-NLP/claude-conversation-reader-public/blob/f66e24e06b15e75060a65b2bf9b646395ddac0d1/.githooks/post-edit-update.sh)

<a name="evidence-developer-collaboration-platforms-visualstudiocode"></a>

### 3. Visual Studio Code · 11 repos

1. [thisis-romar/cohere-scholars-2026-research-portfolio](https://github.com/thisis-romar/cohere-scholars-2026-research-portfolio/blob/2b24d7bd1d6a1fd62edad2c87d936c2f4da0eeb4/COHERE%20SCHOLARS%20PROGRAM%202026.code-workspace)
2. [thisis-romar/diamond-heart-studios-website-v1](https://github.com/thisis-romar/diamond-heart-studios-website-v1/blob/3b6924bd299b8610216e39c3a0a1370902986427/nexus-studio.code-workspace)
3. [thisis-romar/emblem.io-whatsapp-receipts](https://github.com/thisis-romar/emblem.io-whatsapp-receipts/blob/078763b8fe8cce0c26483cccb53a8379a6b447ab/whatsapp-recipts.code-workspace)
4. [thisis-romar/ma2-onPC-MCP](https://github.com/thisis-romar/ma2-onPC-MCP/blob/105c1dd1a4e771eeb821577ffad1da5d7f2676e1/vscode-mcp-provider/package.json)
5. [thisis-romar/mricosoft-mcp](https://github.com/thisis-romar/mricosoft-mcp/blob/93a0fce0a15f8001d5a4bddb5ec7727f9c415d56/servers/Azure.Mcp.Server/vscode/package.json)
6. [thisis-romar/pixelwerx-video-walls](https://github.com/thisis-romar/pixelwerx-video-walls/blob/d2fe4756d4ea0cf350ad6df4a9664a35186572a0/PIXELWERX.code-workspace)
7. [thisis-romar/servers](https://github.com/thisis-romar/servers/blob/1d47d6bfb710947400095ac15da7413f0b967404/.vscode/settings.json)
8. [thisis-romar/tech-stack-stickers](https://github.com/thisis-romar/tech-stack-stickers/blob/554f9b69ad15bfd287889112f294009094eb8342/Cricuit_Stickers.code-workspace)
9. [thisis-romar/vscode-ai-model-detector](https://github.com/thisis-romar/vscode-ai-model-detector/blob/b854740c6dcffd74033542e6f6c38986b8bc6e90/package.json)
10. [thisis-romar/vscode-marketplace-evidence-kit](https://github.com/thisis-romar/vscode-marketplace-evidence-kit/blob/24b6389aad48fbcb9c19022ced5c275188ad1b53/fetch_verified_publishers.ps1)
11. [EMBLEM-NLP/claude-conversation-reader-public](https://github.com/EMBLEM-NLP/claude-conversation-reader-public/blob/f66e24e06b15e75060a65b2bf9b646395ddac0d1/.vscode/tasks.json)
