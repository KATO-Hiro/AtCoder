# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    n, k = map(int, input().split())
    s = input().rstrip()

    if s.count("7") >= k:
        print("Yes")
    else:
        print("No")


if __name__ == "__main__":
    main()
