# BUILD_LOG.md

## 2026-12-07 — fresh rebuild (maze generator + solver one-liner)

- Wrote `main.py` fresh: it holds the one-liner, validates it in a
  subprocess, and writes it to `/output/entry.txt` only if the gate
  passes.
- First draft used `while` loops after semicolons; Python rejects
  compound statements after `;`, so the design was reworked into a
  genuine single-expression program: recursive lambdas for the carve
  and the solve, list comprehensions for the side effects.
- Second draft used a walrus in a comprehension iterable; Python
  forbids that, so the neighbour list moved into a small helper
  lambda (`U`) and `random.sample` shuffles a fresh copy of it.
- Third draft passed everything.

## Self-check results (final run)

- `python3 main.py` printed `self-check passed`, exit code 0.
- Maze: 19 rows x 29 cols, 14 x 9 cells, seed 20261207.
- Solution path length: 121 `.` characters.
- Independent verification: two runs byte-identical; all 126 cells
  reachable; open-character count equals 2*cells - 1 (perfect maze);
  the `.`/`S`/`E` marks form a single connected chain from the
  entrance to the exit.
- `/output/entry.txt` confirmed to hold exactly the one-liner plus a
  trailing newline (927 bytes), mode 0644.
