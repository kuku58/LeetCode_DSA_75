# [1004. Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/)

**Difficulty:** Medium  
**Acceptance Rate:** 68.8%  
**Topics:** `Array` · `Binary Search` · `Sliding Window` · `Prefix Sum`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python3 | 65 ms (Beats 74.26%) | 22.2 MB (Beats 50.13%) | 64/64 | 2026-12-18 | [View](https://leetcode.com/submissions/detail/2219782646/) |

---

Given a binary array `nums` and an integer `k`, return *the maximum number of consecutive *`1`*'s in the array if you can flip at most* `k` `0`'s.

**Example 1:**

```text
Input: nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2
Output: 6
Explanation: [1,1,1,0,0,1,1,1,1,1,1]
Bolded numbers were flipped from 0 to 1. The longest subarray is underlined.
```

**Example 2:**

```text
Input: nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], k = 3
Output: 10
Explanation: [0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1]
Bolded numbers were flipped from 0 to 1. The longest subarray is underlined.
```

**Constraints:**

- `1 <= nums.length <= 10^5`

- `nums[i]` is either 0 or 1.

- `0 <= k <= nums.length`

---

### Hints

<details>
<summary>Hint 1</summary>

One thing's for sure, we will only flip a zero if it extends an existing window of 1s. Otherwise, there's no point in doing it, right? Think Sliding Window!

</details>

<details>
<summary>Hint 2</summary>

Since we know this problem can be solved using the sliding window construct, we might as well focus in that direction for hints. Basically, in a given window, we can never have > K zeros, right?

</details>

<details>
<summary>Hint 3</summary>

We don't have a fixed size window in this case. The window size can grow and shrink depending upon the number of zeros we have (we don't actually have to flip the zeros here!).

</details>

<details>
<summary>Hint 4</summary>

The way to shrink or expand a window would be based on the number of zeros that can still be flipped and so on.

</details>

### Similar Problems

- [Longest Substring with At Most K Distinct Characters](https://leetcode.com/problems/longest-substring-with-at-most-k-distinct-characters/) (Medium)
- [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) (Medium)
- [Max Consecutive Ones](https://leetcode.com/problems/max-consecutive-ones/) (Easy)
- [Max Consecutive Ones II](https://leetcode.com/problems/max-consecutive-ones-ii/) (Medium)
- [Longest Subarray of 1's After Deleting One Element](https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/) (Medium)
