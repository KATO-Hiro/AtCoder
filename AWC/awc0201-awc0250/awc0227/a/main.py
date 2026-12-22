# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    l, r, d = map(int, input().split())

    if l <= d <= r:
        print("Yes")
    else:
        print("No")


if __name__ == "__main__":
    main()
