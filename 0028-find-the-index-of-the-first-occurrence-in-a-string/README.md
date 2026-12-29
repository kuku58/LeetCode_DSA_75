# [28. Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/)

**Difficulty:** Easy  
**Acceptance Rate:** 47.7%  
**Topics:** `Two Pointers` · `String` · `String Matching` · `Z Algorithm` · `Knuth–Morris–Pratt Algorithm` · `Boyer–Moore String-Search Algorithm`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 0 ms (Beats 100.00%) | 12.3 MB (Beats 59.02%) | 85/85 | 2026-07-24 | [View](https://leetcode.com/submissions/detail/2079467786/) |

---

Given two strings `needle` and `haystack`, return the index of the first occurrence of `needle` in `haystack`, or `-1` if `needle` is not part of `haystack`.

**Example 1:**

```text
Input: haystack = "sadbutsad", needle = "sad"
Output: 0
Explanation: "sad" occurs at index 0 and 6.
The first occurrence is at index 0, so we return 0.
```

**Example 2:**

```text
Input: haystack = "leetcode", needle = "leeto"
Output: -1
Explanation: "leeto" did not occur in "leetcode", so we return -1.
```

**Constraints:**

- `1 <= haystack.length, needle.length <= 10^4`

- `haystack` and `needle` consist of only lowercase English characters.

### Similar Problems

- [Shortest Palindrome](https://leetcode.com/problems/shortest-palindrome/) (Hard)
- [Repeated Substring Pattern](https://leetcode.com/problems/repeated-substring-pattern/) (Easy)
