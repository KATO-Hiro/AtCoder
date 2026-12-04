# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    n, d, l, r = map(int, input().split())

    def f(x, y):
        return l * x <= d * y <= r * x

    ans = 0

    for _ in range(n):
        xi, yi = map(int, input().split())

        if not f(xi, yi):
            continue

        ans += 1

    print(ans)


if __name__ == "__main__":
    main()
