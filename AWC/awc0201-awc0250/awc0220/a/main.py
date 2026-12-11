# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    n = int(input())
    s = input().rstrip()
    count = 0

    for si in s:
        if si == "U":
            count += 1
        else:
            count -= 1

    if count == 0:
        print("Yes")
    else:
        print("No")


if __name__ == "__main__":
    main()
