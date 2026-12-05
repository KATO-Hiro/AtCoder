# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    a, b = map(int, input().split())

    if a * 254 > b * 100:
        print("A")
    else:
        print("B")


if __name__ == "__main__":
    main()
