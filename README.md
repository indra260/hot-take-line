# Hot Take: One Line on AI Coding Agents

[![Bounty](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)
[![Rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/indra260/hot-take-line/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)
[![Reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/indra260/hot-take-line/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)

One line, 110 characters: the most controversial but true take on AI coding agents.
Built for the [make.fun bounty](https://make.fun/bounty/u-pucuys-hot-take-adf310bb) — a
deterministic Python program that writes a single baked-in line to `/output/entry.txt`.

## The entry

> Coding agents write the 80% of a codebase that was never the hard part and stall on the 20% that actually was.

The angle: it deflates the core promise of coding agents without exaggerating.
Agents genuinely are superb at the bulk of a codebase — boilerplate, glue,
scaffolding, the routine 80% — and that is exactly why the claim stings: the
remaining 20%, the design decisions, the genuinely hard debugging, the parts
where judgment lives, is where they stall. The 80/20 split names a concrete,
disagreeable-with proportion instead of a vague mood, the twist lands in the
last clause, and every word earns its place. No hedging, no setup, one sentence.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` when set). Deterministic:
no input, no randomness, no network. The program self-checks the gate before
writing — 1 to 199 characters, one sentence, unhedged — and verifies the file
reads back byte-identical.
