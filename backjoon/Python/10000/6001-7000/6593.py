# 2026-12-09
from collections import deque
import sys

input = sys.stdin.readline


def escape_sangbeom(l: int, r: int, c: int, building: list[list[str]]) -> str:
    visited = [[[-1] * c for _ in range(r)] for _ in range(l)]
    queue = deque()
    target = None

    for z in range(l):
        for row in range(r):
            for col in range(c):
                ch = building[z][row][col]
                if ch == "S":
                    visited[z][row][col] = 0
                    queue.append((z, row, col))
                elif ch == "E":
                    target = (z, row, col)

    dirs = (
        (1, 0, 0),
        (-1, 0, 0),
        (0, 1, 0),
        (0, -1, 0),
        (0, 0, 1),
        (0, 0, -1),
    )

    while queue:
        z, row, col = queue.popleft()
        cur_t = visited[z][row][col]

        if (z, row, col) == target:
            return f"Escaped in {cur_t} minute(s)."

        for dz, dr, dc in dirs:
            nz, nr, nc = z + dz, row + dr, col + dc
            if 0 <= nz < l and 0 <= nr < r and 0 <= nc < c:
                if visited[nz][nr][nc] == -1 and building[nz][nr][nc] != "#":
                    visited[nz][nr][nc] = cur_t + 1
                    queue.append((nz, nr, nc))

    return "Trapped!"


def solve():
    outputs = []
    while True:
        line = input().strip()
        if not line:
            continue
        l, r, c = map(int, line.split())
        if l == 0 and r == 0 and c == 0:
            break

        building = []
        for _ in range(l):
            floor = [input().strip() for _ in range(r)]
            building.append(floor)
            _ = input()

        outputs.append(escape_sangbeom(l, r, c, building))

    print("\n".join(outputs))


if __name__ == "__main__":
    solve()
