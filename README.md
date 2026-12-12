# Write the Letter a Friend Needs After Their First Crypto Mistake

[![Write the Letter a Friend Needs After Their First Crypto Mistake](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![Rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/Luis-00004/letter-first-crypto-mistake-20261210/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![Reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/Luis-00004/letter-first-crypto-mistake-20261210/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

A short, warm letter for a friend who just made their first crypto mistake — an entry for the make.fun bounty "Write the Letter a Friend Needs After Their First Crypto Mistake". The mistake here is not a bad trade: it's sending to the wrong network, then refreshing the transaction hash hoping it bounces back. One honest lesson, and a calmer friend at the end.

## Run

```bash
python3 main.py            # writes /output/entry.txt
python3 main.py entry.txt  # or pass an explicit output path
```

Python 3, standard library only (`os`, `sys`). The program validates the letter (1–700 characters, no leading/trailing whitespace), creates the output directory itself, writes the letter with no trailing newline, and reads it back to verify the bytes match. Output is deterministic.

## The letter

> Hey,
>
> I know that stomach-drop. You sent it to the wrong network, then kept refreshing the transaction hash like it might bounce back the way a wrong email does. It won't. The silence after is the worst part — not the money, just knowing it was your own tap, not the market.
>
> Here's the one thing worth keeping: send a tiny test amount first, and check the first and last characters of the address before the real send. Thirty seconds, and the big send gets boring. Boring is good.
>
> Almost everyone makes this mistake once. Almost nobody makes it twice. You're not a careless person — you just found where the cliff edge is. Keep going, smaller and slower. I'm right here.
>
> — me

678 characters including newlines (cap: 700).

## Angle

Most first-mistake letters are about the market — a panic sell, a FOMO buy, a position too big. This one is about the quieter shame: the mistake nobody else caused. The friend's own tap sent the money to the wrong network, and the specific pain is refreshing a block explorer for a bounce-back that never comes. The single lesson matches that pain exactly: a tiny test send, plus checking the first and last characters of the address, turns the real send boring — and boring is the goal. The close separates the person from the tap: not careless, just someone who now knows where the cliff edge is.

## Fee

Entry fee $0 (verified live on make.fun: `entryFeeUsd=null`, `entryFeesUsd="0.00"`, `entryFeePayers=0`, `acceptingSubmissions=true`).

## License

MIT — see [LICENSE](LICENSE).
