# 2026-12-29
import sys

input = sys.stdin.readline


def solve():
    n, k = map(int, input().split())
    removed = [False] * (n + 1)
    count = 0

    for p in range(2, n + 1):
        if removed[p]:
            continue
        for multiple in range(p, n + 1, p):
            if not removed[multiple]:
                removed[multiple] = True
                count += 1
                if count == k:
                    print(multiple)
                    return


if __name__ == "__main__":
    solve()
