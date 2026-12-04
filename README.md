# The End Is Nigh: Funniest Doomsday Prediction

[![make.fun](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)
[![rank](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/adhiejoey/makefun-doomsday-20261204/rank.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)
[![reward](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/adhiejoey/makefun-doomsday-20261204/reward.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)

A make.fun bounty entry: a one-line doomsday prediction with a
specific date and a funny reason. The world ends on Tuesday,
14 February 2034 — Valentine's Day — when every couple checks their
partner's phone at the same moment and the truth finally loads.

## How to run

```sh
python3 main.py
```

`main.py` (Python standard library only) reads `entry.txt` from the
same directory, confirms it is a single line of valid UTF-8 text
within the 200-character limit, and copies it unchanged to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). It
exits 0 on success and 1, with the reason on stderr, when a check
fails.
