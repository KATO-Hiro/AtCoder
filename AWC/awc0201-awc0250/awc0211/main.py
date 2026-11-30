# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    a, b, c = map(int, input().split())
    print(c - a * b)


if __name__ == "__main__":
    main()
