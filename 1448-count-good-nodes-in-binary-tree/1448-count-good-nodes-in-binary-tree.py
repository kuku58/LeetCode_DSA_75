# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def isGood(node, prev):# compares with the previous node 

            if node is None:
                return 0
            good = 0
            if node.val >= prev.val: # the previous node only change if it is greate because we expect the next node to be greater that the previous
                good  = 1
                prev = node
          
            left = isGood(node.left, prev) # go to left
            right = isGood(node.right, prev)

            return good + left + right # record good nodes count
        
        
        if root is None:
            return 0
        
        return isGood(root, root)
