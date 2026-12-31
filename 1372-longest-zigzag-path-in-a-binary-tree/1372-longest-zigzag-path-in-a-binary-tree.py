# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:
        best = 0

        def dfs(node, go_left, length):
            nonlocal best
            if node is None:
                return

            best = max(best, length)

            if go_left:
                dfs(node.left, False, length + 1)  # keep zigzagging
                dfs(node.right, True, 1)           # start a new path
            else:
                dfs(node.right, True, length + 1)  # keep zigzagging
                dfs(node.left, False, 1)           # start a new path

        dfs(root, True, 0)
        return best
