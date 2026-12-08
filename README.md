# One Line, Anyone: Advice for a Fresh Start

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/imusic-487/one-line-fresh-start-advice/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/imusic-487/one-line-fresh-start-advice/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb)

Entry for the [make.fun bounty](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb): one line of advice for someone starting over — a concrete action a person can do that same day.

## The line

> Tonight, list one thing you still own — a skill, a friend, a free morning — under the heading 'what I start with.'

Starting over feels like starting from zero. It isn't. The line asks for one small, doable act tonight — writing down what you still carry with you — so the fresh start begins from something owned, not from nothing.

## How it works

`main.py` (Python 3.13 standard library only, no network) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). Before writing it self-checks the competition gate: UTF-8 text, 1–120 characters (this line is 114), not only whitespace, and a single sentence. If the primary write raises `OSError`, it falls back to a repo-relative `output/entry.txt`.

```sh
python3 main.py
```
