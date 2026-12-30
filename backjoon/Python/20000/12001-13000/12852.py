# 2026-12-30
import sys

input = sys.stdin.readline


def solve() -> None:
    n = int(input().strip())
    dp = [0] * (n + 1)
    prev = [0] * (n + 1)

    for x in range(2, n + 1):
        best = dp[x - 1] + 1
        nxt = x - 1

        if x % 2 == 0 and dp[x // 2] + 1 < best:
            best = dp[x // 2] + 1
            nxt = x // 2

        if x % 3 == 0 and dp[x // 3] + 1 < best:
            best = dp[x // 3] + 1
            nxt = x // 3

        dp[x] = best
        prev[x] = nxt

    path = []
    cur = n
    while True:
        path.append(str(cur))
        if cur == 1:
            break
        cur = prev[cur]

    print(dp[n])
    print(" ".join(path))


if __name__ == "__main__":
    solve()
