# [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/)

**Difficulty:** Medium  
**Acceptance Rate:** 61.3%  
**Topics:** `Array` · `Two Pointers` · `Greedy`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python3 | 53 ms (Beats 80.79%) | 29.5 MB (Beats 86.65%) | 65/65 | 2026-12-16 | [View](https://leetcode.com/submissions/detail/2218405073/) |

---

You are given an integer array `height` of length `n`. There are `n` vertical lines drawn such that the two endpoints of the `i^th` line are `(i, 0)` and `(i, height[i])`.

Find two lines that together with the x-axis form a container, such that the container contains the most water.

Return *the maximum amount of water a container can store*.

**Notice** that you may not slant the container.

**Example 1:**

![Problem diagram](https://s3-lc-upload.s3.amazonaws.com/uploads/2018/07/17/question_11.jpg)

```text
Input: height = [1,8,6,2,5,4,8,3,7]
Output: 49
Explanation: The above vertical lines are represented by array [1,8,6,2,5,4,8,3,7]. In this case, the max area of water (blue section) the container can contain is 49.
```

**Example 2:**

```text
Input: height = [1,1]
Output: 1
```

**Constraints:**

- `n == height.length`

- `2 <= n <= 10^5`

- `0 <= height[i] <= 10^4`

---

### Hints

<details>
<summary>Hint 1</summary>

If you simulate the problem, it will be O(n^2) which is not efficient.

</details>

<details>
<summary>Hint 2</summary>

Try to use two-pointers. Set one pointer to the left and one to the right of the array. Always move the pointer that points to the lower line.

</details>

<details>
<summary>Hint 3</summary>

How can you calculate the amount of water at each step?

</details>

### Similar Problems

- [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) (Hard)
- [Maximum Tastiness of Candy Basket](https://leetcode.com/problems/maximum-tastiness-of-candy-basket/) (Medium)
- [House Robber IV](https://leetcode.com/problems/house-robber-iv/) (Medium)
