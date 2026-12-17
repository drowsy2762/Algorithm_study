# 2026-12-17
import sys

input = sys.stdin.readline


def solve():
    n, m = map(int, input().split())
    nums = sorted(map(int, input().split()))

    path = []
    out = []

    def backtrack(start):
        if len(path) == m:
            out.append(" ".join(map(str, path)))
            return

        for i in range(start, n):
            path.append(nums[i])
            backtrack(i + 1)
            path.pop()

    backtrack(0)
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    solve()
