"""
### Intuition & Approach: Range Updates + Weighted Range Sum Queries

Suppose type-1 queries assign a value `val` to an entire range `[ql, qr]`:
    nums[j] = val   for all j in [ql, qr]

Using the same algebraic split for a query `[l, r]`:
    sum_{j=l}^r (j - l + 1) * nums[j] = sum_{j=l}^r (j + 1) * nums[j] - l * sum_{j=l}^r nums[j]

> Rewrite the contribution of each index $j \in [l, r]$:$$(j - l + 1) \cdot \text{nums}[j] = (j + 1) \cdot \text{nums}[j] - l \cdot \text{nums}[j]$$Summing over $j$ from $l$ to $r$:$$\sum_{j=l}^{r} (j - l + 1) \cdot \text{nums}[j] = \sum_{j=l}^{r} (j + 1) \cdot \text{nums}[j] - l \cdot \sum_{j=l}^{r} \text{nums}[j]$$Because $l$ is constant across a single query $[l, r]$, each segment tree node only needs to store two additive values over its range:sum_val: $\sum \text{nums}[j]$sum_idx_val: $\sum (j + 1) \cdot \text{nums}[j]$ (using 0-indexed $j$, so the first element has weight $1$)

If we assign `val` to every element in a segment `[start, end]` of length `len = end - start + 1`:
1. `sum_val` of the segment becomes:
       len * val
2. `sum_idx_val` of the segment becomes:
       val * sum_{j=start}^{end} (j + 1)
   Using arithmetic series sum from `start + 1` to `end + 1` (there are `len` terms):
       sum_{j=start}^{end} (j + 1) = len * (start + 1 + end + 1) / 2
                                  = len * (start + end + 2) / 2
"""
class Solution:
    def rangeWeightedSum(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums)
        # Each node stores (sum_val, sum_idx_val) for segment [start, end]
        tree = [(0, 0)] * (4 * n)

        def build(node: int, start: int, end: int) -> None:
            if start == end:
                v = nums[start]
                tree[node] = (v, (start + 1) * v)
                return
            mid = (start + end) // 2
            build(node * 2, start, mid)
            build(node * 2 + 1, mid + 1, end)
            left = tree[node * 2]
            right = tree[node * 2 + 1]
            tree[node] = (left[0] + right[0], left[1] + right[1])

        def update(node: int, start: int, end: int, idx: int, val: int) -> None:
            if start == end:
                nums[idx] = val
                tree[node] = (val, (idx + 1) * val)
                return
            mid = (start + end) // 2
            if idx <= mid:
                update(node * 2, start, mid, idx, val)
            else:
                update(node * 2 + 1, mid + 1, end, idx, val)
            left = tree[node * 2]
            right = tree[node * 2 + 1]
            tree[node] = (left[0] + right[0], left[1] + right[1])

        def query(node: int, start: int, end: int, l: int, r: int) -> tuple[int, int]:
            if l <= start and end <= r:
                return tree[node]
            mid = (start + end) // 2
            v_sum = 0
            iv_sum = 0
            if l <= mid:
                lv, liv = query(node * 2, start, mid, l, r)
                v_sum += lv
                iv_sum += liv
            if r > mid:
                rv, riv = query(node * 2 + 1, mid + 1, end, l, r)
                v_sum += rv
                iv_sum += riv
            return (v_sum, iv_sum)

        build(1, 0, n - 1)
        ans = []
        for q in queries:
            if q[0] == 1:
                _, idx, val = q
                update(1, 0, n - 1, idx, val)
            else:
                _, l, r = q
                v_sum, iv_sum = query(1, 0, n - 1, l, r)
                ans.append(iv_sum - l * v_sum)

        return ans