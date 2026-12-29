# [169. Majority Element](https://leetcode.com/problems/majority-element/)

**Difficulty:** Easy  
**Acceptance Rate:** 66.6%  
**Topics:** `Array` · `Hash Table` · `Divide and Conquer` · `Sorting` · `Counting` · `Boyer–Moore Majority Vote Algorithm`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 17 ms (Beats 51.19%) | 13.6 MB (Beats 21.81%) | 54/54 | 2026-08-21 | [View](https://leetcode.com/submissions/detail/2114937179/) |

---

Given an array `nums` of size `n`, return *the majority element*.

The majority element is the element that appears more than `&lfloor;n / 2&rfloor;` times. You may assume that the majority element always exists in the array.

**Example 1:**

```text
Input: nums = [3,2,3]
Output: 3
```
**Example 2:**

```text
Input: nums = [2,2,1,1,1,2,2]
Output: 2
```

**Constraints:**

- `n == nums.length`

- `1 <= n <= 5 * 10^4`

- `-10^9 <= nums[i] <= 10^9`

- The input is generated such that a majority element will exist in the array.

**Follow-up:** Could you solve the problem in linear time and in `O(1)` space?

### Similar Problems

- [Majority Element II](https://leetcode.com/problems/majority-element-ii/) (Medium)
- [Check If a Number Is Majority Element in a Sorted Array](https://leetcode.com/problems/check-if-a-number-is-majority-element-in-a-sorted-array/) (Easy)
- [Most Frequent Even Element](https://leetcode.com/problems/most-frequent-even-element/) (Easy)
- [Minimum Index of a Valid Split](https://leetcode.com/problems/minimum-index-of-a-valid-split/) (Medium)
- [Minimum Operations to Exceed Threshold Value I](https://leetcode.com/problems/minimum-operations-to-exceed-threshold-value-i/) (Easy)
