# -*- coding: utf-8 -*-


# See:
# https://kazun-kyopro.hatenablog.com/entry/ABC/298/B
def rotate_90_degrees_to_right(array: list[list]):
    return [list(ai)[::-1] for ai in zip(*array)]


def main():
    import sys

    input = sys.stdin.readline

    n, q = map(int, input().split())
    a = [list(map(int, input().split())) for _ in range(n)]

    for _ in range(q):
        query, *others = map(int, input().split())

        if query == 1:
            a = rotate_90_degrees_to_right(a)
        else:
            ri, ci = others
            ri -= 1
            ci -= 1
            print(a[ri][ci])


if __name__ == "__main__":
    main()
