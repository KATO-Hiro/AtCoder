# -*- coding: utf-8 -*-


def main():
    import sys
    from itertools import pairwise

    input = sys.stdin.readline

    l = set(input().rstrip())
    s = input().rstrip()
    t = []

    for si in s:
        if si in l:
            t.append("left")
        else:
            t.append("right")

    ans = 0

    for first, second in pairwise(t):
        if first == second:
            continue

        ans += 1

    print(ans)


if __name__ == "__main__":
    main()
