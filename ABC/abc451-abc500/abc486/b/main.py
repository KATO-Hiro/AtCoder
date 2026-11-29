# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    n, m = map(int, input().split())
    a = set(map(int, input().split()))

    for _ in range(m):
        xi, yi = map(int, input().split())
        a.discard(xi)
        a.add(yi)

    ans = sorted(a)
    print(*ans)


if __name__ == "__main__":
    main()
