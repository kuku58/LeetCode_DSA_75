# [125. Valid Palindrome](https://leetcode.com/problems/valid-palindrome/)

**Difficulty:** Easy  
**Acceptance Rate:** 54.9%  
**Topics:** `Two Pointers` · `String`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 7 ms (Beats 99.42%) | 14 MB (Beats 22.16%) | 490/490 | 2026-08-04 | [View](https://leetcode.com/submissions/detail/2093778128/) |

---

A phrase is a **palindrome** if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.

Given a string `s`, return `true`* if it is a **palindrome**, or *`false`* otherwise*.

**Example 1:**

```text
Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.
```

**Example 2:**

```text
Input: s = "race a car"
Output: false
Explanation: "raceacar" is not a palindrome.
```

**Example 3:**

```text
Input: s = " "
Output: true
Explanation: s is an empty string "" after removing non-alphanumeric characters.
Since an empty string reads the same forward and backward, it is a palindrome.
```

**Constraints:**

- `1 <= s.length <= 2 * 10^5`

- `s` consists only of printable ASCII characters.

### Similar Problems

- [Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/) (Easy)
- [Valid Palindrome II](https://leetcode.com/problems/valid-palindrome-ii/) (Easy)
- [Maximum Product of the Length of Two Palindromic Subsequences](https://leetcode.com/problems/maximum-product-of-the-length-of-two-palindromic-subsequences/) (Medium)
- [Find First Palindromic String in the Array](https://leetcode.com/problems/find-first-palindromic-string-in-the-array/) (Easy)
- [Valid Palindrome IV](https://leetcode.com/problems/valid-palindrome-iv/) (Medium)
