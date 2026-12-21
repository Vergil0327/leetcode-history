[4151. Sum of Subarray Extremum Ratios IV](https://leetcode.com/problems/sum-of-subarray-extremum-ratios-iv/)

`Hard`

You are given an integer array nums consisting of distinct integers.

For a subarray, let:

mx be the maximum value of the subarray.
mn be the minimum value of the subarray.
The extremum ratio of a subarray is defined as mx / mn, where the division is rounded down to the nearest integer. For example, 4 / 3 = 1 and 13 / 5 = 2.

Return the sum of the extremum ratios of all subarrays of nums.

Example 1:
Input: nums = [2,5,3]
Output: 8
Explanation:

Subarray	Values	Maximum Value	Minimum Value	Extremum Ratio
nums[0..0]	[2]	2	2	2 / 2 = 1
nums[0..1]	[2, 5]	5	2	5 / 2 = 2
nums[0..2]	[2, 5, 3]	5	2	5 / 2 = 2
nums[1..1]	[5]	5	5	5 / 5 = 1
nums[1..2]	[5, 3]	5	3	5 / 3 = 1
nums[2..2]	[3]	3	3	3 / 3 = 1
The sum of the extremum ratios of all 6 subarrays is 1 + 2 + 2 + 1 + 1 + 1 = 8.

Example 2:
Input: nums = [2,10]
Output: 7
Explanation:

Subarray	Values	Maximum Value	Minimum Value	Extremum Ratio
nums[0..0]	[2]	2	2	2 / 2 = 1
nums[0..1]	[2, 10]	10	2	10 / 2 = 5
nums[1..1]	[10]	10	10	10 / 10 = 1
The sum of the extremum ratios of all 3 subarrays is 1 + 5 + 1 = 7.

Example 3:
Input: nums = [1]
Output: 1
Explanation:

The only subarray is [1], whose extremum ratio is 1 / 1 = 1. Therefore, the answer is 1.

Constraints:

- 1 <= nums.length <= 10^5
- 1 <= nums[i] <= 10^5
- All integers in nums are distinct.

Accepted
1,582/7.3K
Acceptance Rate
21.6%

<details>
<summary>Hint 1</summary>
1a. (Binary search) Fix an element as the minimum of a subarray and use monotonic stacks to determine its valid left and right boundaries.
</details>
<details>
<summary>Hint 2</summary>
1b. (Binary search) For a fixed minimum x, express the floored extremum ratio as the number of positive multiples of x that do not exceed the subarray maximum.
</details>
<details>
<summary>Hint 3</summary>
1c. (Binary search) For each such multiple, count the subarrays containing the fixed minimum whose maximum is at least that multiple.
</details>
<details>
<summary>Hint 4</summary>
1d. (Binary search) Use range maximum queries and binary search to count these subarrays efficiently. Exploit the distinctness of the elements to bound the total number of multiples considered.
</details>
<details>
<summary>Hint 5</summary>
2a. (Disjoint set union) Fix each element as the minimum and determine its valid subarray boundaries using monotonic stacks.
</details>
<details>
<summary>Hint 6</summary>
2b. (Disjoint set union) For each multiple of the fixed minimum, create a query counting subarrays whose maximum is strictly smaller than that multiple.
</details>
<details>
<summary>Hint 7</summary>
2c. (Disjoint set union) Process these queries offline in increasing threshold order, activating elements smaller than the current threshold and merging adjacent active positions.
</details>
<details>
<summary>Hint 8</summary>
2d. (Disjoint set union) Intersect the connected component containing the fixed minimum with its valid boundaries to calculate the number of subarrays satisfying the query.
</details>