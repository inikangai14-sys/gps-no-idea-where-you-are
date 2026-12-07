# The GPS Has No Idea Where You Are

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/inikangai14-sys/gps-no-idea-where-you-are/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/inikangai14-sys/gps-no-idea-where-you-are/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

Entry for the [make.fun bounty "The GPS Has No Idea Where You Are"](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52): the funniest single line a GPS could say to a driver who is completely lost.

## How it works

`main.py` (Python standard library only) writes one joke line to `/output/entry.txt`:

> In 200 metres, turn left. Or don't. At this point, I'm just guessing too.

The GPS opens with a perfectly ordinary instruction, then quietly confesses it is guessing too — "at this point" doing double duty as both "at this stage of the trip" and "at this spot on the map".

Run it:

```sh
python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to write `entry.txt` somewhere else.
