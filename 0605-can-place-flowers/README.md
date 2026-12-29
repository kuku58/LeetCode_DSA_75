# [605. Can Place Flowers](https://leetcode.com/problems/can-place-flowers/)

**Difficulty:** Easy  
**Acceptance Rate:** 29.4%  
**Topics:** `Array` · `Greedy`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python3 | 10 ms (Beats 42.75%) | 19.7 MB (Beats 22.46%) | 130/130 | 2026-12-29 | [View](https://leetcode.com/submissions/detail/2227001941/) |

---

You have a long flowerbed in which some of the plots are planted, and some are not. However, flowers cannot be planted in **adjacent** plots.

Given an integer array `flowerbed` containing `0`'s and `1`'s, where `0` means empty and `1` means not empty, and an integer `n`, return `true` *if* `n` *new flowers can be planted in the* `flowerbed` *without violating the no-adjacent-flowers rule and* `false` *otherwise*.

**Example 1:**

```text
Input: flowerbed = [1,0,0,0,1], n = 1
Output: true
```
**Example 2:**

```text
Input: flowerbed = [1,0,0,0,1], n = 2
Output: false
```

**Constraints:**

- `1 <= flowerbed.length <= 2 * 10^4`

- `flowerbed[i]` is `0` or `1`.

- There are no two adjacent flowers in `flowerbed`.

- `0 <= n <= flowerbed.length`

### Similar Problems

- [Teemo Attacking](https://leetcode.com/problems/teemo-attacking/) (Easy)
- [Asteroid Collision](https://leetcode.com/problems/asteroid-collision/) (Medium)
