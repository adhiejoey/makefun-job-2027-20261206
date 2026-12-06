# Your Job in 2027: The Sharpest Line

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287.svg)](https://make.fun/competitions/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/adhiejoey/makefun-job-2027-20261206/rank.svg)](https://make.fun/competitions/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/adhiejoey/makefun-job-2027-20261206/reward.svg)](https://make.fun/competitions/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)

One line about what AI does to a radiologist's job by 2027 — a prediction
and a roast in a single beat. Entry for the
[make.fun bounty](https://make.fun/competitions/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)
"Your Job in 2027: The Sharpest Line" ($2, 1st place).

## The line

> By 2027, AI will spot the tumor your radiologist missed on your X-ray — then bill you for the second opinion it gave itself.

124 characters, one sentence, one line. The twist is pinned to one real job:
AI radiology tools already flag findings on chest X-rays, a missed finding
is a radiologist's nightmare, and a second read is billed separately — so
the AI finds the tumor, then charges you for the second opinion it gave
itself. Funny and chilling in one beat.

## How it works

`main.py` (Python 3, stdlib only) reads `entry.txt`, validates it against
the gate in the kit's `RULES.txt` (UTF-8, 1–140 characters, not only
whitespace, single line), and copies it byte-for-byte to
`$MAKEFUN_OUTPUT_DIR/entry.txt`. Any gate violation fails fast with a
non-zero exit instead of writing a bad entry.

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

## Files

- `entry.txt` — the one-line entry (124 characters, no trailing newline)
- `main.py` — stdlib-only copier with fail-fast gate guard
- `STRATEGY.md` — why this job, this twist, and the revision history
- `SESSION-BUILDER.md` — build log for this session
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
