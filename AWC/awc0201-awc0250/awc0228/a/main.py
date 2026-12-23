# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    n = int(input())
    s = input().rstrip()
    maru = s.count("o")
    batsu = n - maru
    print(maru - batsu)


if __name__ == "__main__":
    main()
