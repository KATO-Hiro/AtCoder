# -*- coding: utf-8 -*-


def main():
    import sys
    from collections import deque

    input = sys.stdin.readline

    n, x = map(int, input().split())
    s = input().rstrip()
    d = deque(range(1, n + 1))
    ans = 0

    for i, si in enumerate(s, 1):
        if len(d) == 0:
            break

        if si == "L":
            di = d.popleft()
        else:
            di = d.pop()

        if di == x:
            ans = i
            break

    print(ans)


if __name__ == "__main__":
    main()
