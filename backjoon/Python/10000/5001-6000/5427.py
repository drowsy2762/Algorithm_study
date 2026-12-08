# 2026-12-08
from collections import deque
import sys

input = sys.stdin.readline


def escape_building(w: int, h: int, grid: list[str]) -> str:
    fire_time = [[-1] * w for _ in range(h)]
    sang_time = [[-1] * w for _ in range(h)]

    fire_q = deque()
    sang_q = deque()

    for r in range(h):
        for c in range(w):
            ch = grid[r][c]
            if ch == "*":
                fire_time[r][c] = 0
                fire_q.append((r, c))
            elif ch == "@":
                sang_time[r][c] = 0
                sang_q.append((r, c))

    dirs = ((-1, 0), (1, 0), (0, -1), (0, 1))

    while fire_q:
        r, c = fire_q.popleft()
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if 0 <= nr < h and 0 <= nc < w:
                if grid[nr][nc] != "#" and fire_time[nr][nc] == -1:
                    fire_time[nr][nc] = fire_time[r][c] + 1
                    fire_q.append((nr, nc))

    while sang_q:
        r, c = sang_q.popleft()
        cur_t = sang_time[r][c]

        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            next_t = cur_t + 1

            if nr < 0 or nr >= h or nc < 0 or nc >= w:
                return str(next_t)

            if grid[nr][nc] == "." and sang_time[nr][nc] == -1:
                if fire_time[nr][nc] == -1 or next_t < fire_time[nr][nc]:
                    sang_time[nr][nc] = next_t
                    sang_q.append((nr, nc))

    return "IMPOSSIBLE"


def solve():
    t = int(input().strip())
    out = []
    for _ in range(t):
        w, h = map(int, input().split())
        grid = [input().strip() for _ in range(h)]
        out.append(escape_building(w, h, grid))
    print("\n".join(out))


if __name__ == "__main__":
    solve()
