# [394. Decode String](https://leetcode.com/problems/decode-string/)

**Difficulty:** Medium  
**Acceptance Rate:** 63.6%  
**Topics:** `String` · `Stack` · `Recursion`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python3 | 1 ms (Beats 13.48%) | 19.3 MB (Beats 60.73%) | 36/36 | 2026-12-21 | [View](https://leetcode.com/submissions/detail/2221961326/) |

---

Given an encoded string, return its decoded string.

The encoding rule is: `k[encoded_string]`, where the `encoded_string` inside the square brackets is being repeated exactly `k` times. Note that `k` is guaranteed to be a positive integer.

You may assume that the input string is always valid; there are no extra white spaces, square brackets are well-formed, etc. Furthermore, you may assume that the original data does not contain any digits and that digits are only for those repeat numbers, `k`. For example, there will not be input like `3a` or `2[4]`.

The test cases are generated so that the length of the output will never exceed `10^5`.

**Example 1:**

```text
Input: s = "3[a]2[bc]"
Output: "aaabcbc"
```

**Example 2:**

```text
Input: s = "3[a2[c]]"
Output: "accaccacc"
```

**Example 3:**

```text
Input: s = "2[abc]3[cd]ef"
Output: "abcabccdcdcdef"
```

**Constraints:**

- `1 <= s.length <= 30`

- `s` consists of lowercase English letters, digits, and square brackets `'[]'`.

- `s` is guaranteed to be **a valid** input.

- All the integers in `s` are in the range `[1, 300]`.

### Similar Problems

- [Encode String with Shortest Length](https://leetcode.com/problems/encode-string-with-shortest-length/) (Hard)
- [Number of Atoms](https://leetcode.com/problems/number-of-atoms/) (Hard)
- [Brace Expansion](https://leetcode.com/problems/brace-expansion/) (Medium)
