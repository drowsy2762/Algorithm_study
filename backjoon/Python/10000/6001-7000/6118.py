# 2026-12-02
from collections import deque
import sys

input = sys.stdin.readline


def solve():
    n, m = map(int, input().split())
    graph = [[] for _ in range(n + 1)]

    for _ in range(m):
        a, b = map(int, input().split())
        graph[a].append(b)
        graph[b].append(a)

    dist = [-1] * (n + 1)
    dist[1] = 0
    queue = deque([1])

    while queue:
        cur = queue.popleft()
        for nxt in graph[cur]:
            if dist[nxt] == -1:
                dist[nxt] = dist[cur] + 1
                queue.append(nxt)

    max_dist = max(dist[1:])
    farthest_barns = [i for i in range(1, n + 1) if dist[i] == max_dist]

    print(farthest_barns[0], max_dist, len(farthest_barns))


if __name__ == "__main__":
    solve()
