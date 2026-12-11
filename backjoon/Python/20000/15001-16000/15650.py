# 2026-12-11
import sys

input = sys.stdin.readline


def solve():
    n, m = map(int, input().split())
    path = []
    out = []

    def backtrack(start):
        if len(path) == m:
            out.append(" ".join(map(str, path)))
            return

        for num in range(start, n + 1):
            path.append(num)
            backtrack(num + 1)
            path.pop()

    backtrack(1)
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    solve()
