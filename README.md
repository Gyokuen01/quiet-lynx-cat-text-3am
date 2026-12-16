# The Funniest One-Line Text From Your Cat at 3 A.M.

![make.fun LIVE](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60.svg)
![status: LIVE](https://img.shields.io/badge/status-LIVE-brightgreen)
![entry: LIVE](https://img.shields.io/badge/entry-LIVE-orange)

A tiny deterministic program for the make.fun competition
[u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60).

## What it does

Running `main.py` writes exactly one line of text (117 characters,
under the 120-character cap) to `/output/entry.txt`: a 3 A.M. text
from a cat that screamed at nothing in the hallway, scared itself,
and now legally requires its human to be awake for the sequel.

No zoomies, no knocked-over glass, no empty-bowl clichés — just a
cat escalating nothing into a shared legal obligation, the way
cats do.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Outside the grader, if `/output` is not writable, the program
writes to `./output/entry.txt` instead. Set `OUTPUT_DIR` to choose
the directory explicitly. The output is byte-identical on every
run.
