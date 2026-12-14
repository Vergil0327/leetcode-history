[4142. Smallest Balanced Split Queries](https://leetcode.com/problems/smallest-balanced-split-queries/)

`Hard`

You are given a string `s` of length `n` consisting of lowercase English letters, and an array of strings queries, where queries[j] = "cjdj" is a string of two characters with cj <= dj.

For a query queries[j], only letters that fall in the range from cj to dj inclusive are counted. Every other letter of s is ignored.

An index i, where 0 <= i < n - 1, is a balanced split for that query if the number of distinct letters in the substring s[0..i] equals the number of distinct letters in the substring s[i + 1..n - 1].

Return an integer array ans, where ans[j] is the smallest balanced split for queries[j], or -1 if none exists.


Example 1:

Input: s = "abcba", queries = ["ac","aa","bb","yz"]

Output: [-1,0,1,0]

Explanation:

Ignored letters are shown as _.

Query	i	s[0..i]	Left count	s[i + 1..n - 1]	Right count	Answer
"ac"	0	"a"	1	"bcba"	3	-1
        1	"ab"	2	"cba"	3
        2	"abc"	3	"ba"	2
        3	"abcb"	3	"a"	1
"aa"	0	"a"	1	"___a"	1	0
"bb"	1	"_b"	1	"_b_"	1	1
"yz"	0	"_"	0	"____"	0	0
Thus, ans = [-1, 0, 1, 0].

Example 2:

Input: s = "aabbc", queries = ["ac","ab","cc","dz"]

Output: [2,1,-1,0]

Explanation:

Query	i	s[0..i]	Left count	s[i + 1..n - 1]	Right count	Answer
"ac"	2	"aab"	2	"bc"	2	2
"ab"	1	"aa"	1	"bb_"	1	1
"cc"	0	"_"	0	"___c"	1	-1
        1	"__"	0	"__c"	1
        2	"___"	0	"_c"	1
        3	"____"	0	"c"	1
"dz"	0	"_"	0	"____"	0	0
Thus, ans = [2, 1, -1, 0].

Example 3:

Input: s = "ab", queries = ["ab","aa","yz"]

Output: [0,-1,0]

Explanation:

Query	i	s[0..i]	Left count	s[i + 1..n - 1]	Right count	Answer
"ab"	0	"a"	1	"b"	1	0
"aa"	0	"a"	1	"_"	0	-1
"yz"	0	"_"	0	"_"	0	0
Thus, ans = [0, -1, 0].

 

Constraints:

- 2 <= n == s.length <= $10^5$
- s consists of lowercase English letters.
- 1 <= queries.length <= $10^5$
- queries[j].length == 2
- queries[j] consists of lowercase English letters.
- queries[j][0] <= queries[j][1]

Accepted
5,052/9.2K
Acceptance Rate
55.1%

<details>
<summary>Hint 1</summary>
1a. (Binary search) Precompute the first and last occurrence of each letter in s.
</details>
<details>
<summary>Hint 2</summary>
1b. (Binary search) A letter appears on the left of a split at index i if its first occurrence is at most i. It appears on the right if its last occurrence is greater than i.
</details>
<details>
<summary>Hint 3</summary>
1c. (Binary search) As i increases, the number of distinct letters on the left never decreases, while the number on the right never increases.
</details>
<details>
<summary>Hint 4</summary>
1d. (Binary search) Binary search for the smallest valid index where the left count is at least the right count. Check whether the counts are equal at that index.
</details>
<details>
<summary>Hint 5</summary>
1e. (Binary search) There are only 351 possible queries. Precompute or cache their answers.
</details>
<details>
<summary>Hint 6</summary>
2a. (Sorting endpoints) For each query, collect the first and last occurrence of every eligible letter present in s. Include both occurrences even if they are equal.
</details>
<details>
<summary>Hint 7</summary>
2b. (Sorting endpoints) Let k be the number of such distinct letters. If k == 0, the answer is 0.
</details>
<details>
<summary>Hint 8</summary>
2c. (Sorting endpoints) Initially, the left count minus the right count is -k. Each collected occurrence increases this difference by 1 as the split passes it.
</details>
<details>
<summary>Hint 9</summary>
2d. (Sorting endpoints) Sort the collected indices into an array a. The answer is a[k - 1] if a[k - 1] < a[k], and -1 otherwise.
</details>