# Your Alarm Clock's Resignation Letter, In One Line

[![make.fun](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![rank](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/toirant/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/rank.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![reward](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/toirant/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/reward.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)

Entry for the [make.fun bounty](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
**"Your Alarm Clock's Resignation Letter, In One Line"** ($2 pot, top 10
share; 1st $0.62). Deadline: 6 December 2026, 15:50 UTC.

## The line

> I hereby resign, effective 5 a.m. Monday: after 1,642 snoozes I am
> handing my duties to the sun, which at least rises when it says it will.

139 characters. A grievance (1,642 snoozes), a last day (effective 5 a.m.
Monday) and a handover note (duties pass to the sun), in the clock's own
voice — a clock that takes its job entirely seriously.

## How it works

`main.py` (Python 3, standard library only) writes the letter to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), checks it against
the gate (1–199 characters, not only whitespace) and reads it back to
confirm the file on disk is exactly the letter. No network, no
randomness, no clock — every run produces the same bytes.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
