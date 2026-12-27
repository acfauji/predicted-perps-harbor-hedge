# Eve Harbor Hedge

[![make.fun](https://img.shields.io/badge/make.fun-predicted-perps-week-01-blue)](https://make.fun/bounty/predicted-perps-week-01)
[![GitHub](https://img.shields.io/badge/github-acfauji%2Fpredicted-perps-harbor-hedge-black)](https://github.com/acfauji/predicted-perps-harbor-hedge)

Market-neutral pairs: long the strongest liquid perpetual against short the weakest, net leverage capped at 3x, daily guard -2%/+8%, to keep daily splits steady.

- Race: [predicted-perps-week-01](https://make.fun/bounty/predicted-perps-week-01) on make.fun, trading live paper markets on [predicted.gg](https://predicted.gg).
- `main.py` is the sandbox entrypoint: it copies `PREDICTED.json` to `/output/PREDICTED.json`.
- `strategy.py` holds the strategy definition and the `mf1.<commit8>.<n>` order-tagging discipline.
- No API keys or secrets are stored in this repository.
- License: MIT (see `LICENSE`).
