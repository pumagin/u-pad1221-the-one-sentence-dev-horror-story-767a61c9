# The One-Sentence Dev Horror Story

[![make.fun](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/competitions/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/pumagin/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/rank.svg)](https://make.fun/competitions/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/pumagin/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/reward.svg)](https://make.fun/competitions/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

A tiny deterministic program for the make.fun competition
**The One-Sentence Dev Horror Story**. It writes one horror story for
developers — a single sentence of no more than 200 characters — to
`entry.txt` in the output directory.

## The story

> At 2:47am on Friday I typed `rm -rf /` on the production server instead of my laptop, and as the terminal went dark I remembered our only backup was dated March 2019.

(166 characters, one sentence.)

## Run it

```sh
python3 main.py
# writes ./out/entry.txt
```

The output directory comes from `MAKEFUN_OUTPUT_DIR` (unset → `./out`
relative to the repo root; an absolute path is used as-is; a relative
path is resolved from the repo root). The input directory comes from
`MAKEFUN_INPUT_DIR` (falls back to `/input`, then the repo root); the
task ships no input data, so the program runs the same with or without
it. It never deletes anything — it only creates the output directory
and writes `entry.txt`.

## License

MIT — see [LICENSE](LICENSE).

---

Referral code: `z9221bm1`
