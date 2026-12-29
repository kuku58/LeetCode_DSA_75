# [1365. How Many Numbers Are Smaller Than the Current Number](https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number/)

**Difficulty:** Easy  
**Acceptance Rate:** 87.5%  
**Topics:** `Array` · `Hash Table` · `Sorting` · `Counting Sort`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 276 ms (Beats 8.39%) | 12.5 MB (Beats 23.45%) | 103/103 | 2026-08-25 | [View](https://leetcode.com/submissions/detail/2119365021/) |

---

Given the array `nums`, for each `nums[i]` find out how many numbers in the array are smaller than it. That is, for each `nums[i]` you have to count the number of valid `j's` such that `j != i` **and** `nums[j] < nums[i]`.

Return the answer in an array.

**Example 1:**

```text
Input: nums = [8,1,2,2,3]
Output: [4,0,1,1,3]
Explanation:
For nums[0]=8 there exist four smaller numbers than it (1, 2, 2 and 3).
For nums[1]=1 does not exist any smaller number than it.
For nums[2]=2 there exist one smaller number than it (1).
For nums[3]=2 there exist one smaller number than it (1).
For nums[4]=3 there exist three smaller numbers than it (1, 2 and 2).
```

**Example 2:**

```text
Input: nums = [6,5,4,8]
Output: [2,1,0,3]
```

**Example 3:**

```text
Input: nums = [7,7,7,7]
Output: [0,0,0,0]
```

**Constraints:**

- `2 <= nums.length <= 500`

- `0 <= nums[i] <= 100`

---

### Hints

<details>
<summary>Hint 1</summary>

Brute force for each array element.

</details>

<details>
<summary>Hint 2</summary>

In order to improve the time complexity, we can sort the array and get the answer for each array element.

</details>

### Similar Problems

- [Count of Smaller Numbers After Self](https://leetcode.com/problems/count-of-smaller-numbers-after-self/) (Hard)
- [Longest Subsequence With Limited Sum](https://leetcode.com/problems/longest-subsequence-with-limited-sum/) (Easy)
