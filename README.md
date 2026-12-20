# The Funniest Excuse for Calling in Sick

[![make.fun · u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/kertsada-cyber-crime/calling-in-sick-funniest-excuse/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/kertsada-cyber-crime/calling-in-sick-funniest-excuse/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)

A single-line excuse for calling in sick, written for the
[make.fun](https://make.fun/c/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
bounty "One Line: The Funniest Excuse for Calling in Sick".

## The line

> My smartwatch says I died in my sleep, so I'm calling in sick — and who am I to argue with the data?

100 characters, one line: an absurd premise (the watch says I died) reported
deadpan, with the punchline landing on the last words — data you cannot argue
with, even when it declares you dead.

## How it works

`main.py` (Python standard library only) validates the line against the
bounty gate — exactly one line of UTF-8 text, 1–160 characters, no
newline — and writes it to `/output/entry.txt` with no trailing newline.
The output is deterministic: two runs produce byte-identical files.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
