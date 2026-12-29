# [334. Increasing Triplet Subsequence](https://leetcode.com/problems/increasing-triplet-subsequence/)

**Difficulty:** Medium  
**Acceptance Rate:** 39.8%  
**Topics:** `Array` · `Greedy` · `Longest Increasing Subsequence`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python3 | 48 ms (Beats 18.30%) | 38.9 MB (Beats 36.57%) | 89/89 | 2026-12-15 | [View](https://leetcode.com/submissions/detail/2217533624/) |

---

You are given an integer array `nums`.

Return `true`* if there exists a triple of indices *`(i, j, k)`* such that *`i < j < k`* and *`nums[i] < nums[j] < nums[k]`. If no such indices exists, return `false`.

**Example 1:**

```text
Input: nums = [1,2,3,4,5]
Output: true
Explanation: Any triplet where i < j < k is valid.
```

**Example 2:**

```text
Input: nums = [5,4,3,2,1]
Output: false
Explanation: No triplet exists.
```

**Example 3:**

```text
Input: nums = [2,1,5,0,4,6]
Output: true
Explanation: One of the valid triplet is (1, 4, 5), because nums[1] == 1 < nums[4] == 4 < nums[5] == 6.
```

**Constraints:**

- `1 <= nums.length <= 5 * 10^5`

- `-2^31 <= nums[i] <= 2^31 - 1`

**Follow up:** Could you implement a solution that runs in `O(n)` time complexity and `O(1)` space complexity?

### Similar Problems

- [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) (Medium)
- [Count Special Quadruplets](https://leetcode.com/problems/count-special-quadruplets/) (Easy)
- [Count Good Triplets in an Array](https://leetcode.com/problems/count-good-triplets-in-an-array/) (Hard)
- [Count Increasing Quadruplets](https://leetcode.com/problems/count-increasing-quadruplets/) (Hard)
