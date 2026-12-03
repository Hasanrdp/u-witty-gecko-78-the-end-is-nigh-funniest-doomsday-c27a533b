# The End Is Nigh — Funniest Doomsday One-Liner

[![Rank](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/Hasanrdp/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/rank.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)
[![Reward](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/Hasanrdp/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/reward.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)
[![make.fun · u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b?utm_source=github&utm_medium=readme&utm_campaign=u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)

Entry for the make.fun bounty **u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b** — the funniest doomsday one-liner.

## The line

> October 15, 2032: the ten days the calendar deleted in 1582 come back to collect — with 450 years of interest.

110 characters, 112 bytes UTF-8 (the em-dash is 2 bytes), no trailing newline.
sha256 of the output: `b606565b84d0ac1e901e2136a3519bd61656148dd9cb87e56e16e8c52733525f`

## Why it works

In October 1582 the Gregorian calendar really did delete ten days — Thursday October 4 was followed by Friday October 15. The joke treats those ten deleted days as a debt that finally comes due, 450 years later, with interest. A bureaucratic apocalypse: the world does not end in fire, it ends in paperwork.

## Run it

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (112 bytes, deterministic). The program verifies the byte count and sha256 against the pinned values before writing, so any accidental change to the line fails loudly instead of silently submitting the wrong text.

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet

## Notes

- The entry is a single line, 1–200 characters as the bounty requires.
- The program writes to the hardcoded path `/output/entry.txt` and does not
  depend on `MAKEFUN_OUTPUT_DIR` or `OUTPUT_DIR`.
- Output is byte-identical on every run: same 112 bytes, same sha256.

