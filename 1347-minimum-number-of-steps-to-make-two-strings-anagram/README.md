# [1347. Minimum Number of Steps to Make Two Strings Anagram](https://leetcode.com/problems/minimum-number-of-steps-to-make-two-strings-anagram/)

**Difficulty:** Medium  
**Acceptance Rate:** 82.6%  
**Topics:** `Hash Table` · `String` · `Counting`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 291 ms (Beats 10.53%) | 12.6 MB (Beats 28.42%) | 63/63 | 2026-08-21 | [View](https://leetcode.com/submissions/detail/2114842659/) |

---

You are given two strings of the same length `s` and `t`. In one step you can choose **any character** of `t` and replace it with **another character**.

Return *the minimum number of steps* to make `t` an anagram of `s`.

An **Anagram** of a string is a string that contains the same characters with a different (or the same) ordering.

**Example 1:**

```text
Input: s = "bab", t = "aba"
Output: 1
Explanation: Replace the first 'a' in t with b, t = "bba" which is anagram of s.
```

**Example 2:**

```text
Input: s = "leetcode", t = "practice"
Output: 5
Explanation: Replace 'p', 'r', 'a', 'i' and 'c' from t with proper characters to make t anagram of s.
```

**Example 3:**

```text
Input: s = "anagram", t = "mangaar"
Output: 0
Explanation: "anagram" and "mangaar" are anagrams.
```

**Constraints:**

- `1 <= s.length <= 5 * 10^4`

- `s.length == t.length`

- `s` and `t` consist of lowercase English letters only.

---

### Hints

<details>
<summary>Hint 1</summary>

Count the frequency of characters of each string.

</details>

<details>
<summary>Hint 2</summary>

Loop over all characters if the frequency of a character in t is less than the frequency of the same character in s then add the difference between the frequencies to the answer.

</details>

### Similar Problems

- [Determine if Two Strings Are Close](https://leetcode.com/problems/determine-if-two-strings-are-close/) (Medium)
- [Minimum Number of Steps to Make Two Strings Anagram II](https://leetcode.com/problems/minimum-number-of-steps-to-make-two-strings-anagram-ii/) (Medium)
- [Minimum Operations to Make Character Frequencies Equal](https://leetcode.com/problems/minimum-operations-to-make-character-frequencies-equal/) (Hard)
