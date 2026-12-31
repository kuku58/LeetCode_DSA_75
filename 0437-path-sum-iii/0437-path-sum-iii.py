# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        
        def bestSums(node, remaining): #find every path of a given node that equals the targetSum
            if node is None:
                return 0
            
            if node.val == remaining:
                path = 1
            else:
                path = 0

            left = bestSums(node.left, remaining - node.val)
            right = bestSums(node.right, remaining - node.val)

            return path + left + right 
        if root is None:
            return 0
        
        eachPath = bestSums(root, targetSum)
        go_left = self.pathSum(root.left, targetSum)#change the node going to left
        go_right = self.pathSum(root.right, targetSum)#change the node going right
        return eachPath + go_left + go_right
