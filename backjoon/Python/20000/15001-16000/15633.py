# 2026-12-22
import sys

input = sys.stdin.readline


def solve():
    n, m = map(int, input().split())
    nums = sorted(map(int, input().split()))

    used = [False] * n
    path = []
    out = []

    def backtrack():
        if len(path) == m:
            out.append(" ".join(map(str, path)))
            return

        prev = -1
        for i in range(n):
            if not used[i] and nums[i] != prev:
                used[i] = True
                path.append(nums[i])
                prev = nums[i]
                backtrack()
                path.pop()
                used[i] = False

    backtrack()
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    solve()
