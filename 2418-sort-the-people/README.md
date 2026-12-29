# [2418. Sort the People](https://leetcode.com/problems/sort-the-people/)

**Difficulty:** Easy  
**Acceptance Rate:** 84.8%  
**Topics:** `Array` · `Hash Table` · `String` · `Sorting`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 1410 ms (Beats 5.03%) | 12.4 MB (Beats 62.68%) | 68/68 | 2026-08-21 | [View](https://leetcode.com/submissions/detail/2115210747/) |

---

You are given an array of strings `names`, and an array `heights` that consists of **distinct** positive integers. Both arrays are of length `n`.

For each index `i`, `names[i]` and `heights[i]` denote the name and height of the `i^th` person.

Return `names`* sorted in **descending** order by the people's heights*.

**Example 1:**

```text
Input: names = ["Mary","John","Emma"], heights = [180,165,170]
Output: ["Mary","Emma","John"]
Explanation: Mary is the tallest, followed by Emma and John.
```

**Example 2:**

```text
Input: names = ["Alice","Bob","Bob"], heights = [155,185,150]
Output: ["Bob","Alice","Bob"]
Explanation: The first Bob is the tallest, followed by Alice and the second Bob.
```

**Constraints:**

- `n == names.length == heights.length`

- `1 <= n <= 10^3`

- `1 <= names[i].length <= 20`

- `1 <= heights[i] <= 10^5`

- `names[i]` consists of lower and upper case English letters.

- All the values of `heights` are distinct.

---

### Hints

<details>
<summary>Hint 1</summary>

Find the tallest person and swap with the first person, then find the second tallest person and swap with the second person, etc. Repeat until you fix all n people.

</details>

### Similar Problems

- [Sort Array by Increasing Frequency](https://leetcode.com/problems/sort-array-by-increasing-frequency/) (Easy)
- [Sort the Students by Their Kth Score](https://leetcode.com/problems/sort-the-students-by-their-kth-score/) (Medium)
