# 2026-12-05
from collections import deque
import sys

input = sys.stdin.readline


def count_safe_regions(h: int, n: int, grid: list[list[int]], max_h: int) -> int:
    if h >= max_h:
        return 0

    visited = [[False] * n for _ in range(n)]
    dirs = ((-1, 0), (1, 0), (0, -1), (0, 1))
    count = 0

    for r in range(n):
        for c in range(n):
            if grid[r][c] > h and not visited[r][c]:
                count += 1
                visited[r][c] = True
                queue = deque([(r, c)])

                while queue:
                    cr, cc = queue.popleft()
                    for dr, dc in dirs:
                        nr, nc = cr + dr, cc + dc
                        if 0 <= nr < n and 0 <= nc < n:
                            if grid[nr][nc] > h and not visited[nr][nc]:
                                visited[nr][nc] = True
                                queue.append((nr, nc))

    return count


def solve():
    n = int(input().strip())
    grid = [list(map(int, input().split())) for _ in range(n)]

    max_h = max(max(row) for row in grid)
    ans = 1

    for h in range(max_h):
        cur_count = count_safe_regions(h, n, grid, max_h)
        if cur_count > ans:
            ans = cur_count

    print(ans)


if __name__ == "__main__":
    solve()
