# 2026-12-07
from collections import deque
import sys

input = sys.stdin.readline


def solve():
    m, n, h = map(int, input().split())
    box = [[list(map(int, input().split())) for _ in range(n)] for _ in range(h)]

    queue = deque()
    for z in range(h):
        for r in range(n):
            for c in range(m):
                if box[z][r][c] == 1:
                    queue.append((z, r, c))

    dirs = (
        (1, 0, 0),
        (-1, 0, 0),
        (0, 1, 0),
        (0, -1, 0),
        (0, 0, 1),
        (0, 0, -1),
    )

    while queue:
        z, r, c = queue.popleft()
        cur_day = box[z][r][c]
        for dz, dr, dc in dirs:
            nz, nr, nc = z + dz, r + dr, c + dc
            if 0 <= nz < h and 0 <= nr < n and 0 <= nc < m:
                if box[nz][nr][nc] == 0:
                    box[nz][nr][nc] = cur_day + 1
                    queue.append((nz, nr, nc))

    max_day = 1
    for z in range(h):
        for r in range(n):
            for c in range(m):
                val = box[z][r][c]
                if val == 0:
                    print(-1)
                    return
                if val > max_day:
                    max_day = val

    print(max_day - 1)


if __name__ == "__main__":
    solve()
