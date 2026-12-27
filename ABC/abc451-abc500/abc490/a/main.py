# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    a, b, x, y = map(int, input().split())
    print(a * x + b * y)


if __name__ == "__main__":
    main()
