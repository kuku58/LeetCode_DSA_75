# [1893. Check if All the Integers in a Range Are Covered](https://leetcode.com/problems/check-if-all-the-integers-in-a-range-are-covered/)

**Difficulty:** Easy  
**Acceptance Rate:** 51.7%  
**Topics:** `Array` · `Hash Table` · `Prefix Sum`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 3 ms (Beats 17.50%) | 12.3 MB (Beats 13.75%) | 106/106 | 2026-08-18 | [View](https://leetcode.com/submissions/detail/2111102004/) |

---

You are given a 2D integer array `ranges` and two integers `left` and `right`. Each `ranges[i] = [start_i, end_i]` represents an **inclusive** interval between `start_i` and `end_i`.

Return `true` *if each integer in the inclusive range* `[left, right]` *is covered by **at least one** interval in* `ranges`. Return `false` *otherwise*.

An integer `x` is covered by an interval `ranges[i] = [start_i, end_i]` if `start_i <= x <= end_i`.

**Example 1:**

```text
Input: ranges = [[1,2],[3,4],[5,6]], left = 2, right = 5
Output: true
Explanation: Every integer between 2 and 5 is covered:
- 2 is covered by the first range.
- 3 and 4 are covered by the second range.
- 5 is covered by the third range.
```

**Example 2:**

```text
Input: ranges = [[1,10],[10,20]], left = 21, right = 21
Output: false
Explanation: 21 is not covered by any range.
```

**Constraints:**

- `1 <= ranges.length <= 50`

- `1 <= start_i <= end_i <= 50`

- `1 <= left <= right <= 50`

---

### Hints

<details>
<summary>Hint 1</summary>

Iterate over every integer point in the range [left, right].

</details>

<details>
<summary>Hint 2</summary>

For each of these points check if it is included in one of the ranges.

</details>

### Similar Problems

- [Find Maximal Uncovered Ranges](https://leetcode.com/problems/find-maximal-uncovered-ranges/) (Medium)
