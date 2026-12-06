"""Best One Line of Python — the birthday paradox, computed exactly.

The entry is a single line of Python that does a real job: it computes the
exact probability that two people in a room of 23 share a birthday. Most
people guess a few percent; the true answer is just over one half, which is
why the paradox has surprised readers for a century. The line is fully
deterministic (no randomness, no input, no network) and runs in a blink.

The program below writes that one line, verbatim, to /output/entry.txt,
which is what the judge reads. It first verifies the line: it must parse as
valid Python, stay inside the 1-500 character gate, and run as written,
printing the 50.7% result it claims.
"""

import ast
import io
import os
from contextlib import redirect_stdout

# The entry: one line of Python. The product over (365-i)/365 for i in
# 0..22 is the chance all 23 birthdays differ; one minus that is the chance
# at least two coincide. math.prod (3.8+) multiplies the generator exactly.
LINE = (
    "print(f\"In a room of 23 people, the chance two share a birthday is "
    "{100*(1-__import__('math').prod((365-i)/365 for i in range(23))):.1f}%\")"
)


def verify_line(line: str) -> str:
    """Check the entry parses, fits the gate, and runs as written."""
    if not 1 <= len(line) <= 500:
        raise ValueError(f"entry is {len(line)} chars, gate needs 1-500")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    ast.parse(line)  # raises SyntaxError if the line is not valid Python
    # Run the line and confirm it prints the answer it claims: 50.7%.
    namespace: dict = {}
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        exec(compile(line, "<entry>", "exec"), namespace)  # noqa: S102 - the entry itself
    output = buffer.getvalue().strip()
    if "50.7%" not in output:
        raise AssertionError(f"entry printed unexpected output: {output!r}")
    return line


def write_entry(line: str, path: str = "/output/entry.txt") -> str:
    """Write the verified one-liner to the path the judge reads."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


def main() -> None:
    """Verify the one-liner, then write it where the judge reads it."""
    path = write_entry(verify_line(LINE))
    print(f"wrote {len(LINE)}-char entry to {path}")


if __name__ == "__main__":
    main()
