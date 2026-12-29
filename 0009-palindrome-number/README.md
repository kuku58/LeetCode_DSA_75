# [9. Palindrome Number](https://leetcode.com/problems/palindrome-number/)

**Difficulty:** Easy  
**Acceptance Rate:** 61.2%  
**Topics:** `Math`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 8 ms (Beats 98.83%) | 12.4 MB (Beats 14.71%) | 11511/11511 | 2026-07-24 | [View](https://leetcode.com/submissions/detail/2079350289/) |

---

Given an integer `x`, return `true` if `x` is a **palindrome**, and `false` otherwise.

**Example 1:**

```text
Input: x = 121
Output: true
Explanation: 121 reads as 121 from left to right and from right to left.
```

**Example 2:**

```text
Input: x = -121
Output: false
Explanation: From left to right, it reads -121. From right to left, it becomes 121-. Therefore it is not a palindrome.
```

**Example 3:**

```text
Input: x = 10
Output: false
Explanation: Reads 01 from right to left. Therefore it is not a palindrome.
```

**Constraints:**

- `-2^31 <= x <= 2^31 - 1`

**Follow up:** Could you solve it without converting the integer to a string?

---

### Hints

<details>
<summary>Hint 1</summary>

Beware of overflow when you reverse the integer.

</details>

### Similar Problems

- [Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/) (Easy)
- [Find Palindrome With Fixed Length](https://leetcode.com/problems/find-palindrome-with-fixed-length/) (Medium)
- [Strictly Palindromic Number](https://leetcode.com/problems/strictly-palindromic-number/) (Medium)
- [  Count Symmetric Integers](https://leetcode.com/problems/count-symmetric-integers/) (Easy)
- [Find the Count of Good Integers](https://leetcode.com/problems/find-the-count-of-good-integers/) (Hard)
