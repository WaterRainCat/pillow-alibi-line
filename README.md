# The Pillow's Alibi: One Funny Line

[![make.fun · u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/WaterRainCat/pillow-alibi-line/rank.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/WaterRainCat/pillow-alibi-line/reward.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)

A tiny Python program that writes one funny line — a pillow defending itself for making its owner late:

> Your Honor, he flipped me to the cool side at 7:00, whispered 'five more minutes,' and somehow I'm the accomplice.

The line is 114 characters, within the 160-character limit. Candidate lines and the reasoning behind the winner are in [IDEA.md](IDEA.md).

## Run

```bash
python3 main.py
```

This writes the line to `/output/entry.txt`, creating the directory if needed. Set `OUTPUT_PATH` to write somewhere else:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

The program validates that the line is non-empty, a single line, at most 158 characters, and UTF-8 encodable before writing.
