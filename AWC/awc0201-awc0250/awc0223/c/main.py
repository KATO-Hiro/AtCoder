# -*- coding: utf-8 -*-


def ceil(a: int, b: int) -> int:
    assert b != 0

    return (a + b - 1) // b


def main():
    import sys

    input = sys.stdin.readline

    n, k, x = map(int, input().split())
    d = []

    for _ in range(n):
        ai, bi = map(int, input().split())
        di = ai - bi

        if di >= 0:
            continue

        d.append(abs(di))

    d.sort(reverse=True)
    remain = k

    while d and remain > 0:
        dj = d[-1]
        need = ceil(dj, x)

        if need > remain:
            break

        remain -= min(remain, need)
        d.pop()

    ans = len(d)
    print(ans)


if __name__ == "__main__":
    main()
