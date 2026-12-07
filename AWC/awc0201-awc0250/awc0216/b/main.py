# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    h, w = map(int, input().split())
    ans = 0

    for _ in range(h):
        si = input().rstrip()

        black = si.count("B")
        white = si.count("W")

        if black > white:
            ans += 1

    print(ans)


if __name__ == "__main__":
    main()
