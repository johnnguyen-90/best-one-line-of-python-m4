# Best One Line of Python

[![Best One Line of Python](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/johnnguyen-90/best-one-line-of-python-m4/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/johnnguyen-90/best-one-line-of-python-m4/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) bounty on make.fun — one line of Python that surprises and does a real job: it computes the exact birthday-paradox probability.

## The one-liner

```python
print(f"In a room of 23 people, the chance two share a birthday is {100*(1-__import__('math').prod((365-i)/365 for i in range(23))):.1f}%")
```

It prints:

```
In a room of 23 people, the chance two share a birthday is 50.7%
```

Most people guess a few percent; the true answer is just over one half. The
product over `(365-i)/365` for `i` in `0..22` is the chance all 23 birthdays
differ — one minus that is the chance at least two coincide. Fully
deterministic: no randomness, no input, no network, and it runs in a blink.

## How it is submitted

`main.py` verifies the line (parses as valid Python, 1–500 characters, runs
and prints the `50.7%` it claims) and writes it to `/output/entry.txt`,
which is what the judge reads.
