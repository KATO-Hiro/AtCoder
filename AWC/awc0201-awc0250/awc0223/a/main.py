# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    n = int(input())
    a = list(map(int, input().split()))
    ans = ""

    for ai in a:
        if ai >= 70:
            ans += "H"
        elif 30 <= ai <= 69:
            ans += "M"
        else:
            ans += "S"

    print(ans)


if __name__ == "__main__":
    main()
