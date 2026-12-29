# [202. Happy Number](https://leetcode.com/problems/happy-number/)

**Difficulty:** Easy  
**Acceptance Rate:** 60.6%  
**Topics:** `Hash Table` · `Math` · `Two Pointers` · `Floyd's Cycle Finding Algorithm`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 1 ms (Beats 85.61%) | 12.3 MB (Beats 17.61%) | 420/420 | 2026-07-28 | [View](https://leetcode.com/submissions/detail/2084431479/) |

---

Write an algorithm to determine if a number `n` is happy.

A **happy number** is a number defined by the following process:

- Starting with any positive integer, replace the number by the sum of the squares of its digits.

- Repeat the process until the number equals 1 (where it will stay), or it **loops endlessly in a cycle** which does not include 1.

- Those numbers for which this process **ends in 1** are happy.

Return `true` *if* `n` *is a happy number, and* `false` *if not*.

**Example 1:**

```text
Input: n = 19
Output: true
Explanation:
12 + 92 = 82
82 + 22 = 68
62 + 82 = 100
12 + 02 + 02 = 1
```

**Example 2:**

```text
Input: n = 2
Output: false
```

**Constraints:**

- `1 <= n <= 2^31 - 1`

### Similar Problems

- [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) (Easy)
- [Add Digits](https://leetcode.com/problems/add-digits/) (Easy)
- [Ugly Number](https://leetcode.com/problems/ugly-number/) (Easy)
- [Sum of Digits of String After Convert](https://leetcode.com/problems/sum-of-digits-of-string-after-convert/) (Easy)
- [Minimum Addition to Make Integer Beautiful](https://leetcode.com/problems/minimum-addition-to-make-integer-beautiful/) (Medium)
