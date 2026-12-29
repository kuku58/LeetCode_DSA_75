# [229. Majority Element II](https://leetcode.com/problems/majority-element-ii/)

**Difficulty:** Medium  
**Acceptance Rate:** 57.1%  
**Topics:** `Array` · `Hash Table` · `Sorting` · `Counting` · `Boyer–Moore Majority Vote Algorithm`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 31 ms (Beats 5.30%) | 18.2 MB (Beats 11.44%) | 102/102 | 2026-08-21 | [View](https://leetcode.com/submissions/detail/2114939194/) |

---

Given an integer array of size `n`, find all elements that appear more than `&lfloor;n / 3&rfloor;` times.

**Example 1:**

```text
Input: nums = [3,2,3]
Output: [3]
```

**Example 2:**

```text
Input: nums = [1]
Output: [1]
```

**Example 3:**

```text
Input: nums = [1,2]
Output: [1,2]
```

**Constraints:**

- `1 <= nums.length <= 5 * 10^4`

- `-10^9 <= nums[i] <= 10^9`

**Follow up:** Could you solve the problem in linear time and in `O(1)` space?

---

### Hints

<details>
<summary>Hint 1</summary>

Think about the possible number of elements that can appear more than ⌊ n/3 ⌋ times in the array.

</details>

<details>
<summary>Hint 2</summary>

It can be at most two. Why?

</details>

<details>
<summary>Hint 3</summary>

Consider using Boyer-Moore Voting Algorithm, which is efficient for finding elements that appear more than a certain threshold.

</details>

### Similar Problems

- [Majority Element](https://leetcode.com/problems/majority-element/) (Easy)
- [Check If a Number Is Majority Element in a Sorted Array](https://leetcode.com/problems/check-if-a-number-is-majority-element-in-a-sorted-array/) (Easy)
- [Most Frequent Even Element](https://leetcode.com/problems/most-frequent-even-element/) (Easy)
