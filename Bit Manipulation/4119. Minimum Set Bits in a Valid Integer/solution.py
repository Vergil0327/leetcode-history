"""
### Problem Breakdown & Algorithm Explanation

We are given `nums` of length n (with 0 <= nums[i] <= 10^5 < 2^17) and window size k.
Let x_1, x_2, ..., x_{n-k+1} be the bitwise AND of every contiguous subarray of 
length k. We want a positive integer y with the minimum number of set bits such 
that (y & x_i) != 0 for all i.

---

### Step 1: Sliding Window Bitwise AND in O(n) (Block Prefix/Suffix)

Because bitwise AND is associative and idempotent, we can compute all window 
ANDs of length k in O(n) time without bit-counting loops or segment trees:
1. Partition `nums` into fixed blocks of size k.
2. Compute `pref[i]`: cumulative bitwise AND from the start of `i`'s block up to `i`.
3. Compute `suff[i]`: cumulative bitwise AND from `i` up to the end of `i`'s block.
4. Any window `[i, i + k - 1]` either aligns with a single block or crosses 
   exactly one block boundary, so its bitwise AND is:
       w_and = suff[i] & pref[i + k - 1]
5. If any `w_and == 0`, no positive integer y can have `(y & 0) != 0`, so return `-1`.

---

### Step 2: Submask Complement Reduction & SOS DP

Since nums[i] <= 10^5 < 2^17, only B = 17 bit positions (0..16) can be set.
Let FULL = (1 << 17) - 1 = 131071.

A candidate integer y is INVALID for a window AND value `x` if and only if:
    (y & x) == 0  <==>  x is a submask of (FULL ^ y)

Using Sum-over-Subsets (SOS) DP:
1. Initialize `bad[w_and] = 1` for every occurring window AND `w_and`.
2. Propagate submask flags upward across each bit b in 0..16:
       bad[mask] |= bad[mask ^ (1 << b)]   (whenever bit b is set in mask)
   After SOS DP completes, `bad[mask] == 1` iff at least one window AND `x` is 
   a submask of `mask`.
3. Iterate over all positive masks `y` in `[1, FULL]`:
   - `y` is valid iff `bad[FULL ^ y] == 0`.
   - Track the minimum `y.bit_count()` among all valid `y`.

=== Complexity Analysis ===

1. Time Complexity: O(n + B * 2^B)
   - Computing block prefix and suffix bitwise ANDs: O(n) time.
   - Extracting all n - k + 1 window ANDs: O(n) time.
   - SOS DP over B = 17 bits: B * 2^(B - 1) = 17 * 65,536 ≈ 1.1 * 10^6 operations.
   - Scanning candidate masks y in [1, 2^B - 1]: O(2^B) = 131,071 checks.
   - Total Time Complexity: O(n + 17 * 2^17) ≈ 0.25s in Python for n = 100,000.

2. Space Complexity: O(n + 2^B)
   - Prefix and suffix arrays `pref` and `suff` of length n: O(n).
   - SOS DP array `bad` of size 2^17 = 131,072: O(2^B).
   - Total Auxiliary Space: O(n + 2^17) (~2.6 MB).   
"""
class Solution:
    def minSetBits(self, nums: list[int], k: int) -> int:
        n = len(nums)
        BITS = 17
        SIZE = 1 << BITS
        FULL = SIZE - 1
        
        # 1. Compute all length-k subarray bitwise ANDs in O(n) via block prefix/suffix
        pref = [0] * n
        suff = [0] * n
        for i in range(n):
            pref[i] = nums[i] if i % k == 0 else (pref[i - 1] & nums[i])
            
        for i in range(n - 1, -1, -1):
            suff[i] = nums[i] if (i == n - 1 or (i + 1) % k == 0) else (suff[i + 1] & nums[i])
            
        bad = [0] * SIZE
        for i in range(n - k + 1):
            w_and = suff[i] & pref[i + k - 1]
            if w_and == 0:
                return -1
            bad[w_and] = 1
            
        # 2. SOS DP: bad[mask] = 1 iff some window AND is a submask of mask
        for b in range(BITS):
            step = 1 << b
            stride = step << 1
            for base in range(0, SIZE, stride):
                for mask in range(base + step, base + stride):
                    if bad[mask ^ step]:
                        bad[mask] = 1
                        
        # 3. Minimize set bits over all y where FULL ^ y has no bad submasks
        ans = BITS + 1
        for y in range(1, FULL + 1):
            if not bad[FULL ^ y]:
                bc = y.bit_count()
                if bc < ans:
                    ans = bc
                    if ans == 1:
                        return 1
                        
        return ans if ans <= BITS else -1