# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    n, k = map(int, input().split())
    a = list(map(int, input().split()))

    if k == 0:
        print(n)
    else:
        count = a[0] * k
        ans = 0

        for ai in a:
            if count % ai != 0:
                continue

            ans += 1

        print(ans)


if __name__ == "__main__":
    main()
