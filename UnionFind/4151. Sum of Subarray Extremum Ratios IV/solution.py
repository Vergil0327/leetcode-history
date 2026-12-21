"""
### Problem Breakdown & Algorithm Explanation

For any subarray `[l, r]`, its extremum ratio is `floor(mx / mn)`. Using the
identity `floor(mx / mn) = sum_{k >= 1} [mx >= k * mn]`, we can group
subarrays by their **minimum element** `x = nums[i]`.

---

### Core Idea: Monotonic Stack + Offline DSU Over Multiples

1. Minimum Bounds via Monotonic Stack:
   - For each index `i`, find the nearest strictly smaller element to the left
     (`left[i]`) and right (`right[i]`).
   - Index `i` is the unique minimum for all subarrays `[l, r]` with
     `L = left[i] + 1 <= l <= i <= r <= R = right[i] - 1`.
   - There are `tot = (i - L + 1) * (R - i + 1)` such subarrays.

2. Counting `mx >= k * x` via Complement:
   - Let `M = max(nums)`. For each `k` from `1` to `M // x`, `t = k * x` is a
     threshold.
   - For `k = 1`, `mx >= x` always holds, contributing `tot`.
   - For `k >= 2`, `#{subarrays in [L, R] containing i with mx >= t}` equals
     `tot - #{subarrays in [L, R] containing i with mx < t}`.
   - Summing over `k = 1 .. M // x` gives:
         tot * (M // x) - sum_{k=2}^{M // x} count_lt(i, L, R, k * x)

3. Offline DSU for `count_lt(i, L, R, t)`:
   - Group all queries `(i, L, R)` by threshold `t = k * x` (`k >= 2`, `t <= M`).
   - Sweep `t` from `1` to `M`, activating all indices `idx` with
     `nums[idx] == t - 1` and merging adjacent active components in a DSU
     tracking `[comp_l, comp_r]`.
   - At threshold `t`, the active component containing `i` is the maximal
     contiguous subarray where every element is `< t`. Intersecting it with
     `[L, R]` gives `[lo, hi] = [max(L, comp_l), min(R, comp_r)]`, so
     `count_lt = (i - lo + 1) * (hi - i + 1)` (if `lo <= i <= hi`).
"""
class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        n = len(nums)
        max_val = max(nums)

        left = [-1] * n
        right = [n] * n
        stack: list[int] = []

        for i in range(n):
            while stack and nums[stack[-1]] >= nums[i]:
                stack.pop()
            left[i] = stack[-1] if stack else -1
            stack.append(i)

        stack.clear()
        for i in range(n - 1, -1, -1):
            while stack and nums[stack[-1]] > nums[i]:
                stack.pop()
            right[i] = stack[-1] if stack else n
            stack.append(i)

        queries_by_t: list[list[tuple[int, int, int]]] = [[] for _ in range(max_val + 2)]
        ans = 0

        for i, x in enumerate(nums):
            L = left[i] + 1
            R = right[i] - 1
            tot = (i - L + 1) * (R - i + 1)
            ans += tot * (max_val // x)
            for t in range(2 * x, max_val + 1, x):
                queries_by_t[t].append((i, L, R))

        pos_by_val: list[list[int]] = [[] for _ in range(max_val + 1)]
        for i, x in enumerate(nums):
            pos_by_val[x].append(i)

        parent = list(range(n))
        comp_l = list(range(n))
        comp_r = list(range(n))
        active = [False] * n

        def find(a: int) -> int:
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a

        def activate(idx: int) -> None:
            active[idx] = True
            if idx > 0 and active[idx - 1]:
                ra = find(idx - 1)
                rb = find(idx)
                if ra != rb:
                    parent[rb] = ra
                    if comp_l[rb] < comp_l[ra]:
                        comp_l[ra] = comp_l[rb]
                    if comp_r[rb] > comp_r[ra]:
                        comp_r[ra] = comp_r[rb]
            if idx + 1 < n and active[idx + 1]:
                ra = find(idx)
                rb = find(idx + 1)
                if ra != rb:
                    parent[rb] = ra
                    if comp_l[rb] < comp_l[ra]:
                        comp_l[ra] = comp_l[rb]
                    if comp_r[rb] > comp_r[ra]:
                        comp_r[ra] = comp_r[rb]

        for t in range(1, max_val + 1):
            for idx in pos_by_val[t - 1]:
                activate(idx)
            qlist = queries_by_t[t]
            if not qlist:
                continue
            for i, L, R in qlist:
                if not active[i]:
                    continue
                root = find(i)
                lo = L if L > comp_l[root] else comp_l[root]
                hi = R if R < comp_r[root] else comp_r[root]
                if lo <= i <= hi:
                    ans -= (i - lo + 1) * (hi - i + 1)

        return ans