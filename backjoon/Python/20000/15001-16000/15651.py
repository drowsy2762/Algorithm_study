# 2026-12-14
import sys

input = sys.stdin.readline


def solve():
    n, m = map(int, input().split())
    path = []
    out = []

    def backtrack():
        if len(path) == m:
            out.append(" ".join(map(str, path)))
            return

        for num in range(1, n + 1):
            path.append(num)
            backtrack()
            path.pop()

    backtrack()
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    solve()
