# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    s = input().rstrip()
    t = input().rstrip()
    u = input().rstrip()

    for si in s:
        for tj in t:
            if si + tj == u:
                print("Yes")
                exit()

    print("No")


if __name__ == "__main__":
    main()
