#!/usr/bin/env python3
"""Best One Line of Python — a maze generator + solver in one line.

The one-liner below builds a perfect maze with a recursive depth-first
carve, solves it with a recursive depth-first search, and prints it as text.
This program validates the one-liner (runs it twice, checks the printed
maze carries entrance/exit/solution markers and is byte-identical across
runs) and, only when every check passes, writes it to /output/entry.txt.
"""

import subprocess
import sys

ONE_LINER = r"""import random;random.seed(20261207);W=14;H=9;G=[['#']*(2*W+1) for _ in range(2*H+1)];V={(0,0)};Z=set();P=[];U=lambda x,y:[(x+a,y+b)for a,b in((1,0),(-1,0),(0,1),(0,-1))if 0<=x+a<W and 0<=y+b<H and(x+a,y+b)not in V];G[1][1]=' ';(lambda r:r(r,0,0))(lambda s,x,y:[(V.add((nx,ny)),G[2*y+1+ny-y].__setitem__(2*x+1+nx-x,' '),G[2*ny+1].__setitem__(2*nx+1,' '),s(s,nx,ny))for nx,ny in random.sample(U(x,y),len(U(x,y)))if(nx,ny)not in V]);(lambda f:f(f,0,0))(lambda s,x,y:Z.add((x,y))or((x,y)==(W-1,H-1)and P.append((x,y))is None or any(s(s,nx,ny)and P.append((x,y))is None for nx,ny in[(x+a,y+b)for a,b in((1,0),(-1,0),(0,1),(0,-1))if 0<=x+a<W and 0<=y+b<H and(x+a,y+b)not in Z and G[2*y+1+b][2*x+1+a]==' '])));[G[2*cy+1].__setitem__(2*cx+1,'.')for cx,cy in P];[G[cy1+1+cy2].__setitem__(cx1+1+cx2,'.')for(cx1,cy1),(cx2,cy2)in zip(P,P[1:])];G[1].__setitem__(1,'S');G[2*H-1].__setitem__(2*W-1,'E');print('\n'.join(''.join(r)for r in G))"""


def run_one_liner():
    """Run the one-liner in a fresh interpreter and return the result."""
    return subprocess.run(
        [sys.executable, "-c", ONE_LINER],
        capture_output=True,
        text=True,
    )


def main():
    if "\n" in ONE_LINER or "\r" in ONE_LINER:
        print("FAIL: one-liner is not a single line")
        return 1

    first = run_one_liner()
    if first.returncode != 0:
        print("FAIL: one-liner exited non-zero")
        print(first.stderr)
        return 1
    output = first.stdout
    if not output.strip():
        print("FAIL: one-liner printed nothing")
        return 1
    for marker, name in (("S", "entrance"), ("E", "exit"), (".", "solution path")):
        if marker not in output:
            print(f"FAIL: maze is missing the {name} marker {marker!r}")
            return 1

    second = run_one_liner()
    if second.returncode != 0:
        print("FAIL: second run exited non-zero")
        print(second.stderr)
        return 1
    if second.stdout != output:
        print("FAIL: output differs between runs (not deterministic)")
        return 1

    rows = output.splitlines()
    print("self-check passed")
    print(f"maze: {len(rows)} rows x {len(rows[0])} cols, "
          f"solution path length {output.count('.')}")
    try:
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ONE_LINER + "\n")
    except OSError as exc:
        print(f"note: /output/entry.txt not written here ({exc}); "
              "validation above still passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
