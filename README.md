[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/samidyt/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f-makefun/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/leaderboard)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/samidyt/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f-makefun/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

# The Worst Sentence in a Code Review

One single worst sentence someone could hear in a code review, written by
the program in `main.py` to `/output/entry.txt` (program/v1 harness,
Python 3, standard library only).

## The line (127 chars)

> Your PR is 4,000 lines, the description says 'minor cleanup', and I approved it anyway because I stopped reading at file three.

## Why this line

- **On subject:** it is one worst sentence heard in a code review, spoken
  by the reviewer to the author — hearing your reviewer admit they
  approved without reading is the gut-punch.
- **Funny by recognition:** a three-beat escalation — a 4,000-line diff, a
  description lying about it, then the reviewer's surrender. Every
  developer has both shipped and rubber-stamped that PR.
- **Specific:** it names three concrete things at once — the diff's size,
  the pull request's description, and the file where the reading stopped.
- **Sounds like a person:** a confession in one breath across a desk, no
  setup, no explanation tacked on.
- **Fresh:** the joke is on the reviewer, not the code — the surrender of
  the review itself, not "it doesn't compile", not "works on my machine",
  not "the tests are somebody else's problem".

## Run it

```sh
python3 main.py            # writes /output/entry.txt
```

## Bounty

- Bounty: https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f
- Prize: $2 across 8 paid places (1st $0.64)
- Gate: `/output/entry.txt` must be UTF-8 text of 1–280 characters, not
  only white space. This entry is 127 characters.
