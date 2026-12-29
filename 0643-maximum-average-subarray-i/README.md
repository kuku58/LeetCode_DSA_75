# [643. Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/)

**Difficulty:** Easy  
**Acceptance Rate:** 49.8%  
**Topics:** `Array` · `Sliding Window`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python3 | 99 ms (Beats 13.30%) | 29.5 MB (Beats 11.75%) | 128/128 | 2026-12-18 | [View](https://leetcode.com/submissions/detail/2219798490/) |

---

You are given an integer array `nums` consisting of `n` elements, and an integer `k`.

Find a contiguous subarray whose **length is equal to** `k` that has the maximum average value and return *this value*. Any answer with a calculation error less than `10^-5` will be accepted.

**Example 1:**

```text
Input: nums = [1,12,-5,-6,50,3], k = 4
Output: 12.75000
Explanation: Maximum average is (12 - 5 - 6 + 50) / 4 = 51 / 4 = 12.75
```

**Example 2:**

```text
Input: nums = [5], k = 1
Output: 5.00000
```

**Constraints:**

- `n == nums.length`

- `1 <= k <= n <= 10^5`

- `-10^4 <= nums[i] <= 10^4`

### Similar Problems

- [Maximum Average Subarray II](https://leetcode.com/problems/maximum-average-subarray-ii/) (Hard)
- [K Radius Subarray Averages](https://leetcode.com/problems/k-radius-subarray-averages/) (Medium)
