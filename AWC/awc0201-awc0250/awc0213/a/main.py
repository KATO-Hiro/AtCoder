# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    n, t = map(int, input().split())

    for _ in range(n):
        di, ei = map(int, input().split())

        if di > t * ei:
            print("No")
            exit()

    print("Yes")


if __name__ == "__main__":
    main()
