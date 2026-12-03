# Apakah semua air sama?

[![make.fun · u-coral-stork-91-apakah-semua-air-sama-09b3382a](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![rank](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/fouroneadoa/u-coral-stork-91-apakah-semua-air-sama-09b3382a/rank.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![reward](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/fouroneadoa/u-coral-stork-91-apakah-semua-air-sama-09b3382a/reward.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)

Entry for the make.fun bounty
[Apakah semua air sama?](https://make.fun/c/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
($2, winner-take-all, deadline 21:05 Bangkok 03/12/2026).

## The entry

`main.py` (Python stdlib only) writes exactly one line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `$OUT_DIR`):

```
Tidak: air aki buat aki mobil, air mineral buat tenggorokanmu — sama-sama bening, salah minum masuk UGD.
```

104 characters, a single line, UTF-8, no trailing newline — under the
140-character gate in the kit's RULES.txt (verified by code, not by eye).

## Why this line

Two waters that look identical and do the opposite job: battery water
for the car battery, mineral water for your throat — drink the wrong
one and you end up in the emergency room. Two concrete anchors
(air aki, air mineral), three beats (aki mobil / tenggorokanmu /
salah minum masuk UGD), and the final clause is the punch: it reframes
the bounty's own premise ("Semua air terlihat sama") — looking the
same is exactly the trap. The field is saturated with H2O, air mata,
and galon-vs-keran; nobody uses battery water. See `CANDIDATES.md`
for the four drafted lines and the duel that picked this one.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

Run twice and compare: both runs write byte-identical output.
