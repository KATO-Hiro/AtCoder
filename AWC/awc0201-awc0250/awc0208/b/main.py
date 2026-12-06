# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    n, x = map(int, input().split())
    ans = x

    for _ in range(n):
        ti, ai = input().rstrip().split()
        ai = int(ai)

        if ti == "D":
            ans += ai
        else:
            if ai <= ans:
                ans -= ai

        print(ans)


if __name__ == "__main__":
    main()
