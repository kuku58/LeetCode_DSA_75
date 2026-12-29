# [136. Single Number](https://leetcode.com/problems/single-number/)

**Difficulty:** Easy  
**Acceptance Rate:** 78.6%  
**Topics:** `Array` · `Bit Manipulation`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 4775 ms (Beats 8.38%) | 13.9 MB (Beats 35.26%) | 61/61 | 2026-07-24 | [View](https://leetcode.com/submissions/detail/2079482870/) |

---

Given a **non-empty** array of integers `nums`, every element appears *twice* except for one. Find that single one.

You must implement a solution with a linear runtime complexity and use only constant extra space.

**Example 1:**

**Input:** nums = [2,2,1]

**Output:** 1

**Example 2:**

**Input:** nums = [4,1,2,1,2]

**Output:** 4

**Example 3:**

**Input:** nums = [1]

**Output:** 1

**Constraints:**

- `1 <= nums.length <= 3 * 10^4`

- `-3 * 10^4 <= nums[i] <= 3 * 10^4`

- Each element in the array appears twice except for one element which appears only once.

---

### Hints

<details>
<summary>Hint 1</summary>

Think about the XOR (^) operator's property.

</details>

### Similar Problems

- [Single Number II](https://leetcode.com/problems/single-number-ii/) (Medium)
- [Single Number III](https://leetcode.com/problems/single-number-iii/) (Medium)
- [Missing Number](https://leetcode.com/problems/missing-number/) (Easy)
- [Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) (Medium)
- [Find the Difference](https://leetcode.com/problems/find-the-difference/) (Easy)
