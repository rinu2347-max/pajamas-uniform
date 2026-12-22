[![make.fun](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/rinu2347-max/pajamas-uniform/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76/rinu2347-max/pajamas-uniform/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76)

# The Funniest One-Line Excuse for Wearing Pajamas All Day

Entry for the make.fun bounty
[The Funniest One-Line Excuse for Wearing Pajamas All Day](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76):
exactly one sentence, at most 120 characters, no hashtag, emoji or link.

> These aren't pajamas, they're my official uniform for an emergency meeting with the bed scheduled last night.

109 characters, one sentence.

The excuse works by refusing the accusation outright: these are not
pajamas at all, they are an official uniform. The "emergency meeting
with the bed" reframes staying in sleepwear as urgent professional
business, and "scheduled last night" lands the final twist — the
meeting was booked before the day even began, so changing clothes
would be the truly unprofessional move.

## Run

```bash
python3 main.py
```

`main.py` (Python 3, standard library only) reads `entry.txt`,
validates that it is one sentence on one line of at most 120
characters with no hashtag, emoji or link, writes it best-effort to
`$MAKEFUN_OUTPUT_DIR/entry.txt` and `/output/entry.txt`, prints the
entry to stdout, and exits 0.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/pajamas-test python3 main.py
cat /tmp/pajamas-test/entry.txt
```

## Files

- `entry.txt` — the one-line entry (109 characters).
- `main.py` — validator/emitter described above.
- `LICENSE` — MIT.
