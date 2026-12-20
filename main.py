#!/usr/bin/env python3
"""Fastest exact longest common subsequence (LCS) length.

Entry for the make.fun bounty "LCS Blitz: Fastest Exact Longest Common
Subsequence" ($5,
https://make.fun/bounty/u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c),
by @piratedyan-02.

Input (stdin): pairs of lowercase-letter strings. The brief does not pin
down the framing, so the parser is deliberately liberal: whitespace-
separated tokens that are not lowercase strings (a pair count, string
lengths) are ignored, and the lowercase tokens are paired up in order.
That covers "T then 2T strings", bare pairs of lines, and length-prefixed
variants. A lone "-" token stands for an empty string.
Output (stdout): one line per pair, the exact LCS length.

Method: the Allison-Dix / Hunt-Szymanski bit-parallel algorithm. One
string becomes 26 bitmasks (bit i set where the string has that letter);
scanning the other string maintains a single big integer whose popcount
is the LCS length so far. Each step is a handful of big-integer ops in C,
so a 5000x5000 pair costs 5000 steps on 5000-bit ints instead of a
25,000,000-cell table in Python. Characters that never appear in the
other string are deleted from both first (they can never match), and the
shorter string is the one scanned, so there are as few steps as possible.
Standard library only, deterministic, no network.
"""
import sys



def lcs_length(a: bytes, b: bytes) -> int:
    if not a or not b:
        return 0
    if a == b:
        return len(a)
    letters_a = set(a)
    letters_b = set(b)
    common = letters_a & letters_b
    if not common:
        return 0
    if len(common) < len(letters_a):
        a = a.translate(None, delete=bytes(letters_a - common))
    if len(common) < len(letters_b):
        b = b.translate(None, delete=bytes(letters_b - common))
    # Scan the shorter string; the masks are built over the longer one.
    if len(b) > len(a):
        a, b = b, a
    masks = [0] * 256
    for i, ch in enumerate(a):
        masks[ch] |= 1 << i
    dp = 0
    for ch in b:
        cur = masks[ch] | dp
        dp = cur & ~(cur - ((dp << 1) | 1))
    return dp.bit_count()


def parse_pairs(data: bytes):
    strings = []
    for token in data.split():
        if token.isalpha():
            strings.append(token.lower())
        elif token == b"-":
            strings.append(b"")
        # Anything else (pair counts, lengths) is framing, not a string.
    return [(strings[i], strings[i + 1]) for i in range(0, len(strings) - 1, 2)]


def main() -> None:
    data = sys.stdin.buffer.read()
    if not data:
        return
    out = [str(lcs_length(a, b)) for a, b in parse_pairs(data)]
    if out:
        sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
