
"""
### Problem Breakdown & Algorithm Explanation

A subsequence [nums[i_1], nums[i_2], ..., nums[i_k]] with i_1 < i_2 < ... < i_k
is good if abs(nums[i_j] - nums[i_{j-1}]) is prime for every adjacent pair.
Any single element has length 1.

---

### Core Idea: 1D DP Over Index Pairs

1. Sieve of Eratosthenes:
   - Since 1 <= nums[i] <= 10^7, any difference abs(nums[i] - nums[j]) is at
     most 10^7 - 1.
   - Precompute a boolean table `is_prime` of size 10^7 + 1.

2. DP State & Transition:
   - Let `dp[i]` be the length of the longest good subsequence ending at index `i`.
   - Initialize `dp[i] = 1` for all 0 <= i < n.
   - For each `i` from 0 to n - 1:
     - Check all previous indices `j` from 0 to i - 1:
       - Let `diff = abs(nums[i] - nums[j])`.
       - If `is_prime[diff]` is True:
             dp[i] = max(dp[i], dp[j] + 1)
   - The answer is the maximum value in `dp` across all 0 <= i < n.
"""
from math import isqrt


def get_primes(limit: int) -> list[bool]:
    is_prime = [True] * (limit + 1)
    if limit >= 0:
        is_prime[0] = False
    if limit >= 1:
        is_prime[1] = False
    for i in range(2, isqrt(limit) + 1):
        if is_prime[i]:
            for j in range(i * i, limit + 1, i):
                is_prime[j] = False
    return is_prime


IS_PRIME = get_primes(10**7)


class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0

        dp = [1] * n
        ans = 1

        for i in range(n):
            vi = nums[i]
            best_i = 1
            for j in range(i):
                diff = abs(vi - nums[j])
                if IS_PRIME[diff] and dp[j] + 1 > best_i:
                    best_i = dp[j] + 1
            dp[i] = best_i
            if best_i > ans:
                ans = best_i

        return ans



"""
# MLE

from functools import cache
from math import isqrt


def getPrimes(n):
    isPrime = [1]*n
    isPrime[0] = isPrime[1] = 0
    for i in range(2, isqrt(n)+1):
        if isPrime[i]:
            for j in range(i*i, n, i):
                isPrime[j] = 0
    return isPrime

isPrime = getPrimes(10**7 + 1)

class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        n = len(nums)

        @cache
        def dfs(i, prev):
            if i >= n: return 0

            res = dfs(i+1, prev)
            if prev == -1 or isPrime[abs(nums[i] - prev)]:
                res = max(res, dfs(i+1, nums[i]) + 1)
            return res
        dfs.cache_clear()
        return dfs(0, -1)
"""