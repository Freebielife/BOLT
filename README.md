# Huebel Bolt Observatory

## О проекте / токене

По описанию на официальном сайте, Huebel Bolt \(BOLT\) — мем-токен в сети TON и часть сообщества Huebel: сеть Telegram-каналов и чатов вокруг мемов и проектов TON. Сайт связывает экосистему с NFT-коллекцией Huebel \(TON Furniture\). Метаданные этого контракта называют BOLT официальным токеном Huebel Company.

Краткое описание по указанным первичным источникам.

Источники (проверены 2026-11-24):

- <https://huebel.art/>
- <https://tonapi.io/v2/jettons/EQD0vdSA_NedR9uvbgN9EikRX-suesDxGeFg69XQMavfLqIw>

Generated from https://github.com/Freebielife/TON-Observatory-Template.

Run python3 -m scripts.refresh_observatory; python3 build.py; python3 verify.py.
Publish index.html in TON Sites only after independent on-chain verification.
Migration 2026-12-16: 26 recent DeDust swaps reverified by pool event, historical unverified DeDust rows remain recoverable in previous main commit `f422d1d` and must be re-collected before use. STON.fi rows use TonAPI swap summaries and do not determine the primary FDV.
Confirmed native TON and canonical USDT swaps are supported. Primary pair is selected at verified discovery. FDV is not circulating market cap. Pool, JVault and TON Raffles checks run daily; unknown sources retain their last verified data. Custom project badges remain independently configured.
Existing workflow dispatch and 30-minute GitHub fallback schedule retained. Cloudflare was not modified.

Foundation version: 2.0.0. Holders show 10, expandable to top 20.
`project.json` is the per-project specification. Contract/pool/precision changes require regenerating from the factory; do not reuse another token's snapshot.
Run `python3 build.py` for an atomic bundle and `build/report.json` size report.
No external fonts, scripts or images are needed to render the saved page. Fresh data checks and manual wallet lookups require network access.
Cloudflare dispatch registration and GitHub repository access remain separate deployment steps. No credentials go into HTML.

## BOLT price incident (2026-12-16)

- [Pool transaction](https://tonapi.io/v2/blockchain/transactions/317665ef4a3b13b8f1be41465b15846d024f08fb899871418ffdbd04105acbd3): 6.408471261 BOLT sold for 0.099346885 TON, rather than 0.372652199 TON in the TonAPI action summary.
- [24h baseline transaction](https://tonapi.io/v2/blockchain/transactions/05551661a010925683302a51d322a910da17c024f41fa37516d4bb3c35d73d6d): 2 BOLT for 0.031173768 TON. The old change was about +273.07%; corrected about -0.54%.
- Reject any unverified DeDust TON row at snapshot validation; require pool-event proof for the chart. Historical coverage is partial while the incremental backfill continues.
- Official site and Telegram channel unchanged; animation from approved TONecoFlags #165.
