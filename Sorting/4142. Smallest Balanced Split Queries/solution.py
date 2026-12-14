"""
### Problem Breakdown & Algorithm Explanation

For a query `[lo, hi]`, only letters in `s` whose character code is in `[lo, hi]`
count. We want the smallest split index `i` (`0 <= i <= n - 2`) where:
    distinct_left(i) == distinct_right(i)

---

### Core Idea: First/Last Occurrence Endpoints & Balance Delta

Let `k` be the number of distinct letters in `[lo, hi]` that actually appear in `s`.
- If `k == 0`, both left and right distinct counts are `0` for every split `i`,
  so the smallest valid split is `0`.

For each of the `k` present letters `c` in `[lo, hi]`, let `first[c]` and
`last[c]` be its first and last indices in `s`:
- A letter `c` is present on the left of split `i` (`s[0..i]`) iff `first[c] <= i`.
- A letter `c` is present on the right of split `i` (`s[i+1..n-1]`) iff
  `last[c] > i` (equivalently, `last[c] >= i + 1`).

Thus:
    left_count(i)  = #{c : first[c] <= i}
    right_count(i) = k - #{c : last[c] <= i}

So their difference is:
    diff(i) = left_count(i) - right_count(i)
            = #{c : first[c] <= i} + #{c : last[c] <= i} - k

Collect all `2 * k` endpoints (`first[c]` and `last[c]` for each present `c`)
and sort them into `pts` (length `2 * k`, 0-indexed).
- For any split `i`, `count_le(i)` = number of elements in `pts` that are `<= i`.
- `diff(i) == 0` holds iff `count_le(i) == k`.
- Since `pts` has `2 * k` sorted elements, `count_le(i) == k` occurs on the
  half-open interval `[pts[k - 1], pts[k])`.
- The smallest index `i` in this interval is `cand = pts[k - 1]`.
- It is a valid split index in `[0, n - 2]` with `diff(cand) == 0` iff:
      cand < n - 1   and   pts[k - 1] < pts[k]
  (If `pts[k - 1] == pts[k]`, then at index `cand`, `count_le(cand)` jumps
  past `k` to at least `k + 1`, skipping `0`.)

Because there are at most `26 * 27 / 2 = 351` distinct `[lo, hi]` pairs, caching
results by `(lo, hi)` makes answering up to `10^5` queries instantaneous.
"""
class Solution:
    def balancedSplits(self, s: str, queries: list[str]) -> list[int]:
        n = len(s)
        first = [-1] * 26
        last = [-1] * 26

        ordA = ord('a')
        for idx, ch in enumerate(s):
            c = ord(ch) - ordA
            if first[c] == -1:
                first[c] = idx
            last[c] = idx

        cache: dict[tuple[int, int], int] = {}
        ans: list[int] = []

        for q in queries:
            lo = ord(q[0]) - ordA
            hi = ord(q[1]) - ordA
            key = (lo, hi)

            if key in cache:
                ans.append(cache[key])
                continue

            pts: list[int] = []
            k = 0
            for c in range(lo, hi + 1):
                if first[c] != -1:
                    k += 1
                    pts.append(first[c])
                    pts.append(last[c])

            if k == 0:
                res = 0
            else:
                pts.sort()
                cand = pts[k - 1]
                if cand < n - 1 and pts[k - 1] < pts[k]:
                    res = cand
                else:
                    res = -1

            cache[key] = res
            ans.append(res)

        return ans