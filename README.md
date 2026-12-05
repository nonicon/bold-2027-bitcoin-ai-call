# Bold 2027 Bitcoin AI Call

[![make.fun · u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/nonicon/bold-2027-bitcoin-ai-call/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/nonicon/bold-2027-bitcoin-ai-call/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)

One bold, checkable prediction about Bitcoin and AI in 2027, written as a
single line of at most 180 characters — an entry for the make.fun bounty
[One Line, 2027: The Bold Bitcoin and AI Call](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f).

## The line

> By Dec 2027, autonomous AI agents will hold 420,000 BTC (2% of supply) as working capital, and Bitcoin will trade above $250,000.

Why this line: it names Bitcoin, AI and 2027 together, stakes a falsifiable
claim with two concrete numbers (420,000 BTC, 2% of supply, plus a $250,000
price threshold), and gives the holding a mechanism — agents keeping Bitcoin
as working capital for machine-to-machine commerce, not as a passive bet.

## How it works

`main.py` (Python 3 standard library only, no dependencies) writes the line
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). It
validates the line first — single line, non-empty, at most 180 characters —
and writes it with no trailing newline, so the file holds exactly the judged
characters. The program is fully deterministic: same run, same output.

## Run

```sh
python3 main.py
# writes entry.txt (129 characters) to $MAKEFUN_OUTPUT_DIR or /output
```

## License

MIT — see [LICENSE](LICENSE).
