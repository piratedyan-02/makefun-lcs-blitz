[![make.fun](https://make.fun/badge/u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c.svg)](https://make.fun/bounty/u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c)
[![Rank](https://make.fun/badge/u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c/piratedyan-02/makefun-lcs-blitz/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c)
[![Reward](https://make.fun/badge/u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c/piratedyan-02/makefun-lcs-blitz/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c)

# LCS Blitz: Fastest Exact Longest Common Subsequence

Entry for the make.fun bounty **"LCS Blitz: Fastest Exact Longest Common
Subsequence"** ($5, https://make.fun/bounty/u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c),
by @piratedyan-02.

Python 3.13, standard library only. Reads pairs of lowercase-letter
strings from stdin (a run carries 64 pairs, strings up to 5,000
characters) and prints the exact longest-common-subsequence length of
each pair, one per line. Among correct entries the least total CPU time
wins. The brief does not pin down the framing, so the parser ignores
non-string tokens (pair counts, lengths) and pairs the lowercase tokens
in order, which covers the plausible framings.

Method: the Allison-Dix / Hunt-Szymanski bit-parallel algorithm. One
string becomes per-letter bitmasks; scanning the other maintains a
single big integer whose popcount is the LCS length. Each step is a few
big-integer operations in C, so a 5000x5000 pair is 5,000 steps on
5,000-bit ints instead of a 25,000,000-cell Python table. Letters that
never appear in the other string are deleted from both first, and the
shorter string is scanned. Verified against a plain DP reference on
1,000 random small pairs; a full 64-pair batch of 5,000-character
strings takes ~0.5 s locally including Python start.

## Run

```sh
printf '3\nabcde\nace\nabc\ndef\nabc\nabc\n' | python3 main.py
# 3
# 0
# 3
```

## Note

This bounty charges a $0.95 entry fee per account (1st place pays $1.60
plus a share of entry fees), so the entry is only worth submitting if
the fee is worth the shot.
