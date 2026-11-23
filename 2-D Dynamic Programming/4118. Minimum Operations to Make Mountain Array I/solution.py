"""
### Problem Breakdown & Algorithm Explanation

We need to transform `nums` into a mountain array using positive integers (>= 1) 
with minimum total increments/decrements:
    nums[0] < nums[1] < ... < nums[peak] > nums[peak + 1] > ... > nums[n - 1]
for some interior peak index `0 < peak < n - 1`.

---

### 1. Feasibility & Value Upper Bound

1. Impossible Case (`n < 3`):
   - A mountain array requires at least one element strictly to the left of `peak` 
     and one strictly to the right. If `n < 3`, return `-1`.
   - For all `n >= 3`, a valid positive mountain always exists (e.g., `[1, 2, ..., 1]`).

2. Value Upper Bound (`max_v = max(nums) + n`):
   - Let `M = max(nums) <= 1000`.
   - No element in an optimal mountain array ever needs to exceed `M + n`: any chain 
     climbing above `M` rises by at most `+1` per step over at most `n` indices. 
     Values larger than `M + n` could be shifted downward while maintaining strict 
     inequalities and strictly reducing `|nums[i] - v|`.

---

### 2. Prefix-Minima Dynamic Programming

1. Strictly Increasing Prefix (`left[i][v]`):
   - Define `left[i][v]` as the minimum cost to make `nums[0..i]` strictly increasing 
     with `nums[i] == v`.
   - Since all elements are `>= 1`, a strictly increasing prefix of length `i + 1` 
     must satisfy `v >= i + 1`.
   - Transition from any `u < v`:
         left[i][v] = min_{i <= u < v}(left[i - 1][u]) + |nums[i] - v|
   - Maintaining a `running_min` variable as `v` sweeps from `i + 1` to `max_v` 
     computes each row in O(max_v) time instead of O(max_v^2).

2. Strictly Decreasing Suffix (`right_row[v]`):
   - Symmetrically, sweep `i` backward from `n - 1` down to `1` using a rolling 1D 
     array `right_row[v]`, representing the minimum cost to make `nums[i..n - 1]` 
     strictly decreasing starting with `nums[i] == v` (`v >= n - i`).

3. Combining at Each Candidate Peak (`1 <= peak <= n - 2`):
   - For a fixed `peak = i` and peak height `v >= max(i + 1, n - i)`:
         total_cost = left[i][v] + right_row[v] - |nums[i] - v|
     (subtracting `|nums[i] - v|` once because the peak element is included in both 
     the prefix and suffix costs).
"""
class Solution:
    def minOperations(self, nums: list[int]) -> int:
        n = len(nums)
        if n < 3: return -1
            
        max_v = max(nums) + n
        INF = 10**18
        
        # left[i][v]: min operations to make nums[0..i] strictly increasing ending at v
        left = [[INF] * (max_v + 1) for _ in range(n - 1)]
        x0 = nums[0]
        for v in range(1, max_v + 1):
            left[0][v] = abs(x0 - v)
            
        for i in range(1, n - 1):
            xi = nums[i]
            prev = left[i - 1]
            cur = left[i]
            running_min = prev[i]
            
            for v in range(i + 1, max_v + 1):
                cur[v] = running_min + abs(xi - v)
                if prev[v] < running_min:
                    running_min = prev[v]
                    
        # Sweep right-to-left using a rolling 1D row for the strictly decreasing suffix
        xn = nums[n - 1]
        right_row = [abs(xn - v) for v in range(max_v + 1)]
        right_row[0] = INF
        
        ans = INF
        for i in range(n - 2, 0, -1):
            xi = nums[i]
            min_v = n - i
            new_right = [INF] * (max_v + 1)
            running_min = right_row[min_v - 1]
            
            for v in range(min_v, max_v + 1):
                new_right[v] = running_min + abs(xi - v)
                if right_row[v] < running_min:
                    running_min = right_row[v]
                    
            right_row = new_right
            
            # Evaluate peak = i across all valid peak heights v
            l_row = left[i]
            start_v = max(i + 1, min_v)
            for v in range(start_v, max_v + 1):
                cost = l_row[v] + right_row[v] - abs(xi - v)
                if cost < ans:
                    ans = cost
                    
        return ans