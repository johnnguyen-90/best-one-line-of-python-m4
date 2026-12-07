# Best One Line of Python

[![Best One Line of Python](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/johnnguyen-90/best-one-line-of-python-m4/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/johnnguyen-90/best-one-line-of-python-m4/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) bounty on make.fun — one line of Python that surprises and does a real job.

## The one-liner (v2)

A working prime sieve — the Sieve of Eratosthenes as a single list
comprehension with a walrus binding. v1 computed a probability fact; v2 runs
a real algorithm a reader can reuse anywhere they need primes.

```python
print(p:=[x for x in range(2,100) if all(x%d for d in range(2,int(x**.5)+1))],len(p),'primes under 100')
```

It prints:

```
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97] 25 primes under 100
```

For each `x` from 2 to 99, keep it when no divisor `d` in `2..sqrt(x)`
divides it — that is the sieve, in one comprehension. The walrus binds the
list to `p` so the same line also reports its length. No import, no
randomness, no input, no network: the same list comes out every run, in a
blink. Round 2 result for v1 (birthday paradox): 767/1,898 — v2 swaps the
trivia fact for a reusable tool.

## How it is submitted

`main.py` verifies the line (parses as valid Python, 104 characters, runs
and prints the `25 primes under 100` it claims) and writes it to
`/output/entry.txt`, which is what the judge reads.
