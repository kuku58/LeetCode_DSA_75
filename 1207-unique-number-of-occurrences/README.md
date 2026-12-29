# [1207. Unique Number of Occurrences](https://leetcode.com/problems/unique-number-of-occurrences/)

**Difficulty:** Easy  
**Acceptance Rate:** 79.0%  
**Topics:** `Array` · `Hash Table`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python3 | 0 ms (Beats 100.00%) | 19.4 MB (Beats 12.21%) | 73/73 | 2026-12-21 | [View](https://leetcode.com/submissions/detail/2221743139/) |

---

Given an array of integers `arr`, return `true` *if the number of occurrences of each value in the array is **unique** or *`false`* otherwise*.

**Example 1:**

```text
Input: arr = [1,2,2,1,1,3]
Output: true
Explanation: The value 1 has 3 occurrences, 2 has 2 and 3 has 1. No two values have the same number of occurrences.
```

**Example 2:**

```text
Input: arr = [1,2]
Output: false
```

**Example 3:**

```text
Input: arr = [-3,0,1,-3,1,1,1,-3,10,0]
Output: true
```

**Constraints:**

- `1 <= arr.length <= 1000`

- `-1000 <= arr[i] <= 1000`

---

### Hints

<details>
<summary>Hint 1</summary>

Find the number of occurrences of each element in the array using a hash map.

</details>

<details>
<summary>Hint 2</summary>

Iterate through the hash map and check if there is a repeated value.

</details>
