# 2026-12-16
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

        for i in range(n):
            if not used[i]:
                used[i] = True
                path.append(nums[i])
                backtrack()
                path.pop()
                used[i] = False

    backtrack()
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    solve()
