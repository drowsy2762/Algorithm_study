# 2026-11-30
import sys

input = sys.stdin.readline


def solve():
    n, m = map(int, input().split())
    graph = [[] for _ in range(n + 1)]
    for _ in range(m):
        a, b = map(int, input().split())
        graph[b].append(a)

    counts = [0] * (n + 1)
    max_cnt = 0

    for start in range(1, n + 1):
        if not graph[start]:
            counts[start] = 1
            if 1 > max_cnt:
                max_cnt = 1
            continue

        visited = [False] * (n + 1)
        visited[start] = True
        stack = [start]
        cnt = 1

        while stack:
            cur = stack.pop()
            for nxt in graph[cur]:
                if not visited[nxt]:
                    visited[nxt] = True
                    stack.append(nxt)
                    cnt += 1

        counts[start] = cnt
        if cnt > max_cnt:
            max_cnt = cnt

    result = [str(i) for i in range(1, n + 1) if counts[i] == max_cnt]
    print(" ".join(result))


if __name__ == "__main__":
    solve()
