# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    a, s = map(int, input().split())

    if s >= 80:
        print(0)
    elif 60 <= s <= 79:
        print(a // 2)
    else:
        print(a)


if __name__ == "__main__":
    main()
