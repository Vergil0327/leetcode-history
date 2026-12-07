"""
### Problem Breakdown & Algorithm Explanation

A subsequence of length `L` is a mirror subsequence if:
- The first `c = L // 2` selected elements have sum `S`.
- The last `c = L // 2` selected elements also have sum `S`.
- If `L` is odd (`L = 2*c + 1`), the middle element is ignored, and any single 
  element gives a valid subsequence of length `1`.

---

### Core Idea: Prefix/Suffix Count-and-Sum DP (via Bitsets)

Because `-20 <= nums[i] <= 20` and `n <= 50`, any subset sum lies in 
`[-1000, 1000]`. Using an integer bitset with `OFFSET = 1000` (where bit `S + OFFSET` 
represents sum `S`), we can transition all reachable sums for count `c` in O(1) 
bitwise shifts:

1. Prefix DP (`pref[i][c]`):
   Bitset of reachable sums using `c` elements from `nums[0..i - 1]`.
   - Without `nums[i - 1]`: `pref[i - 1][c]`
   - With `nums[i - 1]`: shift `pref[i - 1][c - 1]` left by `x` (if `x >= 0`) or 
     right by `-x` (if `x < 0`), masked to valid bounds.

2. Suffix DP (`suff[j][c]`):
   Bitset of reachable sums using `c` elements from `nums[j..n - 1]`.
   - Symmetrically computed from `j = n - 1` down to `0`.

3. Matching Left & Right Halves:
   Two equal-length subsequences of size `c` on disjoint left/right sides can form 
   a common sum `S` iff `(left_bitset & right_bitset) != 0`.
   - **Even length `2 * c`:** For a split point `split` (`1 <= split < n`), match 
     `pref[split][c]` with `suff[split][c]` to get length `2 * c`.
   - **Odd length `2 * c + 1`:** For an ignored middle index `mid` (`0 <= mid < n`), 
     match `pref[mid][c]` with `suff[mid + 1][c]` to get length `2 * c + 1`.

Any single element always has length `1`, so initialize `ans = 1`.
"""
class Solution:
    def longestMirrorSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 1: return n

        max_abs = n * 20
        OFFSET = max_abs
        SIZE = 2 * max_abs + 1
        MASK = (1 << SIZE) - 1
        max_half = n // 2

        # pref[i][c]: bitset of reachable sums picking c items from nums[0..i-1]
        pref = [[0] * (max_half + 1) for _ in range(n + 1)]
        for i in range(n + 1):
            pref[i][0] = 1 << OFFSET

        for i in range(1, n + 1):
            x = nums[i - 1]
            lim = min(i, max_half)
            prev_row = pref[i - 1]
            cur_row = pref[i]
            for c in range(1, lim + 1):
                without = prev_row[c] if c <= i - 1 else 0
                with_x = prev_row[c - 1]
                shifted = ((with_x << x) & MASK) if x >= 0 else (with_x >> (-x))
                cur_row[c] = without | shifted

        # suff[j][c]: bitset of reachable sums picking c items from nums[j..n-1]
        suff = [[0] * (max_half + 1) for _ in range(n + 1)]
        for j in range(n + 1):
            suff[j][0] = 1 << OFFSET

        for j in range(n - 1, -1, -1):
            x = nums[j]
            lim = min(n - j, max_half)
            nxt_row = suff[j + 1]
            cur_row = suff[j]
            for c in range(1, lim + 1):
                without = nxt_row[c] if c <= n - 1 - j else 0
                with_x = nxt_row[c - 1]
                shifted = ((with_x << x) & MASK) if x >= 0 else (with_x >> (-x))
                cur_row[c] = without | shifted

        ans = 1

        # Even-length mirror subsequences: 2 * c
        for split in range(1, n):
            max_c = min(split, n - split, max_half)
            p_row = pref[split]
            s_row = suff[split]
            for c in range(max_c, 0, -1):
                if 2 * c <= ans:
                    break
                if (p_row[c] & s_row[c]) != 0:
                    ans = 2 * c
                    break

        # Odd-length mirror subsequences: 2 * c + 1 (ignoring nums[mid])
        for mid in range(n):
            max_c = min(mid, n - 1 - mid, max_half)
            p_row = pref[mid]
            s_row = suff[mid + 1]
            for c in range(max_c, 0, -1):
                if 2 * c + 1 <= ans:
                    break
                if (p_row[c] & s_row[c]) != 0:
                    ans = 2 * c + 1
                    break

        return ans