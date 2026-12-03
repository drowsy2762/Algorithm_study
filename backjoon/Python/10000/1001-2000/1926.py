# 2026-12-03
from collections import deque
import sys

input = sys.stdin.readline


def solve():
    n, m = map(int, input().split())
    grid = [list(map(int, input().split())) for _ in range(n)]
    visited = [[False] * m for _ in range(n)]
    dr, dc = [1, 0, -1, 0], [0, 1, 0, -1]

    picture_count = 0
    max_area = 0

    for r in range(n):
        for c in range(m):
            if grid[r][c] == 1 and not visited[r][c]:
                picture_count += 1
                visited[r][c] = True
                queue = deque([(r, c)])
                area = 1

                while queue:
                    cr, cc = queue.popleft()
                    for i in range(4):
                        nr, nc = cr + dr[i], cc + dc[i]
                        if 0 <= nr < n and 0 <= nc < m:
                            if grid[nr][nc] == 1 and not visited[nr][nc]:
                                visited[nr][nc] = True
                                queue.append((nr, nc))
                                area += 1

                if area > max_area:
                    max_area = area

    print(picture_count)
    print(max_area)


if __name__ == "__main__":
    solve()
