# [392. Is Subsequence](https://leetcode.com/problems/is-subsequence/)

**Difficulty:** Easy  
**Acceptance Rate:** 49.6%  
**Topics:** `Two Pointers` · `String` · `Dynamic Programming`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python3 | 1 ms (Beats 42.09%) | 19.3 MB (Beats 27.73%) | 23/23 | 2026-12-16 | [View](https://leetcode.com/submissions/detail/2218439748/) |

---

Given two strings `s` and `t`, return `true`* if *`s`* is a **subsequence** of *`t`*, or *`false`* otherwise*.

A **subsequence** of a string is a new string that is formed from the original string by deleting some (can be none) of the characters without disturbing the relative positions of the remaining characters. (i.e., `"ace"` is a subsequence of `"abcde"` while `"aec"` is not).

**Example 1:**

```text
Input: s = "abc", t = "ahbgdc"
Output: true
```
**Example 2:**

```text
Input: s = "axc", t = "ahbgdc"
Output: false
```

**Constraints:**

- `0 = 10^9`, and you want to check one by one to see if `t` has its subsequence. In this scenario, how would you change your code?

### Similar Problems

- [Number of Matching Subsequences](https://leetcode.com/problems/number-of-matching-subsequences/) (Medium)
- [Shortest Way to Form String](https://leetcode.com/problems/shortest-way-to-form-string/) (Medium)
- [Append Characters to String to Make Subsequence](https://leetcode.com/problems/append-characters-to-string-to-make-subsequence/) (Medium)
- [Make String a Subsequence Using Cyclic Increments](https://leetcode.com/problems/make-string-a-subsequence-using-cyclic-increments/) (Medium)
