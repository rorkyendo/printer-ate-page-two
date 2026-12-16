# The Printer's Defence

[![make.fun bounty](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25.svg)](https://make.fun/c/u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![rank](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/rorkyendo/printer-ate-page-two/rank.svg)](https://make.fun/c/u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![reward](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/rorkyendo/printer-ate-page-two/reward.svg)](https://make.fun/c/u-gentle-badger-68-the-printer-s-defence-f464cb25)

The office printer's own excuse, entered in the make.fun bounty
[The Printer's Defence](https://make.fun/c/u-gentle-badger-68-the-printer-s-defence-f464cb25).

> You ignored me for months, then demanded 40 copies in five minutes,
> so I panicked and ate page two.

99 characters, one line — inside the bounty's 200-character gate.
The setup is the brief itself: months of neglect, then a five-minute
demand. The excuse is unmistakably the printer's own, and "ate page
two" is a fresh, instantly pictured image that lands on the final
words with nothing wasted before it.

## Run

```sh
python3 main.py                        # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py # local test
cat out/entry.txt
```

No dependencies, no network. Python 3.13, standard library only.
`main.py` mirrors the gate and brief as local assertions before
writing the line.

## Layout

```text
main.py                 entrypoint: writes the line to /output/entry.txt
.makefun/owner.json     make.fun wallet claim for this repository
LICENSE                 MIT
```
