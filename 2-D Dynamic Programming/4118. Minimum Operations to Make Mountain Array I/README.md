[4118. Minimum Operations to Make Mountain Array I](https://leetcode.com/problems/minimum-operations-to-make-mountain-array-i/)

`Medium`

You are given an integer array nums of length n.

In one operation, you may increment or decrement any element of nums by 1.

All elements of nums must remain positive (at least 1) after every operation.

An array is called a mountain array if there exists an index peak such that 0 < peak < n - 1 and:

nums[0] < nums[1] < ... < nums[peak]
nums[peak] > nums[peak + 1] > ... > nums[n - 1]
Return the minimum number of operations required to transform nums into a mountain array. If it is impossible, return -1.

 

Example 1:

Input: nums = [2,2,3]

Output: 2

Explanation:

​​​​​​​One optimal way is to:

Increment nums[1] by 1 and decrement nums[2] by 1.
The resulting array is [2, 3, 2], which is a mountain array with peak = 1.
Therefore, the total number of operations is 1 + 1 = 2.
Example 2:

Input: nums = [9,4,9]

Output: 6

Explanation:

One optimal way is to:

Increment nums[1] by 1 six times.
The resulting array is [9, 10, 9], which is a mountain array with peak = 1.
Therefore, the total number of operations is 6.
Example 3:

Input: nums = [5,7,7,4]

Output: 1

Explanation:

One optimal way is to:

Decrement nums[1] by 1.
The resulting array is [5, 6, 7, 4], which is a mountain array with peak = 2.
Therefore, the total number of operations is 1.
Example 4:

Input: nums = [1,2]

Output: -1

Explanation:

A mountain array must have a peak with at least one element on each side. Since n = 2 and operations do not change the array's length, forming a mountain array is impossible.

 

Constraints:

- 1 <= n == nums.length <= 1000
- 1 <= nums[i] <= 1000

Accepted
3,073/9.9K
Acceptance Rate
31.2%

<details>
<summary>Hint 1</summary>
If n < 3, forming a mountain is impossible. Otherwise, consider each internal index as the peak.
</details>

<details>
<summary>Hint 2</summary>
Let M = max(nums). It is sufficient to consider final values from 1 to M + n: values above M can be compressed, preserving their order, without increasing the cost.
</details>
<details>
<summary>Hint 3</summary>
Let left[i][v] be the minimum cost to make nums[0..i] strictly increasing with its last value equal to v. Transition from any previous value u < v, adding abs(nums[i] - v).
</details>
<details>
<summary>Hint 4</summary>
Use running prefix minima over v to compute each DP row efficiently. Similarly, compute right[i][v] for a strictly decreasing suffix starting at value v.
</details>
<details>
<summary>Hint 5</summary>
For each internal peak i and value v, combine left[i][v] + right[i][v] - abs(nums[i] - v), subtracting the peak's cost because it was counted twice.
</details>