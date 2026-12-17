# -*- coding: utf-8 -*-


def main():
    import sys

    input = sys.stdin.readline

    n, l, u = map(int, input().split())
    t = list(map(int, input().split()))
    is_running, prev = False, False
    ans = 0

    for ti in t:
        if ti <= l:
            is_running = True
        elif ti >= u:
            is_running = False

        if not prev and is_running:
            ans += 1

        prev = is_running

    print(ans)


if __name__ == "__main__":
    main()
