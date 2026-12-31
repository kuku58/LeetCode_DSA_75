# [437. Path Sum III](https://leetcode.com/problems/path-sum-iii/)

**Difficulty:** Medium  
**Acceptance Rate:** 46.9%  
**Topics:** `Tree` · `Depth-First Search` · `Binary Tree`

### Solution Performance

| Language | Runtime | Memory | Testcases | Solved | Submission |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Python3 | 586 ms (Beats 24.65%) | 20.6 MB (Beats 21.96%) | 130/130 | 2026-12-31 | [View](https://leetcode.com/submissions/detail/2228767395/) |

---

Given the `root` of a binary tree and an integer `targetSum`, return *the number of paths where the sum of the values along the path equals* `targetSum`.

The path does not need to start or end at the root or a leaf, but it must go downwards (i.e., traveling only from parent nodes to child nodes).

**Example 1:**

![Problem diagram](https://assets.leetcode.com/uploads/2021/04/09/pathsum3-1-tree.jpg)

```text
Input: root = [10,5,-3,3,2,null,11,3,-2,null,1], targetSum = 8
Output: 3
Explanation: The paths that sum to 8 are shown.
```

**Example 2:**

```text
Input: root = [5,4,8,11,null,13,4,7,2,null,null,5,1], targetSum = 22
Output: 3
```

**Constraints:**

- The number of nodes in the tree is in the range `[0, 1000]`.

- `-10^9 <= Node.val <= 10^9`

- `-1000 <= targetSum <= 1000`

### Similar Problems

- [Path Sum](https://leetcode.com/problems/path-sum/) (Easy)
- [Path Sum II](https://leetcode.com/problems/path-sum-ii/) (Medium)
- [Path Sum IV](https://leetcode.com/problems/path-sum-iv/) (Medium)
- [Longest Univalue Path](https://leetcode.com/problems/longest-univalue-path/) (Medium)
