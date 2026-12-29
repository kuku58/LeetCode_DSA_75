# [724. Find Pivot Index](https://leetcode.com/problems/find-pivot-index/)

**Difficulty:** Easy  
**Acceptance Rate:** 64.5%  
**Topics:** `Array` · `Prefix Sum`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python3 | 5 ms (Beats 75.75%) | 20.3 MB (Beats 23.97%) | 747/747 | 2026-12-21 | [View](https://leetcode.com/submissions/detail/2221575177/) |

---

Given an array of integers `nums`, calculate the **pivot index** of this array.

The **pivot index** is the index where the sum of all the numbers **strictly** to the left of the index is equal to the sum of all the numbers **strictly** to the index's right.

If the index is on the left edge of the array, then the left sum is `0` because there are no elements to the left. This also applies to the right edge of the array.

Return *the **leftmost pivot index***. If no such index exists, return `-1`.

**Example 1:**

```text
Input: nums = [1,7,3,6,5,6]
Output: 3
Explanation:
The pivot index is 3.
Left sum = nums[0] + nums[1] + nums[2] = 1 + 7 + 3 = 11
Right sum = nums[4] + nums[5] = 5 + 6 = 11
```

**Example 2:**

```text
Input: nums = [1,2,3]
Output: -1
Explanation:
There is no index that satisfies the conditions in the problem statement.
```

**Example 3:**

```text
Input: nums = [2,1,-1]
Output: 0
Explanation:
The pivot index is 0.
Left sum = 0 (no elements to the left of index 0)
Right sum = nums[1] + nums[2] = 1 + -1 = 0
```

**Constraints:**

- `1 <= nums.length <= 10^4`

- `-1000 <= nums[i] <= 1000`

**Note:** This question is the same as 1991: [https://leetcode.com/problems/find-the-middle-index-in-array/](https://leetcode.com/problems/find-the-middle-index-in-array/)

---

### Hints

<details>
<summary>Hint 1</summary>

Create an array sumLeft where sumLeft[i] is the sum of all the numbers to the left of index i.

</details>

<details>
<summary>Hint 2</summary>

Create an array sumRight where sumRight[i] is the sum of all the numbers to the right of index i.

</details>

<details>
<summary>Hint 3</summary>

For each index i, check if sumLeft[i] equals sumRight[i]. If so, return i. If no such i is found, return -1.

</details>

### Similar Problems

- [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) (Medium)
- [Find the Middle Index in Array](https://leetcode.com/problems/find-the-middle-index-in-array/) (Easy)
- [Number of Ways to Split Array](https://leetcode.com/problems/number-of-ways-to-split-array/) (Medium)
- [Maximum Sum Score of Array](https://leetcode.com/problems/maximum-sum-score-of-array/) (Medium)
- [Left and Right Sum Differences](https://leetcode.com/problems/left-and-right-sum-differences/) (Easy)
