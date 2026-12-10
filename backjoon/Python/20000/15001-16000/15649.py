# 2026-12-10

import sys

input = sys.stdin.readline


def solve():
    n, m = map(int, input().split())
    used = [False] * (n + 1)
    path: list[int] = []
    out: list[str] = []

    def backtrack() -> None:
        if len(path) == m:
            out.append(" ".join(map(str, path)))
            return

        for num in range(1, n + 1):
            if not used[num]:
                used[num] = True
                path.append(num)
                backtrack()
                path.pop()
                used[num] = False

    backtrack()
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    solve()
