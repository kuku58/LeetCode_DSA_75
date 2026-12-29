# [2413. Smallest Even Multiple](https://leetcode.com/problems/smallest-even-multiple/)

**Difficulty:** Easy  
**Acceptance Rate:** 88.5%  
**Topics:** `Math` · `Number Theory`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 0 ms (Beats 100.00%) | 12.4 MB (Beats 16.17%) | 150/150 | 2026-07-24 | [View](https://leetcode.com/submissions/detail/2079314006/) |

---

Given a **positive** integer `n`, return *the smallest positive integer that is a multiple of **both** *`2`* and *`n`.

**Example 1:**

```text
Input: n = 5
Output: 10
Explanation: The smallest multiple of both 5 and 2 is 10.
```

**Example 2:**

```text
Input: n = 6
Output: 6
Explanation: The smallest multiple of both 6 and 2 is 6. Note that a number is a multiple of itself.
```

**Constraints:**

- `1 <= n <= 150`

---

### Hints

<details>
<summary>Hint 1</summary>

A guaranteed way to find a multiple of 2 and n is to multiply them together. When is this the answer, and when is there a smaller answer?

</details>

<details>
<summary>Hint 2</summary>

There is a smaller answer when n is even.

</details>

### Similar Problems

- [Greatest Common Divisor of Strings](https://leetcode.com/problems/greatest-common-divisor-of-strings/) (Easy)
- [Three Divisors](https://leetcode.com/problems/three-divisors/) (Easy)
- [Find Greatest Common Divisor of Array](https://leetcode.com/problems/find-greatest-common-divisor-of-array/) (Easy)
- [Convert the Temperature](https://leetcode.com/problems/convert-the-temperature/) (Easy)
- [Minimum Cuts to Divide a Circle](https://leetcode.com/problems/minimum-cuts-to-divide-a-circle/) (Easy)
