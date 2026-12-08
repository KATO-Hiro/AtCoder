# -*- coding: utf-8 -*-


def main():
    import sys
    from itertools import accumulate

    input = sys.stdin.readline

    n = int(input())
    s = list(map(int, input().split()))
    acc = list(accumulate(s))
    candidate = min(acc)
    ans = 1

    if candidate < 0:
        ans = abs(candidate) + 1

    print(ans)


if __name__ == "__main__":
    main()
