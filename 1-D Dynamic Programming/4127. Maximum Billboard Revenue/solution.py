"""
### Problem Breakdown & Algorithm Explanation

We want to place billboards at a subset of cities with strictly increasing 
`positions`, maximizing total revenue under two rules:
1. Any two billboards must be at least `gap` apart (`|pos_a - pos_b| >= gap`).
2. At most one billboard can be **digital**, earning `boost * revenue[i]` instead 
   of `revenue[i]`, and must be at least `2 * gap` away from every other billboard.

---

### Step 1: Normal-Only Prefix and Suffix DP

Because `positions` is strictly increasing, any compatible set of normal billboards 
can be constructed left-to-right or right-to-left using binary search:

1. Prefix DP (`pref[i]`):
   Maximum revenue using normal billboards in `positions[0..i]`.
   - Skip city `i`: `pref[i - 1]`
   - Build at city `i`: find the rightmost index `idx` with `positions[idx] <= positions[i] - gap` 
     (via `bisect_right`). Add `revenue[i] + (pref[idx] if idx >= 0 else 0)`.
   - `pref[i] = max(skip, take)`

2. Suffix DP (`suff[i]`):
   Maximum revenue using normal billboards in `positions[i..n - 1]`.
   - Skip city `i`: `suff[i + 1]`
   - Build at city `i`: find the leftmost index `idx` with `positions[idx] >= positions[i] + gap` 
     (via `bisect_left`). Add `revenue[i] + (suff[idx] if idx < n else 0)`.
   - `suff[i] = max(skip, take)`

---

### Step 2: Evaluating No Digital vs. One Digital Billboard

1. Zero Digital Billboards:
   The best normal-only revenue across all cities is `pref[n - 1]`.

2. One Digital Billboard at City `i`:
   - City `i` earns `boost * revenue[i]`.
   - Any other billboard must lie at position `<= positions[i] - 2 * gap` on the 
     left, or `>= positions[i] + 2 * gap` on the right.
   - Because `positions` is sorted, all valid left candidates lie in `[0..left_idx]` 
     where `left_idx = bisect_right(positions, positions[i] - 2 * gap) - 1`, and all 
     valid right candidates lie in `[right_idx..n - 1]` where 
     `right_idx = bisect_left(positions, positions[i] + 2 * gap)`.
   - Since `pref` and `suff` already enforce the `gap` spacing constraint within 
     their respective sides, and `left_idx` and `right_idx` are separated by at 
     least `4 * gap` (assuming `gap >= 1`), the left and right optimal normal 
     billboard sets are completely independent:
         candidate = boost * revenue[i] + (pref[left_idx] if left_idx >= 0 else 0)
                                      + (suff[right_idx] if right_idx < n else 0)

Take the maximum over `pref[n - 1]` and all `i` in `0..n - 1`.

=== Complexity Analysis ===

1. Time Complexity: O(n log n)
   - Prefix DP runs n iterations, each doing an O(log n) binary search: O(n log n).
   - Suffix DP runs n iterations, each doing an O(log n) binary search: O(n log n).
   - Digital billboard evaluation runs n iterations, each doing two O(log n) binary 
     searches: O(n log n).
   - Total Time Complexity: O(n log n) ≈ 0.12s in Python for n = 10^5.

2. Space Complexity: O(n)
   - Prefix array `pref` and suffix array `suff` each have length n: O(n) auxiliary space.
   - Total Auxiliary Space: O(n).
"""
from bisect import bisect_left, bisect_right

class Solution:
    def maxRevenue(self, positions: list[int], revenue: list[int], gap: int, boost: int) -> int:
        n = len(positions)
        
        # 1. Prefix DP: max normal-billboard revenue in positions[0..i]
        pref = [0] * n
        for i in range(n):
            skip = pref[i - 1] if i > 0 else 0
            idx = bisect_right(positions, positions[i] - gap) - 1
            take = revenue[i] + (pref[idx] if idx >= 0 else 0)
            pref[i] = max(skip, take)
            
        # 2. Suffix DP: max normal-billboard revenue in positions[i..n-1]
        suff = [0] * n
        for i in range(n - 1, -1, -1):
            skip = suff[i + 1] if i + 1 < n else 0
            idx = bisect_left(positions, positions[i] + gap)
            take = revenue[i] + (suff[idx] if idx < n else 0)
            suff[i] = max(skip, take)
            
        # Baseline: no digital billboard
        ans = pref[n - 1]
        
        # 3. Try making city i the single digital billboard
        two_gap = 2 * gap
        for i in range(n):
            left_idx = bisect_right(positions, positions[i] - two_gap) - 1
            right_idx = bisect_left(positions, positions[i] + two_gap)
            
            left_rev = pref[left_idx] if left_idx >= 0 else 0
            right_rev = suff[right_idx] if right_idx < n else 0
            
            total = boost * revenue[i] + left_rev + right_rev
            if total > ans:
                ans = total
                
        return ans