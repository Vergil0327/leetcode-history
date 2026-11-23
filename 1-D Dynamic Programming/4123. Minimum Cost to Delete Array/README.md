[4123. Minimum Cost to Delete Array](https://leetcode.com/problems/minimum-cost-to-delete-array/)

`Hard`

You are given an integer array nums.

In one operation, choose any subarray of the current array with length at least two and delete it. The cost of this operation is the sum of the first and last elements of the chosen subarray.

After each operation, the remaining elements are concatenated in their original order.

Return the minimum total cost required to delete the entire array.

Example 1:
Input: nums = [2,-7,3,-5]
Output: -7
Explanation:

Delete [-7, 3] with cost -7 + 3 = -4. The array becomes [2, -5].
Delete [2, -5] with cost 2 + (-5) = -3.
The total cost is -4 + (-3) = -7.

Example 2:
Input: nums = [4,0,-5,2]
Output: 1
Explanation:

Delete [0, -5] with cost 0 + (-5) = -5. The array becomes [4, 2].
Delete [4, 2] with cost 4 + 2 = 6.
The total cost is -5 + 6 = 1.

Example 3:
Input: nums = [7,-8,1]
Output: 8
Explanation:

To delete the entire array, all three elements must be deleted in one operation. Deleting only two elements would leave one element, which cannot be deleted.
Deleting [7, -8, 1] costs 7 + 1 = 8.
 

Constraints:

- 2 <= nums.length <= 10^5
- -10^9 <= nums[i] <= 10^9

Accepted
4,971/10.5K
Acceptance Rate
47.2%

<details><summary>Hint 1</summary>
Only the two endpoints of each deleted subarray contribute to the cost. Each element can contribute at most once.
</details>
<details><summary>Hint 2</summary>
The original first and last elements must both contribute. Every operation contributes exactly two distinct elements, so an even number of interior elements must also contribute.
</details>
<details><summary>Hint 3</summary>
Conversely, any even-sized selection of interior elements is achievable: pair them consecutively in their original order, delete each interval between a pair, then delete the remaining array using the original first and last elements.
</details>
<details><summary>Hint 4</summary>
The problem therefore reduces to choosing an even number of interior elements with minimum sum. Maintain the minimum selected sum for each parity while scanning the interior.
</details>
<details><summary>Hint 5</summary>
Initialize even = 0 and odd = infinity. For each interior value x, simultaneously update newEven = min(even, odd + x) and newOdd = min(odd, even + x). The answer is nums[0] + nums[n - 1] + even. Use 64-bit arithmetic.
</details>