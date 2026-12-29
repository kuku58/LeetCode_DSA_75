# [867. Transpose Matrix](https://leetcode.com/problems/transpose-matrix/)

**Difficulty:** Easy  
**Acceptance Rate:** 77.7%  
**Topics:** `Array` · `Matrix` · `Simulation`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python | 0 ms (Beats 100.00%) | 12.9 MB (Beats 27.80%) | 36/36 | 2026-08-12 | [View](https://leetcode.com/submissions/detail/2104803550/) |

---

Given a 2D integer array `matrix`, return *the **transpose** of* `matrix`.

The **transpose** of a matrix is the matrix flipped over its main diagonal, switching the matrix's row and column indices.

![Problem diagram](https://assets.leetcode.com/uploads/2021/02/10/hint_transpose.png)

**Example 1:**

```text
Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [[1,4,7],[2,5,8],[3,6,9]]
```

**Example 2:**

```text
Input: matrix = [[1,2,3],[4,5,6]]
Output: [[1,4],[2,5],[3,6]]
```

**Constraints:**

- `m == matrix.length`

- `n == matrix[i].length`

- `1 <= m, n <= 1000`

- `1 <= m * n <= 10^5`

- `-10^9 <= matrix[i][j] <= 10^9`

---

### Hints

<details>
<summary>Hint 1</summary>

We don't need any special algorithms to do this. You just need to know what the transpose of a matrix looks like. Rows become columns and vice versa!

</details>
