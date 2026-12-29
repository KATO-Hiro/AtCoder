# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    n = int(input())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    b2 = b * 2
    ans = 0

    for i in range(n):
        candidate = 0

        for j in range(n):
            k = i + j

            if a[j] != b2[k]:
                continue

            candidate += 1

        ans = max(ans, candidate)

    print(ans)


if __name__ == "__main__":
    main()
