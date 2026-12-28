# 2026-12-28
import sys

input = sys.stdin.readline


def solve():
    n, m = map(int, input().split())

    group_to_members: dict[str, list[str]] = {}
    member_to_group: dict[str, str] = {}

    for _ in range(n):
        group_name = input().strip()
        k = int(input().strip())
        members = [input().strip() for _ in range(k)]
        members.sort()

        group_to_members[group_name] = members
        for member in members:
            member_to_group[member] = group_name

    out: list[str] = []
    for _ in range(m):
        query = input().strip()
        quiz_type = int(input().strip())

        if quiz_type == 0:
            out.extend(group_to_members[query])
        else:
            out.append(member_to_group[query])

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    solve()
