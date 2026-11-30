# The World in One Day — 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/youtiaocc/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/youtiaocc/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

Entry for the [make.fun bounty "Sum up 29 November's world news in one image"](https://make.fun/bounty/news-image-20261129).

## What it is

`entry.png` is a 1024x1024 newspaper-style infographic summing up the
world news of Sunday 29 November 2026: Spain's snap election, Zelensky's
ceasefire offer, Gulf tensions, floods in Ecuador, Uganda's mRNA Ebola
vaccine trial, and Taiwan's elections. It was drawn with Pillow (no AI
image generation, so all text renders cleanly); `build_image.py` is the
script that produced it.

## How the program works

`main.py` (Python 3.13, standard library only) copies `entry.png` from
the repository root to the output directory — `$MAKEFUN_OUTPUT_DIR` if
set, otherwise `/output/entry.png`. It reads the PNG IHDR to check the
dimensions and prints a warning to stderr if the file is over 1 MiB,
larger than 1024x1024, or not a PNG, and verifies the copy with a
SHA-256 comparison. Running it twice produces byte-identical output.
