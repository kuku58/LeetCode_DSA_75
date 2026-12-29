# [976. Largest Perimeter Triangle](https://leetcode.com/problems/largest-perimeter-triangle/)

**Difficulty:** Easy  
**Acceptance Rate:** 62.7%  
**Topics:** `Array` · `Math` · `Greedy` · `Sorting` · `Quicksort` · `Polygons`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 12 ms (Beats 100.00%) | 13.2 MB (Beats 9.27%) | 84/84 | 2026-08-04 | [View](https://leetcode.com/submissions/detail/2093743480/) |

---

Given an integer array `nums`, return *the largest perimeter of a triangle with a non-zero area, formed from three of these lengths*. If it is impossible to form any triangle of a non-zero area, return `0`.

**Example 1:**

```text
Input: nums = [2,1,2]
Output: 5
Explanation: You can form a triangle with three side lengths: 1, 2, and 2.
```

**Example 2:**

```text
Input: nums = [1,2,1,10]
Output: 0
Explanation:
You cannot use the side lengths 1, 1, and 2 to form a triangle.
You cannot use the side lengths 1, 1, and 10 to form a triangle.
You cannot use the side lengths 1, 2, and 10 to form a triangle.
As we cannot use any three side lengths to form a triangle of non-zero area, we return 0.
```

**Constraints:**

- `3 <= nums.length <= 10^4`

- `1 <= nums[i] <= 10^6`

### Similar Problems

- [Largest Triangle Area](https://leetcode.com/problems/largest-triangle-area/) (Easy)
