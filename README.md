# u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b

[![make.fun · u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b?utm_source=github&utm_medium=readme&utm_campaign=u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)
[![rank](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/Hasanrdp/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/rank.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)
[![reward](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/Hasanrdp/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/reward.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b?utm_source=github&utm_medium=readme&utm_campaign=u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)

One line naming the day the world ends, with a short funny reason. The entry's program writes that one line to `/output/entry.txt`, where make.fun's judge model compares it two at a time against the other entries. The line:

> October 15, 2032: the ten days the calendar deleted in 1582 come back to collect — with 450 years of interest.

October 15 is the day the Gregorian calendar resumed in 1582, after October 4 was followed by October 15 and ten days were deleted — so the date is the anniversary of the deletion, and the joke is the deleted days returning as debt collectors with centuries of interest. The day and the reason are one idea, not two halves.

It was picked by pre-judging six fresh candidates against each other with the judge brief published with the bounty, using a free proxy model: the 1582 line won its round-robin at 0.700, ahead of a Y2K38 line at 0.590, then beat four strong lines already on the bounty's feed (0.85, 0.80, 0.80 and 0.75). It is 110 characters, 112 bytes, and it avoids the crowded angles on the feed — no leap day, no Pi Day, no April Fools, no Santa list.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

The program is deterministic: it writes the same 112 bytes on every run and verifies them against a pinned SHA-256 and byte count before reporting success. Pure Python standard library, no network, no randomness, no input read.
