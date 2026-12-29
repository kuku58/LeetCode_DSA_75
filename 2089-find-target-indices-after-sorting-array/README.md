# [2089. Find Target Indices After Sorting Array](https://leetcode.com/problems/find-target-indices-after-sorting-array/)

**Difficulty:** Easy  
**Acceptance Rate:** 82.4%  
**Topics:** `Array` · `Binary Search` · `Sorting`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 0 ms (Beats 100.00%) | 12.3 MB (Beats 18.94%) | 216/216 | 2026-08-25 | [View](https://leetcode.com/submissions/detail/2119367365/) |

---

You are given a **0-indexed** integer array `nums` and a target element `target`.

A **target index** is an index `i` such that `nums[i] == target`.

Return *a list of the target indices of* `nums` after* sorting *`nums`* in **non-decreasing** order*. If there are no target indices, return *an **empty** list*. The returned list must be sorted in **increasing** order.

**Example 1:**

```text
Input: nums = [1,2,5,2,3], target = 2
Output: [1,2]
Explanation: After sorting, nums is [1,2,2,3,5].
The indices where nums[i] == 2 are 1 and 2.
```

**Example 2:**

```text
Input: nums = [1,2,5,2,3], target = 3
Output: [3]
Explanation: After sorting, nums is [1,2,2,3,5].
The index where nums[i] == 3 is 3.
```

**Example 3:**

```text
Input: nums = [1,2,5,2,3], target = 5
Output: [4]
Explanation: After sorting, nums is [1,2,2,3,5].
The index where nums[i] == 5 is 4.
```

**Constraints:**

- `1 <= nums.length <= 100`

- `1 <= nums[i], target <= 100`

---

### Hints

<details>
<summary>Hint 1</summary>

Try "sorting" the array first.

</details>

<details>
<summary>Hint 2</summary>

Now find all indices in the array whose values are equal to target.

</details>

### Similar Problems

- [Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) (Medium)
- [Rank Transform of an Array](https://leetcode.com/problems/rank-transform-of-an-array/) (Easy)
- [Find Words Containing Character](https://leetcode.com/problems/find-words-containing-character/) (Easy)
