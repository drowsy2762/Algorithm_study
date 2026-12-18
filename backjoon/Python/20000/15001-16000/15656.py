# 2026-12-18
import sys

input = sys.stdin.readline


def solve():
    n, m = map(int, input().split())
    nums = sorted(map(int, input().split()))

    path = []
    out = []

    def backtrack():
        if len(path) == m:
            out.append(" ".join(map(str, path)))
            return

        for val in nums:
            path.append(val)
            backtrack()
            path.pop()

    backtrack()
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    solve()
