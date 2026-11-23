# 1. Parity Base Cases:
#    - Selecting 0 elements has even parity and sum 0 -> initialize `even = 0`.
#    - Selecting an odd number of elements is initially impossible -> initialize `odd = inf`.

# 2. Simultaneous State Transitions:
#    For each interior element `x = nums[i]` (where `1 <= i <= n - 2`):
#        new_even = min(even, odd + x)
#        new_odd  = min(odd, even + x)
#    - On `i = 1`: `new_even` stays `min(0, inf + x) = 0`, and `new_odd` becomes 
#      `min(inf, 0 + x) = x` (preserving exact parity at every step).

# 3. Final Answer:
#    Return `nums[0] + nums[-1] + even`.
class Solution:
    def minCost(self, nums: list[int]) -> int:
        even = 0
        odd = float('inf')
        
        for i in range(1, len(nums) - 1):
            even, odd = min(even, odd + nums[i]), min(odd, even + nums[i])
            
        return nums[0] + nums[-1] + even