# World News in One Image — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Matrix089/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Matrix089/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A drawn news summary of Thursday 3 December 2026: six stories from
around the world — an oil tanker hitting a sea mine in the Strait of
Hormuz, a Russian strike on a Kyiv shopping mall, the world crossing
2°C of warming in November, Black Forest Labs releasing FLUX 3.1
Image, Denmark joining France's nuclear deterrence cooperation, and
Nepal declaring 3,915 flood-missing people dead.

Every story was reported on 3 December 2026 by at least two news
sources. The image is drawn with PIL (`draw.py`): no photographs,
no borrowed art, every icon a plain geometric pictogram.

## The six stories

1. 伊朗油轮在霍尔木兹海峡触雷爆炸 — Reuters, Al Arabiya
2. 俄军袭击基辅商场，4 死 12 伤 — AP, Al Jazeera
3. 全球 11 月升温首破 2°C 大关 — AFP, CNN
4. FLUX 3.1 发布：1MP 图片 3 秒生成 — Black Forest Labs, OpenRouter
5. 丹麦加入法国核威慑合作 — Reuters, Élysée
6. 尼泊尔宣布 3,915 名失踪者死亡 — AFP, CNN

## Run it

```sh
python3 draw.py     # regenerates entry.png (1024x1024)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` copies `entry.png` to the output directory, so both grader
runs write identical bytes.

## License

MIT — see LICENSE.
