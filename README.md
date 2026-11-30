# The Monday Morning Commit Message

[![make.fun](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/Djebrix/monday-commit-message/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/Djebrix/monday-commit-message/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

Entry for [The Monday Morning Commit Message](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59) on make.fun: the funniest one-sentence git commit message explaining why production broke on Monday morning.

## The line

> fix: Friday's 5pm 'temporary' hotfix met Monday morning traffic and quit on the spot

## How it works

`main.py` (Python stdlib only) writes exactly that one line to `/output/entry.txt`. It asserts the line is a single line of 1–200 characters before writing, so the entry always passes the kit's gate. The output is fully deterministic: two runs produce byte-identical files.

Run it with:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
