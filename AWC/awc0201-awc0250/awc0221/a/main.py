# -*- coding: utf-8 -*-


def add_offset_to_alphabet(offset: int, base_alphabet: str = "A") -> str:
    """Add offset to the base_alphabet.

    Args:
        offset: Difference from the base alphabet.
        base_alphabet: The base alphabet to use.

    Returns:
        Corrected alphabet.

    See:
    https://docs.python.org/3.11/library/functions.html?highlight=chr#ord
    """

    return chr(ord(base_alphabet) + offset)


def main():
    import sys

    input = sys.stdin.readline

    n = int(input())
    a = list(map(int, input().split()))
    ans = ""

    for ai in a:
        result = add_offset_to_alphabet(ai - 1, "a")
        ans += result

    print(ans)


if __name__ == "__main__":
    main()
