# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    s = list(set(list(input().rstrip())))
    print("".join(s))


if __name__ == "__main__":
    main()
