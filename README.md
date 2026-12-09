# Best Excuse Wins

[![make.fun · u-cukimbekk-best-excuse-wins-ff0b70e9](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/febry10/best-excuse-wins/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/febry10/best-excuse-wins/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)

A tiny program for the [Best Excuse Wins](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9) bounty on make.fun: it writes one killer excuse for missing a deadline to `/output/entry.txt`.

## The line

> The deadline was 5 PM; my laptop started updating at 4:58 and is still at 97%.

78 characters, one sentence, one line — inside the 1–140 character gate. Specific (a 4:58 PM update, stuck at 97%), unexpected (the update is the villain, not the worker), and sayable out loud.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set) and self-checks the gate before writing: non-empty, single line, 1–140 characters. After writing it re-reads the file and verifies the bytes match the line plus a trailing newline, and that the file's SHA-256 equals the expected digest baked into the code.

## License

MIT — see [LICENSE](LICENSE).
