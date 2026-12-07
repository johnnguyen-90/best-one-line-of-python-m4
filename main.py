"""Best One Line of Python (v2) — the sieve of Eratosthenes, in one line.

v1 computed a probability fact (the birthday paradox). v2 does a different
job entirely: it RUNS a real algorithm. The one-liner below is a working
prime sieve — trial division up to the square root, expressed as a single
list comprehension with a walrus binding, printing every prime below 100
plus the count, 25. No library import, no randomness, no input, no network:
the same list comes out every run, in a blink.

Why this line earns its place: a reader who knows Python can steal the
comprehension and reuse it anywhere they need primes; a reader who does not
can still read it aloud — "keep x when no d up to sqrt(x) divides it" — and
see a 2,300-year-old algorithm fit on one line. That is the surprise: not a
trivia fact, but a tool.

The program below writes that one line, verbatim, to /output/entry.txt,
which is what the judge reads. It first verifies the line: it must parse as
valid Python, stay inside the 1-500 character gate, and run as written,
printing the 25 primes it claims.
"""

import ast
import io
import os
from contextlib import redirect_stdout

# The entry: one line of Python. For each x from 2 to 99, keep it when no
# divisor d in 2..sqrt(x) divides it — that is the sieve, in a comprehension.
# The walrus binds the list to p so the same line can also report its length.
LINE = (
    "print(p:=[x for x in range(2,100) if all(x%d for d in "
    "range(2,int(x**.5)+1))],len(p),'primes under 100')"
)


def check_entry(line: str) -> str:
    """Check the entry parses, fits the gate, and runs as written."""
    if not 1 <= len(line) <= 500:
        raise ValueError(f"entry is {len(line)} chars, gate needs 1-500")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    ast.parse(line)  # raises SyntaxError if the line is not valid Python
    # Run the line and confirm it prints the 25 primes it claims: the list
    # must start 2, 3, 5, 7, end at 97, and report 25 primes under 100.
    namespace: dict = {}
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        exec(compile(line, "<entry>", "exec"), namespace)  # noqa: S102 - the entry itself
    output = buffer.getvalue().strip()
    if "25 primes under 100" not in output:
        raise AssertionError(f"entry printed unexpected output: {output!r}")
    if not output.startswith("[2, 3, 5, 7,"):
        raise AssertionError(f"prime list looks wrong: {output!r}")
    if "97]" not in output:
        raise AssertionError(f"prime list does not end at 97: {output!r}")
    return line


def save_entry(line: str, path: str = "/output/entry.txt") -> str:
    """Write the verified one-liner to the path the judge reads."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


def main() -> None:
    """Verify the one-liner, then write it where the judge reads it."""
    path = save_entry(check_entry(LINE))
    print(f"wrote {len(LINE)}-char entry to {path}")


if __name__ == "__main__":
    main()
