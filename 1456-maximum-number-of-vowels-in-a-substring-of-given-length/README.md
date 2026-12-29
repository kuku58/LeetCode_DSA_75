# [1456. Maximum Number of Vowels in a Substring of Given Length](https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/)

**Difficulty:** Medium  
**Acceptance Rate:** 63.4%  
**Topics:** `String` · `Sliding Window`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python3 | 68 ms (Beats 35.19%) | 19.5 MB (Beats 96.05%) | 107/107 | 2026-12-18 | [View](https://leetcode.com/submissions/detail/2219790022/) |

---

Given a string `s` and an integer `k`, return *the maximum number of vowel letters in any substring of *`s`* with length *`k`.

**Vowel letters** in English are `'a'`, `'e'`, `'i'`, `'o'`, and `'u'`.

**Example 1:**

```text
Input: s = "abciiidef", k = 3
Output: 3
Explanation: The substring "iii" contains 3 vowel letters.
```

**Example 2:**

```text
Input: s = "aeiou", k = 2
Output: 2
Explanation: Any substring of length 2 contains 2 vowels.
```

**Example 3:**

```text
Input: s = "leetcode", k = 3
Output: 2
Explanation: "lee", "eet" and "ode" contain 2 vowels.
```

**Constraints:**

- `1 <= s.length <= 10^5`

- `s` consists of lowercase English letters.

- `1 <= k <= s.length`

---

### Hints

<details>
<summary>Hint 1</summary>

Keep a window of size k and maintain the number of vowels in it.

</details>

<details>
<summary>Hint 2</summary>

Keep moving the window and update the number of vowels while moving. Answer is max number of vowels of any window.

</details>

### Similar Problems

- [Maximum White Tiles Covered by a Carpet](https://leetcode.com/problems/maximum-white-tiles-covered-by-a-carpet/) (Medium)
- [Minimum Recolors to Get K Consecutive Black Blocks](https://leetcode.com/problems/minimum-recolors-to-get-k-consecutive-black-blocks/) (Easy)
- [Length of the Longest Alphabetical Continuous Substring](https://leetcode.com/problems/length-of-the-longest-alphabetical-continuous-substring/) (Medium)
