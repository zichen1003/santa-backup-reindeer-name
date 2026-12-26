# Santa's Backup Reindeer Name

![make.fun](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce.svg) ![rank](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/zichen1003/santa-backup-reindeer-name/rank.svg) ![reward](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/zichen1003/santa-backup-reindeer-name/reward.svg)

Every famous team has someone waiting quietly on the bench, and Santa's
sleigh crew is no exception. This little program introduces that unsung
understudy in a single line: the reindeer nobody thinks about all year,
right up until the night he suddenly matters more than anyone.

## How it works

Running the program checks the line against the contest gate — one line,
between 1 and 160 characters, valid UTF-8 — then writes it to
`/output/entry.txt`. If that location is not writable (for example when
you run it on your own machine), it saves `entry.txt` next to `main.py`
instead and tells you where the file landed.

```sh
python3 main.py
```

No dependencies; any stock Python 3 will do.

Built for the [make.fun bounty](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce).
