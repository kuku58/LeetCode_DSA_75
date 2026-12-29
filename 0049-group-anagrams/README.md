# [49. Group Anagrams](https://leetcode.com/problems/group-anagrams/)

**Difficulty:** Medium  
**Acceptance Rate:** 73.7%  
**Topics:** `Array` · `Hash Table` · `String` · `Sorting`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 32 ms (Beats 26.49%) | 18 MB (Beats 14.81%) | 128/128 | 2026-07-30 | [View](https://leetcode.com/submissions/detail/2087636873/) |

---

Given an array of strings `strs`, group the anagrams together. You can return the answer in **any order**.

**Example 1:**

**Input:** strs = ["eat","tea","tan","ate","nat","bat"]

**Output:** [["bat"],["nat","tan"],["ate","eat","tea"]]

**Explanation:**

- There is no string in strs that can be rearranged to form `"bat"`.

- The strings `"nat"` and `"tan"` are anagrams as they can be rearranged to form each other.

- The strings `"ate"`, `"eat"`, and `"tea"` are anagrams as they can be rearranged to form each other.

**Example 2:**

**Input:** strs = [""]

**Output:** [[""]]

**Example 3:**

**Input:** strs = ["a"]

**Output:** [["a"]]

**Constraints:**

- `1 <= strs.length <= 10^4`

- `0 <= strs[i].length <= 100`

- `strs[i]` consists of lowercase English letters.

### Similar Problems

- [Valid Anagram](https://leetcode.com/problems/valid-anagram/) (Easy)
- [Group Shifted Strings](https://leetcode.com/problems/group-shifted-strings/) (Medium)
- [Find Resultant Array After Removing Anagrams](https://leetcode.com/problems/find-resultant-array-after-removing-anagrams/) (Easy)
- [Count Anagrams](https://leetcode.com/problems/count-anagrams/) (Hard)
