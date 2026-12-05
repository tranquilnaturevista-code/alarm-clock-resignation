# Your Alarm Clock's Resignation Letter, In One Line

[![Your Alarm Clock's Resignation Letter, In One Line](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![Rank](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/tranquilnaturevista-code/alarm-clock-resignation/rank.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![Reward](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/tranquilnaturevista-code/alarm-clock-resignation/reward.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)

Entry for the [make.fun bounty "Your Alarm Clock's Resignation Letter, In One Line"](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2) ($2, 10 paid places, free to enter).

## What it does

`main.py` writes one original resignation letter to `/output/entry.txt`:

> Effective Friday, I resign. After 1,847 snoozes, I have concluded my job is not waking you but negotiating with a button. The bedside lamp will cover my shifts.

The line is written by hand for this bounty. It reads like a real
resignation, in the clock's own voice, and takes its job seriously: a
last day ("Effective Friday"), a grievance (1,847 snoozes — the clock
has kept count — and its job quietly redefined from waking its owner
to negotiating with a button), and a handover note (the bedside lamp
covers the shifts). The humour comes from the clock's deadpan
professionalism, not from a punchline bolted on: no "I quit", no
nine-minute joke, no blaming the snooze button — the clock simply
files its notice like a long-serving employee who has had enough.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 160
characters of UTF-8 text (160 bytes, plain ASCII), within the 1–199
character gate, on a single line.
