# [66. Plus One](https://leetcode.com/problems/plus-one/)

**Difficulty:** Easy  
**Acceptance Rate:** 51.0%  
**Topics:** `Array` · `Math`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 0 ms (Beats 100.00%) | 12.3 MB (Beats 18.02%) | 114/114 | 2026-07-28 | [View](https://leetcode.com/submissions/detail/2084469593/) |

---

You are given a **large integer** represented as an integer array `digits`, where each `digits[i]` is the `i^th` digit of the integer. The digits are ordered from most significant to least significant in left-to-right order. The large integer does not contain any leading `0`'s.

Increment the large integer by one and return *the resulting array of digits*.

**Example 1:**

**Input:** digits = [1,2,3]

**Output:** [1,2,4]

**Explanation:**

The array represents the integer 123. Incrementing by one gives 123 + 1 = 124. The last digit is less than 9, so only it changes.

**Example 2:**

**Input:** digits = [4,3,2,1]

**Output:** [4,3,2,2]

**Explanation:**

The array represents the integer 4321. Incrementing by one gives 4321 + 1 = 4322. The leading digits are untouched.

**Example 3:**

**Input:** digits = [9,9,9,9]

**Output:** [1,0,0,0,0]

**Explanation:**

The array represents the integer 9999. Incrementing by one gives 9999 + 1 = 10000. Every 9 becomes 0 and carries one to the left, and the final carry adds a new leading 1, so the result is one digit longer.

**Example 4:**

**Input:** digits = [9]

**Output:** [1,0]

**Explanation:**

**​​​​​​​**The array represents the integer 9. Incrementing by one gives 9 + 1 = 10. This is the smallest case where the result is longer than the input.

**Constraints:**

- `1 <= digits.length <= 100`

- `0 <= digits[i] <= 9`

- `digits` does not contain any leading `0`'s.

### Similar Problems

- [Multiply Strings](https://leetcode.com/problems/multiply-strings/) (Medium)
- [Add Binary](https://leetcode.com/problems/add-binary/) (Medium)
- [Plus One Linked List](https://leetcode.com/problems/plus-one-linked-list/) (Medium)
- [Add to Array-Form of Integer](https://leetcode.com/problems/add-to-array-form-of-integer/) (Easy)
- [Minimum Operations to Reduce an Integer to 0](https://leetcode.com/problems/minimum-operations-to-reduce-an-integer-to-0/) (Medium)
