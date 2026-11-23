[4119. Minimum Set Bits in a Valid Integer](https://leetcode.com/problems/minimum-set-bits-in-a-valid-integer/)

`Hard`

You are given an integer array nums of length n and an integer k.

Let x1, x2, ..., xn-k+1 denote the bitwise AND of each subarray of length k in nums, in order from left to right.

A positive integer y is called valid if (y & xi) != 0 for every 1 <= i <= n - k + 1.

Return the minimum number of set bits in any valid integer y. If no valid integer exists, return -1. 

Example 1:
Input: nums = [6,7,3], k = 2
Output: 1
Explanation:

The two subarrays of length k = 2 are [6, 7] and [7, 3].
Their bitwise ANDs are x1 = 6 & 7 = 6 and x2 = 7 & 3 = 3.
y = 2 is valid, since 2 & 6 = 2 and 2 & 3 = 2, both non-zero.
y = 2 has 1 set bit ("010"), so the answer is 1.

Example 2:
Input: nums = [3,5,12], k = 1
Output: 2
Explanation:

Since k = 1, each subarray has one element, so x1 = 3, x2 = 5, and x3 = 12.
y = 9 is valid, since 9 & 3 = 1, 9 & 5 = 1, and 9 & 12 = 8, all non-zero.
y = 9 has 2 set bits ("1001"), so the answer is 2.

Example 3:
Input: nums = [2,1], k = 2
Output: -1
Explanation:

The only subarray of length k = 2 is [2, 1], with bitwise AND x1 = 2 & 1 = 0.
Since x1 = 0, no y is valid. Thus, the answer is -1.
 

Constraints:

- 1 <= n == nums.length <= 10^5
- 1 <= k <= n
- 0 <= nums[i] <= 10^5

Accepted
1,777/3.7K
Acceptance Rate
47.6%


<details>
<summary>Hint 1</summary>
Only 17 bit positions matter. Compute every length-k subarray AND using a sliding window that counts the occurrences of each bit.
</details>
<details>
<summary>Hint 2</summary>
If any window AND is zero, no valid integer exists. Otherwise, the selected bits must intersect every window AND.
</details>
<details>
<summary>Hint 3</summary>
Let FULL = (1 << 17) - 1. A candidate y fails exactly when some window AND is a submask of FULL ^ y.
</details>
<details>
<summary>Hint 4</summary>
Initialize bad[mask] for masks that occur as window ANDs. Use subset DP to determine, for every mask, whether any of its submasks occurs.
</details>
<details>
<summary>Hint 5</summary>
Among masks y with bad[FULL ^ y] equal to false, minimize the number of set bits. The total time is O(17 * n + 17 * 2^17).
</details>