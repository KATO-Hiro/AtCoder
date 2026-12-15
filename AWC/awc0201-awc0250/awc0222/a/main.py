# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    n = int(input())
    a = list(map(int, input().split()))
    t_count = a.count(1)
    a_count = n - t_count

    if t_count > a_count:
        print("Takahashi")
    elif t_count < a_count:
        print("Aoki")
    else:
        print("Draw")


if __name__ == "__main__":
    main()
