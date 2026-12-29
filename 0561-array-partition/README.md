# [561. Array Partition](https://leetcode.com/problems/array-partition/)

**Difficulty:** Easy  
**Acceptance Rate:** 82.4%  
**Topics:** `Array` · `Greedy` · `Sorting` · `Counting Sort`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 139 ms (Beats 5.03%) | 13.7 MB (Beats 47.42%) | 85/85 | 2026-08-04 | [View](https://leetcode.com/submissions/detail/2093274457/) |

---

Given an integer array `nums` of `2n` integers, group these integers into `n` pairs `(a_1, b_1), (a_2, b_2), ..., (a_n, b_n)` such that the sum of `min(a_i, b_i)` for all `i` is **maximized**. Return* the maximized sum*.

**Example 1:**

```text
Input: nums = [1,4,3,2]
Output: 4
Explanation: All possible pairings (ignoring the ordering of elements) are:
1. (1, 4), (2, 3) -> min(1, 4) + min(2, 3) = 1 + 2 = 3
2. (1, 3), (2, 4) -> min(1, 3) + min(2, 4) = 1 + 2 = 3
3. (1, 2), (3, 4) -> min(1, 2) + min(3, 4) = 1 + 3 = 4
So the maximum possible sum is 4.
```

**Example 2:**

```text
Input: nums = [6,2,6,5,1,2]
Output: 9
Explanation: The optimal pairing is (2, 1), (2, 5), (6, 6). min(2, 1) + min(2, 5) + min(6, 6) = 1 + 2 + 6 = 9.
```

**Constraints:**

- `1 <= n <= 10^4`

- `nums.length == 2 * n`

- `-10^4 <= nums[i] <= 10^4`

---

### Hints

<details>
<summary>Hint 1</summary>

Obviously, brute force won't help here. Think of something else, take some example like 1,2,3,4.

</details>

<details>
<summary>Hint 2</summary>

How will you make pairs to get the result? There must be some pattern.

</details>

<details>
<summary>Hint 3</summary>

Did you observe that- Minimum element gets add into the result in sacrifice of maximum element.

</details>

<details>
<summary>Hint 4</summary>

Still won't able to find pairs? Sort the array and try to find the pattern.

</details>

### Similar Problems

- [Minimum Difference Between Highest and Lowest of K Scores](https://leetcode.com/problems/minimum-difference-between-highest-and-lowest-of-k-scores/) (Easy)
- [Minimum Cost of Buying Candies With Discount](https://leetcode.com/problems/minimum-cost-of-buying-candies-with-discount/) (Easy)
- [All Divisions With the Highest Score of a Binary Array](https://leetcode.com/problems/all-divisions-with-the-highest-score-of-a-binary-array/) (Medium)
