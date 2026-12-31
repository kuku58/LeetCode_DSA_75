# [1372. Longest ZigZag Path in a Binary Tree](https://leetcode.com/problems/longest-zigzag-path-in-a-binary-tree/)

**Difficulty:** Medium  
**Acceptance Rate:** 67.6%  
**Topics:** `Dynamic Programming` · `Tree` · `Depth-First Search` · `Binary Tree` · `DP on Trees`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python3 | 53 ms (Beats 87.88%) | 38.3 MB (Beats 51.47%) | 58/58 | 2026-12-31 | [View](https://leetcode.com/submissions/detail/2228702107/) |

---

You are given the `root` of a binary tree.

A ZigZag path for a binary tree is defined as follow:

- Choose **any **node in the binary tree and a direction (right or left).

- If the current direction is right, move to the right child of the current node; otherwise, move to the left child.

- Change the direction from right to left or from left to right.

- Repeat the second and third steps until you can't move in the tree.

Zigzag length is defined as the number of nodes visited - 1. (A single node has a length of 0).

Return *the longest **ZigZag** path contained in that tree*.

**Example 1:**

![Problem diagram](https://assets.leetcode.com/uploads/2020/01/22/sample_1_1702.png)

```text
Input: root = [1,null,1,1,1,null,null,1,1,null,1,null,null,null,1]
Output: 3
Explanation: Longest ZigZag path in blue nodes (right -> left -> right).
```

**Example 2:**

![Problem diagram](https://assets.leetcode.com/uploads/2020/01/22/sample_2_1702.png)

```text
Input: root = [1,1,1,null,1,null,null,1,1,null,1]
Output: 4
Explanation: Longest ZigZag path in blue nodes (left -> right -> left -> right).
```

**Example 3:**

```text
Input: root = [1]
Output: 0
```

**Constraints:**

- The number of nodes in the tree is in the range `[1, 5 * 10^4]`.

- `1 <= Node.val <= 100`

---

### Hints

<details>
<summary>Hint 1</summary>

Create this function maxZigZag(node, direction) maximum zigzag given a node and direction (right or left).

</details>

### Similar Problems

- [Zigzag Grid Traversal With Skip](https://leetcode.com/problems/zigzag-grid-traversal-with-skip/) (Easy)
