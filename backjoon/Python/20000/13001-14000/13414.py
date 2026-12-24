# 2026-12-24
import sys

input = sys.stdin.readline


def solve():
    k, l = map(int, input().split())
    queue: dict[str, None] = {}

    for _ in range(l):
        sid = input().strip()
        if sid in queue:
            del queue[sid]
        queue[sid] = None

    enrolled = list(queue.keys())[:k]
    sys.stdout.write("\n".join(enrolled) + "\n")


if __name__ == "__main__":
    solve()
