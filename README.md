# Snooze Button, Now CEO

[![Bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0)
[![Rank](https://make.fun/badge/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0/vjmunggahari-ui/monday-alarm-ono10/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0)
[![Reward](https://make.fun/badge/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0/vjmunggahari-ui/monday-alarm-ono10/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0)

A one-line excuse for being late on Monday:

> Sorry I'm late: my alarm resigned, my keys are in witness protection, and Monday just promoted my snooze button to CEO.

## Run

```bash
python3 main.py
```

This writes the sentence, followed by a newline, to `/output/entry.txt`
and reads it back to verify the content and length (1–160 characters).

To write somewhere else, set `MAKEFUN_OUTPUT_DIR`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Design notes

The excuse escalates in three beats: the alarm quits, the keys vanish
into witness protection, and Monday itself promotes the snooze button
to CEO — so the lateness is not negligence, it is an organizational
restructure. The program mirrors that simplicity: a single sentence,
written once, then read back and asserted so the output is provably
exactly the entry, newline included, with no extra bytes.
