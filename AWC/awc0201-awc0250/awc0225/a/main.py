# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    n, m = map(int, input().split())
    print(max(n - m, 0))


if __name__ == "__main__":
    main()
