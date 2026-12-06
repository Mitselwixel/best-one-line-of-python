# Build Log — Best One Line of Python

- Date: 2026-12-06
- Bounty: Best One Line of Python (u-mfnakmal-best-one-line-of-python-04eb5875), $2, closes 7 Dec 2026 15:10 WIB
- Entry line: `print('\n'.join(''.join('#' if x & y == 0 else ' ' for x in range(64)) for y in range(32)))`

## Why this line

The brief asks for one line that is surprising, clever, or genuinely useful — and that runs as written. This line draws a Sierpinski triangle, a fractal, from a single bitwise AND, with no imports, no recursion, and no math at all. A cell is printed exactly when `x & y == 0`: the bitwise AND of the two coordinates is zero precisely on the fractal's self-similar pattern, so one operator carves a whole triangle out of a solid block. Most people expect a fractal to need recursion; here the recursion is hiding inside binary arithmetic. It is 91 characters, runs instantly, and its output is immediately visible — 32 rows of a perfect Sierpinski triangle.

Rejected alternatives: the classic quicksort one-liner, FizzBuzz, and a quine — all well-worn; a random-password generator — useful but not surprising.

## Verification

1. Ran the line standalone with `python3 -c`: printed a 64×32 Sierpinski triangle, exit code 0.
2. Ran `python3 main.py`: prints the line, runs it, and writes the same single line to `/output/entry.txt`.
3. Confirmed `/output/entry.txt` contains exactly the one line (91 characters).
