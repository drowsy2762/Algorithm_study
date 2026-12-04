# 2026-12-04
from collections import deque
import sys

input = sys.stdin.readline


def solve():
    f, s, g, u, d = map(int, input().split())

    if s == g:
        print(0)
        return

    visited = [-1] * (f + 1)
    visited[s] = 0
    queue = deque([s])

    while queue:
        cur = queue.popleft()
        if cur == g:
            print(visited[cur])
            return

        if u > 0:
            up = cur + u
            if up <= f and visited[up] == -1:
                visited[up] = visited[cur] + 1
                queue.append(up)

        if d > 0:
            down = cur - d
            if down >= 1 and visited[down] == -1:
                visited[down] = visited[cur] + 1
                queue.append(down)

    print("use the stairs")


if __name__ == "__main__":
    solve()
