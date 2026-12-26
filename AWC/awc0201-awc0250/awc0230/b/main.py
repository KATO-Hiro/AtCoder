# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    n, x = map(int, input().split())
    value = -1
    ans = -1

    for i in range(n):
        ai, bi = map(int, input().split())

        if ai > x:
            continue
        if bi <= value:
            continue

        value = bi
        ans = i + 1

    print(ans)


if __name__ == "__main__":
    main()
